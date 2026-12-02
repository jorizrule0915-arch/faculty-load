"""Builds the three official SNSU forms as Excel workbooks.

FM-SNSU-ACAD-07-1  Class Program      one sheet per section
FM-SNSU-ACAD-07-2  Faculty Load       one sheet per instructor
FM-SNSU-ACAD-07-3  Room Utilization   one sheet per room

Layouts mirror the office templates (column widths, fonts, borders, banner, signatories).
"""
import hashlib
import io
import re
from pathlib import Path

from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter, column_index_from_string
from openpyxl.worksheet.properties import PageSetupProperties

from academics.models import Institution

from .. import timegrid
from ..services import block_text, faculty_load

ASSET = Path(__file__).parent / 'assets' / 'snsu_banner.png'

GREEN = 'FF00B050'
BAND_FILL = PatternFill('solid', fgColor='FFDEEAF6')
DOC_FILL = PatternFill('solid', fgColor=GREEN)
PASTELS = ['FFE2EFDA', 'FFFCE4D6', 'FFDDEBF7', 'FFFFF2CC', 'FFEDE1F5', 'FFD9F2EE', 'FFFDE9E7', 'FFE7E6E6',
           'FFDFF0D8', 'FFF8E5C8', 'FFDCE6F1', 'FFF2DCDB']

thin = Side(style='thin', color='FF000000')
medium = Side(style='medium', color='FF000000')
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
BOX_M = Border(left=medium, right=medium, top=medium, bottom=medium)
UNDER = Border(bottom=thin)
CENTER = Alignment(horizontal='center', vertical='center', wrap_text=True)
LEFT = Alignment(horizontal='left', vertical='center', wrap_text=True)


def font(size=11, bold=False, name='Arial', color=None, italic=False):
    return Font(name=name, size=size, bold=bold, color=color, italic=italic)


def course_fill(code):
    h = int(hashlib.md5(code.encode()).hexdigest(), 16)
    return PatternFill('solid', fgColor=PASTELS[h % len(PASTELS)])


def sheet_title(text, used):
    base = re.sub(r'[\[\]\*\?/\\:]', '', text)[:31] or 'Sheet'
    title, n = base, 2
    while title.lower() in used:
        suffix = f' ({n})'
        title = base[:31 - len(suffix)] + suffix
        n += 1
    used.add(title.lower())
    return title


def put(ws, ref, value, f=None, align=None, border=None, fill=None):
    c = ws[ref]
    c.value = value
    if f:
        c.font = f
    if align:
        c.alignment = align
    if border:
        c.border = border
    if fill:
        c.fill = fill
    return c


def cells(ws, rng):
    if ':' not in rng:
        rng = f'{rng}:{rng}'
    return ws[rng]


def box_range(ws, rng, border_side=thin, fill=None):
    """Border every cell of a range (merged cells need each cell bordered to print correctly)."""
    for row in cells(ws, rng):
        for c in row:
            c.border = Border(left=border_side, right=border_side, top=border_side, bottom=border_side)
            if fill:
                c.fill = fill


def merge(ws, rng, value=None, f=None, align=None, border_side=None, fill=None):
    if ':' in rng and rng.split(':')[0] != rng.split(':')[1]:
        ws.merge_cells(rng)
    first = rng.split(':')[0]
    if border_side:
        box_range(ws, rng, border_side, fill)
    elif fill:
        for row in cells(ws, rng):
            for c in row:
                c.fill = fill
    if value is not None or f or align:
        put(ws, first, value, f, align)


def banner(ws, anchor, width_px):
    if ASSET.exists():
        img = XLImage(str(ASSET))
        ratio = img.height / img.width
        img.width = width_px
        img.height = int(width_px * ratio)
        ws.add_image(img, anchor)


def doc_box(ws, label_col, value_col, top, code, inst, label_span=None, value_span=None):
    rows = [('Document Code No.', code), ('Revision No.', inst.revision_no),
            ('Effective Date', inst.effective_date), ('Page No.', '1 of 1')]
    for i, (label, value) in enumerate(rows):
        r = top + i
        lab = f'{label_col}{r}:{label_span}{r}' if label_span else f'{label_col}{r}'
        val = f'{value_col}{r}:{value_span}{r}' if value_span else f'{value_col}{r}'
        merge(ws, lab, label, font(8, True, color='FFFFFFFF'), Alignment(horizontal='right', vertical='center'), thin, DOC_FILL)
        merge(ws, val, value, font(10, i in (0, 3)), Alignment(horizontal='left', vertical='center'), thin)


def page_setup(ws, landscape, last_col, last_row, scale=None):
    ws.page_setup.orientation = 'landscape' if landscape else 'portrait'
    ws.page_setup.paperSize = 14  # Folio 8.5 x 13 in, as in the office templates
    ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1
    ws.page_margins.left = ws.page_margins.right = 0.3
    ws.page_margins.top = 0.3
    ws.page_margins.bottom = 0.3
    ws.print_area = f'A1:{last_col}{last_row}'
    ws.print_options.horizontalCentered = True
    ws.sheet_view.showGridLines = False
    ws.sheet_view.zoomScale = 85


def label_chunks():
    """Time labels for hour-based forms: hourly rows, split at the fixed bands (matches the templates)."""
    chunks, t = [], timegrid.DAY_START
    band_starts = {b[0][0]: b[0][1] for b in timegrid.FIXED_BANDS}
    while t < timegrid.DAY_END:
        if t in band_starts:
            nxt = band_starts[t]
        else:
            nxt = t + 60
            for bs in band_starts:
                if t < bs < nxt:
                    nxt = bs
        nxt = min(nxt, timegrid.DAY_END)
        chunks.append((t, nxt))
        t = nxt
    return chunks


def hhmm(t):
    h, m = divmod(t, 60)
    return f'{(h % 12) or 12:02d}:{m:02d}'


def write_grid(ws, header_row, time_cols, day_cols, blocks, hour_labels, row_height=15.75, border_side=medium,
               block_font=None, label_font=None):
    """Weekly grid with one row per 30 minutes.

    day_cols: {day_index: (first_col, last_col)}; blocks: [(day, start, end, lines, fill)]
    Returns the last grid row.
    """
    slot_rows = {t: header_row + 1 + i for i, t in enumerate(timegrid.slots())}
    last_row = header_row + len(slot_rows)
    tc1, tc2 = time_cols
    merge(ws, f'{tc1}{header_row}:{tc2}{header_row}', 'TIME', font(11, True), CENTER, border_side)
    for day, (c1, c2) in day_cols.items():
        merge(ws, f'{c1}{header_row}:{c2}{header_row}', timegrid.DAYS[day].upper(), font(11, True), CENTER, border_side)
    for r in slot_rows.values():
        ws.row_dimensions[r].height = row_height
        for day, (c1, c2) in day_cols.items():
            for ci in range(column_index_from_string(c1), column_index_from_string(c2) + 1):
                cell = ws.cell(row=r, column=ci)
                cell.border = Border(left=border_side if ci == column_index_from_string(c1) else None,
                                     right=border_side if ci == column_index_from_string(c2) else None,
                                     top=thin, bottom=thin)
    # time labels
    if hour_labels:
        chunks = label_chunks()
    else:
        chunks = [(t, t + timegrid.SLOT) for t in timegrid.slots()]
    for a, b in chunks:
        r1, r2 = slot_rows[a], slot_rows[b - timegrid.SLOT]
        text = f'{hhmm(a)} - {hhmm(b)}' if hour_labels else f'{timegrid.fmt(a)} - {timegrid.fmt(b)}'
        merge(ws, f'{tc1}{r1}:{tc2}{r2}', text, label_font or font(11, True), CENTER, border_side)
    # Class blocks. Overlapping blocks on the same day (a conflict) share one merged cell —
    # Excel refuses workbooks whose merged ranges overlap.
    per_day = {d: [] for d in day_cols}
    for day, start, end, lines, fill in blocks:
        start = max(start, timegrid.DAY_START)
        end = min(end, timegrid.DAY_END)
        if day in day_cols and start in slot_rows and end > start:
            per_day[day].append((start, end, lines, fill))
    busy_days = {d: [] for d in day_cols}
    for day, items in per_day.items():
        items.sort(key=lambda b: (b[0], b[1]))
        clusters = []
        for b in items:
            if clusters and b[0] < clusters[-1]['end']:
                clusters[-1]['items'].append(b)
                clusters[-1]['end'] = max(clusters[-1]['end'], b[1])
            else:
                clusters.append({'start': b[0], 'end': b[1], 'items': [b]})
        c1, c2 = day_cols[day]
        for cl in clusters:
            busy_days[day].append((cl['start'], cl['end']))
            rng = f'{c1}{slot_rows[cl["start"]]}:{c2}{slot_rows[cl["end"] - timegrid.SLOT]}'
            n_rows = (cl['end'] - cl['start']) // timegrid.SLOT
            bf = block_font or font(10)
            if len(cl['items']) == 1:
                lines = [l for l in cl['items'][0][2] if l]
                if n_rows <= 2 and len(lines) > 2:  # 1-hour block: fit three facts on two lines
                    lines = [f'{lines[0]} {lines[1]}'] + lines[2:]
                text, fill = '\n'.join(lines), cl['items'][0][3]
            else:
                text = 'CONFLICT: ' + ' | '.join(' '.join(l for l in b[2] if l) for b in cl['items'])
                fill = PatternFill('solid', fgColor='FFF8CBAD')
            if n_rows <= 2:
                bf = Font(name=bf.name, size=min(bf.sz or 10, 9))
            merge(ws, rng, text, bf, Alignment(horizontal='center', vertical='center', wrap_text=True, shrink_to_fit=False),
                  border_side, fill)

    # Fixed bands: one merged strip across the week, or per free day if a class sits in the band.
    day_list = sorted(day_cols)
    for (a, b), label in timegrid.FIXED_BANDS:
        if a not in slot_rows:
            continue
        r1, r2 = slot_rows[a], slot_rows[b - timegrid.SLOT]
        free = [d for d in day_list if not any(timegrid.overlaps(a, b, s, e) for s, e in busy_days[d])]
        runs, run = [], []
        for d in day_list:
            if d in free:
                run.append(d)
            elif run:
                runs.append(run)
                run = []
        if run:
            runs.append(run)
        for run in runs:
            rng = f'{day_cols[run[0]][0]}{r1}:{day_cols[run[-1]][1]}{r2}'
            merge(ws, rng, label if len(run) > 1 or len(day_list) == 1 else label.replace(' ', '')[:5], font(11, True),
                  CENTER, border_side, BAND_FILL)
    return last_row


def signatories(ws, row, columns, entries, name_font=None):
    """entries: [(caption, name, position)] placed at the given columns."""
    for col, (caption, name, position) in zip(columns, entries):
        put(ws, f'{col}{row}', caption, font(11))
        put(ws, f'{col}{row + 2}', name, name_font or font(11, True))
        put(ws, f'{col}{row + 3}', position, font(11))


# ============================================================================ Faculty Load

FL_WIDTHS = {'A': 10.4, 'B': 14.1, 'C': 14.4, 'D': 10.0, 'E': 6.9, 'F': 8.1, 'G': 9.9, 'H': 8.4, 'I': 7.5,
             'J': 11.6, 'K': 10.5}
FL_DAYS = {0: ('B', 'B'), 1: ('C', 'C'), 2: ('D', 'E'), 3: ('F', 'G'), 4: ('H', 'I'), 5: ('J', 'J')}


def _num(value):
    if value in (None, ''):
        return ''
    try:
        f = float(value)
    except (TypeError, ValueError):
        return value
    return int(f) if f == int(f) else round(f, 2)


def faculty_load_sheet(ws, faculty, term, ctx):
    inst = ctx['inst']
    data = faculty_load(faculty, term)
    tl = data['term_load']
    AN = 'Arial Narrow'
    for col, w in FL_WIDTHS.items():
        ws.column_dimensions[col].width = w
    banner(ws, 'A1', 500)
    doc_box(ws, 'G', 'I', 2, inst.faculty_load_code, inst, 'H', 'J')
    college = faculty.home_program.college
    merge(ws, 'A9:J9', college.name.upper(), font(11, True, AN), CENTER)
    merge(ws, 'A11:J11', 'FACULTY LOAD', font(14, True, AN), CENTER)
    merge(ws, 'A12:J12', term.form_label, font(11, False, AN), CENTER)

    f_label, f_value = font(11, False, AN), font(11, True, AN)
    left = [
        (14, 'Name:', faculty.full_name.upper()),
        (15, 'Academic Rank:', faculty.academic_rank),
        (16, 'Educational Qualification:', faculty.educational_qualification),
        (19, 'Major/Minor Field:', faculty.major_minor_field),
        (20, 'Eligibility:', faculty.eligibility),
        (21, 'National/ International Certificate:', faculty.certificates),
        (22, 'No. of Years in the Service:', f'{faculty.years_in_service} yrs' if faculty.years_in_service else ''),
        (23, 'Number of Preparations:', data['preparations'] or ''),
        (24, 'Average Class Size', data['average_class_size']),
        (25, 'Number of Programs:', data['programs'] or ''),
        (26, 'Average Class Hours/Day:', _num(data['avg_hours_per_day']) or ''),
    ]
    for r, label, value in left:
        put(ws, f'A{r}', label, f_label, Alignment(horizontal='left', vertical='center'))
        rng = f'C{r}:E{r}' if r != 16 else 'C16:E18'
        merge(ws, rng, value, f_value if r != 16 else font(9, True, AN),
              Alignment(horizontal='left', vertical='top' if r == 16 else 'center', wrap_text=True))
        for row in cells(ws, rng):
            for c in row:
                c.border = UNDER if r != 16 else Border()
    designation = f'Hours ({tl.designation})' if tl.designation else 'Hours'
    right = [
        (14, 'Designation:', tl.designation_hours, designation),
        (15, 'Teaching Load:', tl.teaching_load_hours, 'Hours'),
        (16, 'Consultation Time:', tl.consultation_hours, 'Hours'),
        (17, 'Research:', tl.research_hours, 'Hours'),
        (18, 'Other Related Duties', tl.other_duties_hours, 'Hours'),
        (19, 'Extension:', tl.extension_hours, 'Hours'),
        (20, 'Total Faculty Load:', tl.total_faculty_load, 'Hours'),
        (21, 'Classroom Teaching Hours:', data['classroom_hours'], 'Hours'),
        (22, 'Overload Units:', data['overload'], 'Hours'),
        (23, 'Compensatory Overtime Credit', tl.compensatory_credit, 'Hours'),
    ]
    for r, label, value, unit in right:
        merge(ws, f'G{r}:H{r}', label, f_label, Alignment(horizontal='left', vertical='center', shrink_to_fit=True))
        put(ws, f'I{r}', _num(value), f_value, Alignment(horizontal='center', vertical='center'), UNDER)
        put(ws, f'J{r}', unit, f_label, Alignment(horizontal='left', vertical='center'), UNDER)

    # ---- subjects table
    r = 28
    merge(ws, f'A{r}:D{r}', 'Subjects Taught', font(11, True), CENTER, thin)
    merge(ws, f'E{r}:E{r + 1}', 'Number of Units', font(9, True), CENTER, thin)
    merge(ws, f'F{r}:F{r + 1}', 'Number of Loads', font(9, True), CENTER, thin)
    merge(ws, f'G{r}:J{r}', 'Number of Hours Per Week', font(9, True), CENTER, thin)
    put(ws, f'A{r + 1}', 'Course Code', font(9, True), CENTER, BOX)
    merge(ws, f'B{r + 1}:D{r + 1}', 'Descriptive Title (NF Code) - Section', font(9, True), CENTER, thin)
    for col, text in zip('GHIJ', ['Lecture', 'Laboratory', 'Total', 'Man Hours']):
        put(ws, f'{col}{r + 1}', text, font(9, True), Alignment(horizontal='center', vertical='center', shrink_to_fit=True), BOX)
    ws.row_dimensions[r + 1].height = 20.25
    r += 2
    first_data = r
    for group in data['groups']:
        merge(ws, f'A{r}:J{r}', group['label'], font(10, True, AN), LEFT, thin)
        ws.row_dimensions[r].height = 16
        r += 1
        for row in group['rows']:
            put(ws, f'A{r}', row.course.code, font(11, False, AN), LEFT, BOX)
            merge(ws, f'B{r}:D{r}', row.description, font(10, False, AN), LEFT, thin)
            put(ws, f'E{r}', _num(row.units), font(11), CENTER, BOX)
            put(ws, f'F{r}', row.loads, font(11), CENTER, BOX)
            put(ws, f'G{r}', _num(row.lec), font(11), CENTER, BOX)
            put(ws, f'H{r}', _num(row.lab), font(11), CENTER, BOX)
            put(ws, f'I{r}', f'=(G{r}+H{r})*F{r}', font(11), CENTER, BOX)
            put(ws, f'J{r}', f'=I{r}', font(11), CENTER, BOX)
            ws.row_dimensions[r].height = 30 if len(row.description) > 42 else 18
            r += 1
    if r == first_data:
        merge(ws, f'A{r}:J{r}', 'No classes assigned yet.', font(10, False, AN, italic=True), CENTER, thin)
        r += 1
    put(ws, f'A{r}', 'TOTAL', font(11, True, AN), CENTER, BOX)
    merge(ws, f'B{r}:D{r}', '', None, None, thin)
    last_data = r - 1
    for col in 'EFGHIJ':
        put(ws, f'{col}{r}', f'=SUM({col}{first_data}:{col}{last_data})', font(11, True, AN), CENTER, BOX)
    ws.row_dimensions[r].height = 18
    total_row = r

    # ---- weekly grid (faculty view)
    r += 2
    blocks = []
    for m in data['meetings']:
        blocks.append((m.day, m.start, m.end, block_text(m, 'faculty'), course_fill(m.offering.course.code)))
    for b in data['blocks']:
        blocks.append((b.day, b.start, b.end, [b.label], PatternFill('solid', fgColor='FFF2F2F2')))
    put(ws, f'K{r}', None)
    grid_days = dict(FL_DAYS)
    last = write_grid(ws, r, ('A', 'A'), grid_days, blocks, hour_labels=False, row_height=18, border_side=thin,
                      block_font=font(9, False, AN), label_font=font(10, False, AN))
    # SUNDAY column kept for fidelity with the template
    merge(ws, f'K{r}:K{r}', 'SUNDAY', font(11, True), CENTER, thin)
    for rr in range(r + 1, last + 1):
        ws[f'K{rr}'].border = Border(left=thin, right=thin, top=thin, bottom=thin)

    # ---- signatories
    s = last + 2
    chair = ctx.get('chair_for')(faculty)
    dean = college.dean
    signatories(ws, s, ['A', 'G'], [
        ('Prepared by:', chair.printed_name if chair else '', f'Program Chair, {faculty.home_program.code}'),
        ('Noted by:', dean.printed_name if dean else '', f'Dean, {college.code}'),
    ], font(11, True, AN))
    signatories(ws, s + 5, ['A', 'G'], [
        ('Approved:', inst.vpaa_name, inst.vpaa_title),
        ('Conforme:', faculty.full_name.upper(), faculty.academic_rank),
    ], font(11, True, AN))
    page_setup(ws, landscape=False, last_col='K', last_row=s + 9)
    ws.page_setup.fitToHeight = 0 if total_row > 60 else 1
    return ws


# ============================================================================ Class Program

CP_WIDTHS = {'A': 2.5, 'B': 2.5, 'C': 8.7, 'D': 7.0, 'E': 13.0, 'F': 9.3, 'G': 13.3, 'H': 12.4, 'I': 12.0, 'J': 12.9,
             'K': 12.0, 'L': 12.0, 'M': 12.7, 'N': 11.4, 'O': 19.0, 'P': 18.7, 'Q': 26.1, 'R': 8.3}
CP_DAYS = {0: ('E', 'F'), 1: ('G', 'H'), 2: ('I', 'J'), 3: ('K', 'L'), 4: ('M', 'N'), 5: ('O', 'O')}


def class_program_sheet(ws, section, term, ctx):
    inst = ctx['inst']
    program = section.program
    college = program.college
    for col, w in CP_WIDTHS.items():
        ws.column_dimensions[col].width = w
    banner(ws, 'C1', 560)
    doc_box(ws, 'P', 'Q', 2, inst.class_program_code, inst)
    merge(ws, 'C7:R7', 'CLASS PROGRAM', font(15, True), CENTER)
    merge(ws, 'C9:R9', college.name.upper(), font(11, True), CENTER)
    merge(ws, 'C10:R10', term.form_label, font(11), CENTER)
    nowrap = Alignment(horizontal='left', vertical='center', wrap_text=False)
    put(ws, 'C12', f'Program: {program.code}', font(11), nowrap)
    put(ws, 'H12', f'Year Level: {section.year_level}', font(11), nowrap)
    put(ws, 'K12', f'Section: {section.letter}', font(11), nowrap)
    put(ws, 'P12', 'Adviser: ', font(11), Alignment(horizontal='right', vertical='center'))
    put(ws, 'Q12', section.adviser.full_name.upper() if section.adviser else '_________________', font(11, True), nowrap)

    offerings = ctx['section_offerings'](section)
    meetings = ctx['section_meetings'](section)
    blocks = [(m.day, m.start, m.end, block_text(m, 'section'), course_fill(m.offering.course.code)) for m in meetings]
    header = 14
    last = write_grid(ws, header, ('C', 'D'), CP_DAYS, blocks, hour_labels=True)

    # course list on the right (one entry per course, 2 rows each)
    merge(ws, f'P{header}:Q{header}', 'COURSE CODE - DESCRIPTIVE TITLE', font(11, True), CENTER, medium)
    put(ws, f'R{header}', 'UNITS', font(11, True), CENTER, BOX_M)
    courses = []
    for o in offerings:
        if o.course not in courses:
            courses.append(o.course)
    r = header + 1
    for course in courses:
        merge(ws, f'P{r}:Q{r + 1}', f'{course.code} - {course.title}', font(10), LEFT, medium)
        merge(ws, f'R{r}:R{r + 1}', _num(course.units), font(11), CENTER, medium)
        r += 2
    total_row = max(r, last - 1)
    if total_row > r:
        merge(ws, f'P{r}:Q{total_row - 1}', '', None, None, medium)
        merge(ws, f'R{r}:R{total_row - 1}', '', None, None, medium)
    merge(ws, f'P{total_row}:Q{total_row + 1}', 'TOTAL', font(11, True), CENTER, medium)
    merge(ws, f'R{total_row}:R{total_row + 1}', f'=SUM(R{header + 1}:R{total_row - 1})', font(11, True), CENTER, medium)
    end = max(last, total_row + 1)

    s = end + 1
    chair = program.chair
    dean = college.dean
    signatories(ws, s, ['C', 'J', 'P'], [
        ('Prepared by:', chair.printed_name if chair else '', f'Program Chair, {program.code}'),
        ('Noted by:', dean.printed_name if dean else '', f'Dean, {college.code}'),
        ('Approved by:', inst.vpaa_name, inst.vpaa_title),
    ])
    page_setup(ws, landscape=True, last_col='R', last_row=s + 3)
    return ws


# ============================================================================ Room Utilization

RU_WIDTHS = {'A': 2.5, 'B': 2.5, 'C': 8.7, 'D': 7.0, 'E': 13.0, 'F': 12.0, 'G': 13.3, 'H': 12.4, 'I': 12.0,
             'J': 12.9, 'K': 12.0, 'L': 15.5, 'M': 12.7, 'N': 11.4, 'O': 12.0, 'P': 12.0}
RU_DAYS = {0: ('E', 'F'), 1: ('G', 'H'), 2: ('I', 'J'), 3: ('K', 'L'), 4: ('M', 'N'), 5: ('O', 'P')}


def room_utilization_sheet(ws, room, term, ctx):
    inst = ctx['inst']
    for col, w in RU_WIDTHS.items():
        ws.column_dimensions[col].width = w
    banner(ws, 'C1', 540)
    doc_box(ws, 'L', 'M', 3, inst.room_utilization_code, inst, None, 'N')
    owner = room.building.college if room.building_id and room.building.college_id else ctx.get('default_college')
    merge(ws, 'C9:P9', owner.name.upper() if owner else '', font(11, True), CENTER)
    merge(ws, 'C11:P11', 'ROOM UTILIZATION', font(15, True), CENTER)
    merge(ws, 'C12:P12', term.form_label, font(11), CENTER)
    nowrap = Alignment(horizontal='left', vertical='center', wrap_text=False)
    put(ws, 'C13', f'ROOM: {room.code}', font(11, True), nowrap)
    put(ws, 'J13', f'Room In-Charge: {room.in_charge.code if room.in_charge_id else ""}', font(11, True), nowrap)

    meetings = ctx['room_meetings'](room)
    blocks = [(m.day, m.start, m.end, block_text(m, 'room'), course_fill(m.offering.course.code)) for m in meetings]
    last = write_grid(ws, 15, ('C', 'D'), RU_DAYS, blocks, hour_labels=True)
    s = last + 2
    dean = owner.dean if owner else None
    signatories(ws, s, ['C', 'K'], [
        ('Prepared by:', dean.printed_name if dean else '', f'Dean, {owner.code}' if owner else 'Dean'),
        ('Approved by:', inst.vpaa_name, inst.vpaa_title),
    ])
    page_setup(ws, landscape=True, last_col='P', last_row=s + 3)
    return ws


# ============================================================================ workbook assembly

def build_workbook(kind, items, term, ctx):
    """kind: 'faculty' | 'section' | 'room'. Returns xlsx bytes."""
    ctx.setdefault('inst', Institution.get())
    builder = {'faculty': faculty_load_sheet, 'section': class_program_sheet, 'room': room_utilization_sheet}[kind]
    wb = Workbook()
    wb.remove(wb.active)
    used = set()
    for item in items:
        if kind == 'faculty':
            name = item.short_name or item.full_name
        elif kind == 'section':
            name = item.code
        else:
            name = item.code
        ws = wb.create_sheet(sheet_title(name, used))
        builder(ws, item, term, ctx)
    if not wb.worksheets:
        ws = wb.create_sheet('Empty')
        ws['A1'] = 'Nothing to export.'
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()
