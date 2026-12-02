"""xlsx -> PDF with the same layout.

Order: Microsoft Excel through COM (Windows, exact rendering), then LibreOffice headless (Linux servers).
"""
import os
import shutil
import subprocess
import tempfile
import threading
from pathlib import Path

from django.conf import settings

_excel_lock = threading.Lock()


class PdfUnavailable(RuntimeError):
    pass


def _via_excel(xlsx_path, pdf_path):
    import pythoncom  # noqa: provided by pywin32
    import win32com.client

    with _excel_lock:
        pythoncom.CoInitialize()
        excel = None
        try:
            excel = win32com.client.DispatchEx('Excel.Application')
            excel.Visible = False
            excel.DisplayAlerts = False
            wb = excel.Workbooks.Open(str(xlsx_path), ReadOnly=True)
            try:
                wb.ExportAsFixedFormat(0, str(pdf_path))  # 0 = xlTypePDF, whole workbook
            finally:
                wb.Close(False)
        finally:
            if excel is not None:
                excel.Quit()
            pythoncom.CoUninitialize()


def _soffice():
    candidates = [getattr(settings, 'SOFFICE_PATH', ''), shutil.which('soffice'), shutil.which('libreoffice'),
                  r'C:\Program Files\LibreOffice\program\soffice.exe']
    return next((c for c in candidates if c and Path(c).exists()), None)


def _via_libreoffice(xlsx_path, out_dir):
    exe = _soffice()
    if not exe:
        raise PdfUnavailable('LibreOffice not found')
    subprocess.run([exe, '--headless', '--convert-to', 'pdf', '--outdir', str(out_dir), str(xlsx_path)],
                   check=True, timeout=180, capture_output=True)


def xlsx_to_pdf(xlsx_bytes):
    mode = getattr(settings, 'PDF_CONVERTER', 'auto')
    with tempfile.TemporaryDirectory() as tmp:
        xlsx_path = Path(tmp) / 'form.xlsx'
        pdf_path = Path(tmp) / 'form.pdf'
        xlsx_path.write_bytes(xlsx_bytes)
        errors = []
        if mode in ('auto', 'excel') and os.name == 'nt':
            try:
                _via_excel(xlsx_path, pdf_path)
            except Exception as exc:  # Excel missing or COM failure: try the next converter
                errors.append(f'Excel: {exc}')
        if not pdf_path.exists() and mode in ('auto', 'libreoffice'):
            try:
                _via_libreoffice(xlsx_path, tmp)
            except Exception as exc:
                errors.append(f'LibreOffice: {exc}')
        if not pdf_path.exists():
            raise PdfUnavailable('; '.join(errors) or 'No PDF converter available')
        return pdf_path.read_bytes()
