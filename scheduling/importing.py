"""Bulk upload of curriculum courses and faculty from simple Excel sheets, for any program.

Each kind has a downloadable template (headers + one example row). Upload is an upsert:
existing rows (same course code / same faculty name in the program) are updated, new ones added.
"""
import re
from decimal import Decimal, InvalidOperation
from io import BytesIO

from django.db import transaction
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

from academics.models import Course, Faculty

GREEN = PatternFill('solid', fgColor='3D7A5A')
NOTE = PatternFill('solid', fgColor='E6F0EA')

# (header, required, help, example)
COURSE_COLUMNS = [
    ('Code', True, 'Course code as printed, e.g. IT 101', 'IT 101'),
    ('Title', True, 'Descriptive title', 'Introduction to Computing'),
    ('Year level', True, '1 to 5', 1),
    ('Semester', True, '1st, 2nd or summer', '1st'),
    ('Lec units', False, 'Lecture units (0 if none)', 2),
    ('Lab units', False, 'Laboratory units (0 if none)', 1),
    ('Lec hours', False, 'Blank = same as lec units', None),
    ('Lab hours', False, 'Blank = lab units x 3', None),
    ('Lab groups', False, 'Split each section into this many lab groups (blank = 1)', 1),
    ('Major', False, 'Y or N (blank = Y)', 'Y'),
    ('Needs room', False, 'N for NSTP / PE fields printed as TBA (blank = Y)', 'Y'),
    ('NF code', False, 'Optional', None),
    ('Curriculum', False, 'Optional label, e.g. 2025 Curricula', None),
    ('Used from A.Y.', False, 'Year its first freshmen started, e.g. 2026 for A.Y. 2026-2027 (blank = every batch)', None),
    ('Instructor from', False, 'College code if another college provides the instructor, e.g. CAS for GE subjects (blank = own faculty)', None),
]

EMPLOYMENT = {k: k for k, _ in Faculty.EMPLOYMENT_CHOICES}
EMPLOYMENT.update({label.lower(): k for k, label in Faculty.EMPLOYMENT_CHOICES})
EMPLOYMENT.update({'permanent': 'regular', 'part-time': 'part_time', 'parttime': 'part_time', 'cos': 'cos',
                   'contract of service': 'cos', 'guest': 'lecturer', 'temp': 'temporary'})

FACULTY_COLUMNS = [
    ('Full name', True, 'As printed on forms, e.g. ENGR. JUAN D. DELA CRUZ, MIT', 'ENGR. JUAN D. DELA CRUZ, MIT'),
    ('Short name', False, 'Shown in timetable blocks (blank = title + surname)', 'ENGR. DELA CRUZ'),
    ('Employment', False, 'regular, temporary, part-time, lecturer or COS (blank = regular)', 'regular'),
    ('Academic rank', False, 'e.g. Instructor I', 'Instructor I'),
    ('Educational qualification', False, 'Degrees', 'MIT'),
    ('Major / minor field', False, '', ''),
    ('Eligibility', False, '', ''),
    ('Certificates', False, 'National / international certificates', ''),
    ('Years in service', False, 'Whole number', 3),
]

KINDS = {'courses': COURSE_COLUMNS, 'faculty': FACULTY_COLUMNS}


def template(kind, program):
    cols = KINDS[kind]
    wb = Workbook()
    ws = wb.active
    ws.title = 'Courses' if kind == 'courses' else 'Faculty'
    for i, (head, req, hint, example) in enumerate(cols, start=1):
        c = ws.cell(row=1, column=i, value=head)
        c.font, c.fill = Font(bold=True, color='FFFFFF'), GREEN
        n = ws.cell(row=2, column=i, value=('Required. ' if req else '') + hint)
        n.font, n.fill = Font(italic=True, size=9, color='3D5A48'), NOTE
        n.alignment = Alignment(wrap_text=True, vertical='top')
        ws.cell(row=3, column=i, value=example)
        ws.column_dimensions[c.column_letter].width = max(14, min(36, len(head) + 8))
    ws.row_dimensions[2].height = 42
    ws.freeze_panes = 'A3'
    if kind == 'courses':
        dv = DataValidation(type='list', formula1='"1st,2nd,summer"', allow_blank=False)
        ws.add_data_validation(dv)
        dv.add('D3:D500')
    info = wb.create_sheet('Read me')
    info['A1'] = f'{program.code} — {"curriculum courses" if kind == "courses" else "faculty"} upload'
    info['A1'].font = Font(bold=True, size=13)
    info['A3'] = 'Row 1 = headers (do not rename). Row 2 = notes (ignored). Your data starts on row 3; replace the example.'
    info['A4'] = ('Uploading again is safe: rows with the same course code are updated, new codes are added.'
                  if kind == 'courses' else
                  'Uploading again is safe: instructors with the same full name are updated, new names are added.')
    info.column_dimensions['A'].width = 110
    out = BytesIO()
    wb.save(out)
    return out.getvalue()


class ImportResult:
    def __init__(self):
        self.created, self.updated, self.errors = 0, 0, []

    def __str__(self):
        return f'{self.created} added, {self.updated} updated' + (f', {len(self.errors)} row(s) skipped' if self.errors else '')


def _norm(v):
    return ' '.join(str(v).split()).strip() if v is not None else ''


def _rows(fileobj, cols):
    """Yield (excel_row_number, {header: value}) for every non-empty data row."""
    wb = load_workbook(fileobj, data_only=True, read_only=True)
    ws = wb.worksheets[0]
    rows = ws.iter_rows(values_only=True)
    header = next(rows, None) or ()
    index = {}
    wanted = {h.lower(): h for h, *_ in cols}
    for i, h in enumerate(header):
        key = _norm(h).lower()
        if key in wanted:
            index[wanted[key]] = i
    missing = [h for h, req, *_ in cols if req and h not in index]
    if missing:
        raise ValueError('Missing column(s): ' + ', '.join(missing) + '. Download the template and keep its headers.')
    for n, row in enumerate(rows, start=2):
        data = {h: (row[i] if i < len(row) else None) for h, i in index.items()}
        if not any(_norm(v) for v in data.values()):
            continue
        first = _norm(data.get(cols[0][0])).lower()
        if first.startswith('required') or first.startswith('optional'):
            continue  # the notes row of the template
        yield n, data


def _dec(v, default=Decimal(0)):
    if v is None or _norm(v) == '':
        return default
    try:
        return Decimal(str(v).strip())
    except InvalidOperation:
        raise ValueError(f'"{v}" is not a number')


def _yes(v, default=True):
    s = _norm(v).lower()
    if not s:
        return default
    return s in {'y', 'yes', 'true', '1', 'x', '✓'}


SEMS = {'1st': '1st', '1': '1st', 'first': '1st', '1st semester': '1st', 'first semester': '1st',
        '2nd': '2nd', '2': '2nd', 'second': '2nd', '2nd semester': '2nd', 'second semester': '2nd',
        'summer': 'summer', 'midyear': 'summer', 'mid-year': 'summer', '3': 'summer'}


@transaction.atomic
def import_courses(fileobj, program):
    res = ImportResult()
    for n, d in _rows(fileobj, COURSE_COLUMNS):
        try:
            code, title = _norm(d.get('Code')), _norm(d.get('Title'))
            if not code or not title:
                raise ValueError('code and title are required')
            year = int(_dec(d.get('Year level')))
            if not 1 <= year <= 6:
                raise ValueError('year level must be 1–6')
            sem = SEMS.get(_norm(d.get('Semester')).lower())
            if not sem:
                raise ValueError(f'semester "{d.get("Semester")}" must be 1st, 2nd or summer')
            lec_u, lab_u = _dec(d.get('Lec units')), _dec(d.get('Lab units'))
            lec_h = _dec(d.get('Lec hours'), None)
            lab_h = _dec(d.get('Lab hours'), None)
            lec_h = lec_u if lec_h is None else lec_h
            lab_h = lab_u * 3 if lab_h is None else lab_h
            if not lec_h and not lab_h:
                raise ValueError('needs lecture or laboratory units')
            groups = int(_dec(d.get('Lab groups'), Decimal(1))) or 1
            values = dict(title=title, year_level=year, semester=sem, lec_units=lec_u, lab_units=lab_u,
                          lec_hours=lec_h, lab_hours=lab_h, lab_groups=groups,
                          is_major=_yes(d.get('Major')), needs_room=_yes(d.get('Needs room')),
                          nf_code=_norm(d.get('NF code')))
            svc = _norm(d.get('Instructor from')).upper()
            if svc:
                from academics.models import College
                college = College.objects.filter(code__iexact=svc).first()
                if not college:
                    raise ValueError(f'"Instructor from" college "{svc}" does not exist')
                values['service_college'] = None if college.pk == program.college_id else college
            else:
                values['service_college'] = None
            curriculum = _norm(d.get('Curriculum'))
            eff = _norm(d.get('Used from A.Y.'))
            if eff:
                if not re.match(r'^(19|20)\d\d', eff):
                    raise ValueError(f'"Used from A.Y." "{eff}" must be a year, e.g. 2026')
                values['effective_year'] = int(eff[:4])
            _, created = Course.objects.update_or_create(program=program, curriculum=curriculum, code=code,
                                                         defaults=values)
            res.created += created
            res.updated += not created
        except ValueError as e:
            res.errors.append(f'Row {n}: {e}')
    return res


@transaction.atomic
def import_faculty(fileobj, program):
    res = ImportResult()
    for n, d in _rows(fileobj, FACULTY_COLUMNS):
        try:
            name = _norm(d.get('Full name')).upper()
            if not name:
                raise ValueError('full name is required')
            emp_raw = _norm(d.get('Employment')).lower()
            emp = EMPLOYMENT.get(emp_raw, 'regular' if not emp_raw else None)
            if emp is None:
                raise ValueError(f'employment "{d.get("Employment")}" not recognised')
            years = d.get('Years in service')
            values = dict(short_name=_norm(d.get('Short name')).upper(), employment_type=emp,
                          academic_rank=_norm(d.get('Academic rank')),
                          educational_qualification=_norm(d.get('Educational qualification')),
                          major_minor_field=_norm(d.get('Major / minor field')),
                          eligibility=_norm(d.get('Eligibility')), certificates=_norm(d.get('Certificates')),
                          years_in_service=int(_dec(years)) if _norm(years) else None)
            existing = Faculty.objects.filter(home_program=program, full_name__iexact=name).first()
            if existing:
                for k, v in values.items():
                    setattr(existing, k, v)
                existing.save()
                res.updated += 1
            else:
                Faculty.objects.create(home_program=program, full_name=name, **values)
                res.created += 1
        except ValueError as e:
            res.errors.append(f'Row {n}: {e}')
    return res


IMPORTERS = {'courses': import_courses, 'faculty': import_faculty}
