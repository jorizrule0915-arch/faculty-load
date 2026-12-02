"""Load the BSCPE pilot (2nd Semester A.Y. 2025-2026) from the office's own Excel workbooks.

Reads:
  Excel/FM-SNSU-ACAD-07-1 Class Program.xlsx   -> sections, courses, every class block (day/time/room/instructor)
  Excel/FM-SNSU-ACAD-07-2 Faculty Load.xlsx    -> faculty profiles, load hours, Regular/Extra/Service categories
  Excel/FM-SNSU-ACAD-07-3 Room Utilization.xlsx -> room list and room in-charge
"""
import re
import warnings
from decimal import Decimal
from pathlib import Path

import openpyxl
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from academics.models import Building, College, Course, Faculty, Program, Room, Section, Term
from scheduling import timegrid
from scheduling.models import ClassOffering, FacultyTermLoad, Meeting

from .import_legacy import ensure_colleges

warnings.filterwarnings('ignore', module='openpyxl')

DAY_NAMES = {d.upper(): i for i, d in enumerate(timegrid.DAYS)}
ROOM_RE = re.compile(r'\b(EB|COT|SB|CTE|ROOM|RM)\s*(\d{3})\b|\bTBA\b|\b(\d{3})\b', re.I)
GROUP_RE = re.compile(r'^([A-Z]+)\s?(\d)([A-Z])(\d)?$')
TITLES = ('ENGR.', 'DR.', 'MS.', 'MR.', 'MRS.', 'PROF.', 'ENGR', 'DR', 'MS', 'MR')
BUILDINGS = {'EB': ('Engineering Building', 'COE'), 'CTE': ('College of Teacher Education Building', 'CTE'),
             'SB': ('Science Building', None), 'COT': ('COT Building', None), 'ROOM': ('Other rooms', None)}


def norm(text):
    return ' '.join(str(text or '').split())


def code_key(code):
    return norm(re.sub(r'\(.*?\)', '', code)).upper()


def room_code(raw):
    raw = norm(raw).upper().replace('ROOM ', '').replace('RM ', '')
    m = re.match(r'^(EB|COT|SB|CTE)\s*(\d{3})', raw)
    if m:
        return f'{m.group(1)} {m.group(2)}'
    m = re.match(r'^(\d{3})', raw)
    if m:
        return f'ROOM {m.group(1)}'
    return None


class Command(BaseCommand):
    help = 'Import the BSCPE pilot schedule from the Excel templates in ./Excel'

    def add_arguments(self, parser):
        parser.add_argument('--dir', default=str(Path(settings.BASE_DIR) / 'Excel'))
        parser.add_argument('--program', default='BSCPE')

    @transaction.atomic
    def handle(self, *args, **opts):
        folder = Path(opts['dir'])
        files = {k: next(folder.glob(f'FM-SNSU-ACAD-07-{k}*.xlsx'), None) for k in (1, 2, 3)}
        if not all(files.values()):
            raise CommandError(f'Expected the three FM-SNSU-ACAD-07-1/2/3 workbooks in {folder}')
        ensure_colleges()
        coe = College.objects.get(code='COE')
        self.program, _ = Program.objects.get_or_create(
            code=opts['program'], defaults={'name': 'Bachelor of Science in Computer Engineering', 'college': coe})
        self.term = None
        self.rooms = {}
        self.faculty = {}
        self.import_rooms(files[3])
        self.import_faculty(files[2])
        self.import_class_program(files[1])
        self.detect_combined()
        self.apply_categories(files[2])
        self.stdout.write(self.style.SUCCESS(
            f'Pilot imported: {Section.objects.filter(term=self.term).count()} sections, '
            f'{ClassOffering.objects.filter(term=self.term).count()} classes, '
            f'{Meeting.objects.filter(offering__term=self.term).count()} meetings, '
            f'{Faculty.objects.count()} faculty, {Room.objects.count()} rooms.'))

    # ------------------------------------------------------------------ rooms
    def building(self, prefix):
        name, college_code = BUILDINGS.get(prefix, (prefix, None))
        b, _ = Building.objects.get_or_create(code=prefix, defaults={
            'name': name, 'college': College.objects.filter(code=college_code).first() if college_code else None})
        return b

    def room(self, code):
        if not code:
            return None
        if code not in self.rooms:
            prefix = code.split()[0]
            self.rooms[code], _ = Room.objects.get_or_create(code=code, defaults={'building': self.building(prefix)})
        return self.rooms[code]

    def import_rooms(self, path):
        wb = openpyxl.load_workbook(path, data_only=True)
        for ws in wb.worksheets:
            code = room_code(re.sub(r'\(\d\)', '', ws.title))
            if not code:
                continue
            r = self.room(code)
            for row in ws.iter_rows(min_row=10, max_row=16):
                for c in row:
                    if isinstance(c.value, str) and 'In-Charge' in c.value:
                        prog = c.value.split(':', 1)[-1].strip().upper()
                        p = Program.objects.filter(code=prog).first()
                        if p and not r.in_charge_id:
                            r.in_charge = p
                            r.save(update_fields=['in_charge'])
        self.stdout.write(f'  rooms: {len(self.rooms)}')

    # ------------------------------------------------------------------ faculty
    def surname(self, name):
        parts = norm(name).split(',')[0].split()
        return parts[-1].upper().rstrip('.') if parts else ''

    def get_faculty(self, block_name):
        """Find (or create) an instructor from the short name printed in a class block."""
        block_name = norm(block_name).upper()
        if not block_name or block_name == 'TBA':
            return None
        key = self.surname(block_name)
        if key in self.faculty:
            f = self.faculty[key]
            if not f.short_name:
                f.short_name = block_name
                f.save(update_fields=['short_name'])
            return f
        f, _ = Faculty.objects.get_or_create(full_name=block_name, defaults={
            'short_name': block_name, 'home_program': self.program, 'employment_type': 'part_time'})
        self.faculty[key] = f
        return f

    def import_faculty(self, path):
        wb = openpyxl.load_workbook(path, data_only=True)
        chosen = {}
        for ws in wb.worksheets:
            if ws.sheet_state != 'visible' or ws.title.lower().startswith(('sample', 'sheet')):
                continue
            name = norm(ws['C14'].value)
            if not name:
                continue
            key = self.surname(name)
            official = 'official' in ws.title.lower()
            if key not in chosen or official:
                chosen[key] = ws
        for key, ws in chosen.items():
            v = lambda ref: ws[ref].value  # noqa: E731
            qual = ' '.join(norm(v(r)) for r in ('C16', 'C17', 'C18') if v(r))
            rank = norm(v('C15'))
            emp = 'lecturer' if 'lecturer' in rank.lower() else ('part_time' if 'part' in rank.lower() else 'regular')
            years = re.search(r'\d+', str(v('C22') or ''))
            fields = {
                'full_name': norm(v('C14')).upper(), 'home_program': self.program, 'academic_rank': rank,
                'educational_qualification': qual, 'eligibility': norm(v('C20')), 'certificates': norm(v('C21')),
                'years_in_service': int(years.group()) if years else None, 'employment_type': emp}
            # Same person may already exist from the old system under a shorter name ("LEVI CORVERA").
            f = next((x for x in Faculty.objects.all() if self.surname(x.full_name) == key), None)
            if f:
                for k, val in fields.items():
                    setattr(f, k, val)
                f.save()
            else:
                f = Faculty.objects.create(**fields)
            self.faculty[key] = f
        self.load_sheets = chosen
        self.stdout.write(f'  faculty profiles: {len(chosen)}')

    # ------------------------------------------------------------------ class program
    def parse_term(self, label):
        label = norm(label)
        sem = '2nd' if 'second' in label.lower() else ('1st' if 'first' in label.lower() else 'summer')
        sy = re.search(r'(\d{4})\s*-\s*(\d{4})', label)
        term, _ = Term.objects.get_or_create(school_year=f'{sy.group(1)}-{sy.group(2)}', semester=sem)
        if not Term.objects.filter(is_current=True).exists():
            term.is_current = True
            term.save()
        return term

    def import_class_program(self, path):
        wb = openpyxl.load_workbook(path, data_only=True)
        courses = {}
        for ws in wb.worksheets:
            if ws.sheet_state != 'visible':
                continue
            header_row, cols = None, {}
            for row in ws.iter_rows(min_row=1, max_row=30):
                for c in row:
                    val = norm(c.value).upper()
                    if val == 'TIME':
                        header_row = c.row
                    if header_row and c.row == header_row:
                        if val in DAY_NAMES:
                            cols[c.column] = DAY_NAMES[val]
                        elif val.startswith('COURSE CODE'):
                            cols['list'] = c.column
                        elif val == 'UNITS':
                            cols['units'] = c.column
                if header_row:
                    break
            if not header_row:
                continue
            info = ' '.join(norm(c.value) for row in ws.iter_rows(min_row=header_row - 4, max_row=header_row - 1) for c in row if c.value)
            if self.term is None:
                term_label = next((norm(c.value) for row in ws.iter_rows(min_row=1, max_row=header_row) for c in row
                                   if c.value and 'A.Y.' in str(c.value)), '')
                self.term = self.parse_term(term_label)
            year = int(re.search(r'Year Level:\s*(\d)', info).group(1))
            letter = re.search(r'Section:\s*([A-Z])', info).group(1)
            section, _ = Section.objects.get_or_create(program=self.program, term=self.term, year_level=year, letter=letter)

            # course list
            sheet_courses = []
            r = header_row + 1
            while r < header_row + 40:
                text = norm(ws.cell(r, cols['list']).value)
                if text.upper() == 'TOTAL':
                    break
                paren = re.match(r'^(.+?\))\s+(.+)$', text)
                if text and (' - ' in text or paren):
                    if ' - ' in text:
                        code, title = [norm(x) for x in text.split(' - ', 1)]
                    else:  # "PE 4 (PATHFIT 4) Choice of Dance Sports, ..."
                        code, title = norm(paren.group(1)), norm(paren.group(2))
                    units = Decimal(str(ws.cell(r, cols['units']).value or 0))
                    hours = ws.cell(r + 1, cols['units'] + 1).value or ws.cell(r, cols['units'] + 1).value
                    hours = Decimal(str(hours)) if str(hours or '').strip().replace('.', '').isdigit() else units
                    lab_units = (hours - units) / 2 if hours > units and (hours - units) % 2 == 0 else Decimal(0)
                    lec_units = units - lab_units
                    course, _ = Course.objects.update_or_create(
                        program=self.program, curriculum='BSCpE', code=code,
                        defaults=dict(title=title, year_level=year, semester=self.term.semester,
                                      lec_units=lec_units, lab_units=lab_units, lec_hours=lec_units,
                                      lab_hours=lab_units * 3,
                                      needs_room=not code.upper().startswith(('NSTP', 'PE '))))
                    sheet_courses.append(course)
                    courses[code_key(code)] = course
                r += 1

            # class blocks
            for rng in ws.merged_cells.ranges:
                if rng.min_row <= header_row or rng.min_col not in cols or not isinstance(cols[rng.min_col], int):
                    continue
                text = norm(ws.cell(rng.min_row, rng.min_col).value)
                if not text or 'BREAK' in text.upper().replace(' ', ''):
                    continue
                day = cols[rng.min_col]
                start = timegrid.DAY_START + (rng.min_row - header_row - 1) * 30
                end = timegrid.DAY_START + (rng.max_row - header_row) * 30
                self.add_block(section, sheet_courses, day, start, end, text)
        self.stdout.write(f'  term {self.term}: courses {len(courses)}')
        self.import_signatories(wb.worksheets[0])

    def import_signatories(self, ws):
        """Names printed under Prepared by / Noted by / Approved by become the accounts' signatory names."""
        from accounts.models import User
        from academics.models import Institution
        for row in ws.iter_rows():
            for c in row:
                if norm(c.value).lower() != 'prepared by:':
                    continue
                for rr in range(c.row + 1, c.row + 4):
                    entries = [(norm(x.value), norm(ws.cell(rr + 1, x.column).value)) for x in ws[rr] if norm(x.value)]
                    if not entries:
                        continue
                    for name, position in entries:
                        pos = position.lower()
                        if 'program chair' in pos:
                            User.objects.filter(role='chair', program=self.program, signatory_name='').update(signatory_name=name)
                        elif pos.startswith('dean'):
                            User.objects.filter(role='dean', college=self.program.college, signatory_name='').update(signatory_name=name)
                        elif 'academic affairs' in pos:
                            inst = Institution.get()
                            inst.vpaa_name, inst.vpaa_title = name, position
                            inst.save()
                    return

    def add_block(self, section, sheet_courses, day, start, end, text):
        upper = text.upper()
        best = None
        for c in sheet_courses:
            k = code_key(c.code)
            if upper.startswith(k) and (best is None or len(k) > len(code_key(best.code))):
                best = c
        if best is None:
            first = upper.split()[0]
            best = next((c for c in sheet_courses if code_key(c.code).startswith(first)), None)
        if best is None:
            self.stderr.write(f'  ? {section.code}: cannot match block "{text}"')
            return
        rest = upper[len(code_key(best.code)):].strip() if upper.startswith(code_key(best.code)) else ' '.join(upper.split()[1:])
        group = 0
        tokens = rest.split()
        # section/group label, written as "CPE1A1" or "CPE 2A1"
        if len(tokens) > 1 and GROUP_RE.match(tokens[0] + tokens[1]) and not GROUP_RE.match(tokens[0]):
            tokens = [tokens[0] + tokens[1]] + tokens[2:]
        if tokens and GROUP_RE.match(tokens[0]):
            g = GROUP_RE.match(tokens[0])
            group = int(g.group(4) or 0)
            tokens = tokens[1:]
        rest = ' '.join(tokens)
        room = None
        m = ROOM_RE.search(rest)
        if m and m.group(0) != 'TBA':
            room = self.room(room_code(m.group(0)))
        who = rest
        if m:
            who = (rest[:m.start()] + ' ' + rest[m.end():]).strip()
        instructor = self.get_faculty(who) if who else None

        if group and best.lab_groups < group:
            best.lab_groups = group
            best.save(update_fields=['lab_groups'])
        if group:
            defaults = dict(lab_units=best.lab_units or best.units, lab_hours=best.lab_hours or best.lec_hours)
        else:
            defaults = dict(lec_units=best.lec_units, lab_units=best.lab_units, lec_hours=best.lec_hours, lab_hours=best.lab_hours)
        offering, _ = ClassOffering.objects.get_or_create(section=section, course=best, group=group,
                                                          defaults=dict(term=self.term, **defaults))
        if offering.combined_into_id:
            return  # already combined: it attends the host class's meetings
        if instructor and not offering.instructor_id:
            offering.instructor = instructor
            offering.save(update_fields=['instructor'])
        if room and offering.lab_hours and room.room_type != Room.LAB:
            room.room_type = Room.LAB
            room.save(update_fields=['room_type'])
        Meeting.objects.get_or_create(offering=offering, day=day, start=start, end=end,
                                      defaults={'room': room, 'locked': True, 'note': 'Imported from the office class program.'})

    # ------------------------------------------------------------------ combined classes
    def detect_combined(self):
        """Same course, same instructor, same days/times/room in two sections = one combined class."""
        from scheduling.services import combine
        signature = {}
        merged = 0
        offerings = (ClassOffering.objects.filter(term=self.term, combined_into__isnull=True)
                     .select_related('section').prefetch_related('meetings')
                     .order_by('section__year_level', 'section__letter', 'group'))
        for o in offerings:
            sig = (o.course_id, o.instructor_id, o.group > 0,
                   tuple(sorted((m.day, m.start, m.end, m.room_id) for m in o.meetings.all())))
            if not sig[3]:
                continue
            if sig in signature:
                combine(o, signature[sig])
                merged += 1
            else:
                signature[sig] = o
        self.stdout.write(f'  combined classes detected: {merged}')

    # ------------------------------------------------------------------ load categories & hours
    def apply_categories(self, path):
        for key, ws in self.load_sheets.items():
            f = self.faculty.get(key)
            if not f:
                continue
            v = lambda ref: ws[ref].value  # noqa: E731
            num = lambda ref: Decimal(str(v(ref))) if isinstance(v(ref), (int, float)) else Decimal(0)  # noqa: E731
            designation = norm(v('J14'))
            designation = re.sub(r'^Hours\s*', '', designation).strip('() ')
            FacultyTermLoad.objects.update_or_create(faculty=f, term=self.term, defaults=dict(
                designation=designation, designation_hours=num('I14'), teaching_load_hours=num('I15') or Decimal(21),
                consultation_hours=num('I16'), research_hours=num('I17'), other_duties_hours=num('I18'),
                extension_hours=num('I19'), compensatory_credit=num('I23')))
            category = ClassOffering.REGULAR
            for row in ws.iter_rows(min_row=29, max_row=45, max_col=2):
                a, b = norm(row[0].value).upper(), norm(row[1].value)
                if a.startswith('REGULAR'):
                    category = ClassOffering.REGULAR
                elif a.startswith('EXTRA'):
                    category = ClassOffering.EXTRA
                elif a.startswith('SERVICE'):
                    category = ClassOffering.SERVICE
                elif a == 'TOTAL':
                    break
                elif a and b:
                    for label in self.section_labels(b):
                        o = (ClassOffering.objects.filter(term=self.term, course__code__iexact=a, instructor=f)
                             .select_related('section').all())
                        for off in o:
                            if off.own_label.replace(' ', '') == label:
                                off.category = category
                                off.save(update_fields=['category'])

    def section_labels(self, description):
        out = []
        for group in re.findall(r'\(([^)]*)\)', description):
            tokens = [t.replace(' ', '').upper() for t in group.split('/')]
            if not tokens or not re.match(r'^[A-Z]+\d', tokens[0]):
                continue
            prefix = re.match(r'^([A-Z]+)', tokens[0]).group(1)
            for t in tokens:
                out.append(t if t.startswith(prefix) else prefix + t)
        return out
