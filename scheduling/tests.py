import io
from decimal import Decimal

import openpyxl
from django.test import TestCase

from accounts.models import User
from academics.models import Building, College, Course, Faculty, Program, Room, Section, Term

from . import services, solver, timegrid
from .exporting.xlsx import build_workbook
from .models import ClassOffering, FacultyTermLoad, Meeting


class Base(TestCase):
    def setUp(self):
        self.coe = College.objects.create(code='COE', name='College of Engineering')
        self.cas = College.objects.create(code='CAS', name='College of Arts and Sciences')
        self.p = Program.objects.create(code='BSCPE', name='BS Computer Engineering', college=self.coe)
        self.term = Term.objects.create(school_year='2025-2026', semester='2nd', is_current=True)
        eb = Building.objects.create(code='EB', name='Engineering Building', college=self.coe)
        sb = Building.objects.create(code='SB', name='Science Building', college=self.cas)
        self.lec = Room.objects.create(code='EB 401', building=eb)
        self.lec2 = Room.objects.create(code='SB 201', building=sb)
        self.lab = Room.objects.create(code='EB 204', building=eb, room_type=Room.LAB)
        self.lab2 = Room.objects.create(code='EB 205', building=eb, room_type=Room.LAB)
        self.a = Faculty.objects.create(full_name='ENGR. NIEL CARLO D. ASGAR', home_program=self.p)
        self.b = Faculty.objects.create(full_name='ENGR. LUCILYN C. BORJA', home_program=self.p)
        self.s1a = Section.objects.create(program=self.p, term=self.term, year_level=1, letter='A')
        self.s1b = Section.objects.create(program=self.p, term=self.term, year_level=1, letter='B')
        self.math = Course.objects.create(program=self.p, code='Math 112', title='Calculus 2', year_level=1, semester='2nd',
                                          lec_units=3, lec_hours=3)
        self.dsa = Course.objects.create(program=self.p, code='CpE 263', title='Data Structures', year_level=1, semester='2nd',
                                         lab_units=2, lab_hours=6, lab_groups=2)

    def offering(self, course, section, group=0, instructor=None, category='regular'):
        return ClassOffering.objects.create(
            term=self.term, section=section, course=course, group=group, instructor=instructor, category=category,
            lec_units=course.lec_units if not group else 0, lab_units=course.lab_units,
            lec_hours=course.lec_hours if not group else 0, lab_hours=course.lab_hours)


class ConflictTests(Base):
    def test_instructor_room_and_section_conflicts(self):
        o1 = self.offering(self.math, self.s1a, instructor=self.a)
        o2 = self.offering(self.math, self.s1b, instructor=self.a)
        Meeting.objects.create(offering=o1, day=0, start=540, end=630, room=self.lec)
        problems = services.meeting_conflicts(o2, 0, 570, 660, self.lec)
        self.assertTrue(any('already teaches' in p for p in problems))
        self.assertTrue(any('EB 401 is used' in p for p in problems))
        self.assertEqual(services.meeting_conflicts(o2, 1, 570, 660, self.lec), [])

    def test_lab_groups_may_overlap_but_not_whole_section(self):
        g1 = self.offering(self.dsa, self.s1a, group=1, instructor=self.a)
        g2 = self.offering(self.dsa, self.s1a, group=2, instructor=self.b)
        whole = self.offering(self.math, self.s1a, instructor=self.b)
        Meeting.objects.create(offering=g1, day=0, start=540, end=720, room=self.lab)
        self.assertEqual(services.meeting_conflicts(g2, 0, 540, 720, self.lab2), [])
        self.assertTrue(services.meeting_conflicts(whole, 0, 600, 690, self.lec))

    def test_noon_break_blocked(self):
        o = self.offering(self.math, self.s1a, instructor=self.a)
        self.assertTrue(any('Noon' in p for p in services.meeting_conflicts(o, 0, 690, 780, self.lec)))

    def test_extra_load_before_five_is_a_warning(self):
        o = self.offering(self.math, self.s1a, instructor=self.a, category='extra')
        self.assertTrue(services.policy_warnings(o, 0, 540, 630, self.lec))
        self.assertFalse(services.policy_warnings(o, 0, timegrid.EVENING_START, timegrid.EVENING_START + 90, self.lec))


class CombinedAndLoadTests(Base):
    def test_combined_class_is_one_load_and_blocks_both_sections(self):
        host = self.offering(self.math, self.s1a, instructor=self.b)
        child = self.offering(self.math, self.s1b, instructor=self.b)
        services.combine(child, host)
        Meeting.objects.create(offering=host, day=0, start=480, end=570, room=self.lec)
        data = services.faculty_load(self.b, self.term)
        self.assertEqual(data['rows'][0].loads, 1)
        self.assertEqual(data['rows'][0].sections_label, 'CPE1A/1B')
        self.assertEqual(data['classroom_hours'], Decimal(3))
        other = self.offering(self.dsa, self.s1b, group=1, instructor=self.a)
        self.assertTrue(any('CPE1B1 already has' in p for p in services.meeting_conflicts(other, 0, 480, 660, self.lab)))
        self.assertEqual(services.term_conflicts(self.term), [])

    def test_load_totals_follow_form_formula(self):
        FacultyTermLoad.objects.create(faculty=self.a, term=self.term, teaching_load_hours=6)
        for g in (1, 2):
            self.offering(self.dsa, self.s1a, group=g, instructor=self.a)
        data = services.faculty_load(self.a, self.term)
        row = data['rows'][0]
        self.assertEqual((row.loads, row.lab, row.total), (2, Decimal(6), Decimal(12)))  # (Lec+Lab) x Loads
        self.assertEqual(data['overload'], Decimal(6))
        self.assertTrue(data['over_regular_cap'])
        services.suggest_categories(self.a, self.term, self.p)
        cats = sorted(ClassOffering.objects.filter(instructor=self.a).values_list('category', flat=True))
        self.assertEqual(cats, ['extra', 'regular'])


class SolverTests(Base):
    def test_solver_places_everything_without_conflicts(self):
        for s in (self.s1a, self.s1b):
            services.generate_offerings(s)
        offs = list(ClassOffering.objects.all())
        for i, o in enumerate(offs):
            o.instructor = self.a if i % 2 else self.b
            o.save()
        extra = offs[0]
        extra.category = 'extra'
        extra.save()
        run = solver.run(self.p, self.term, time_limit=10)
        self.assertEqual(run.unplaced, 0, run.issues)
        self.assertEqual(services.term_conflicts(self.term), [])
        for m in Meeting.objects.select_related('offering', 'room'):
            self.assertIsNone(timegrid.in_fixed_band(m.start, m.end))
            if m.offering.lab_hours and not m.offering.lec_hours:
                self.assertTrue(m.room.is_lab)
                self.assertEqual(m.minutes, 180)
            if m.offering.category != 'regular' and m.day != timegrid.SATURDAY:
                self.assertGreaterEqual(m.start, timegrid.EVENING_START)
            if m.offering.category == 'regular' and m.day != timegrid.SATURDAY:
                self.assertLessEqual(m.end, timegrid.REGULAR_END)
            self.assertTrue(m.note)

    def test_locked_blocks_stay(self):
        o = self.offering(self.math, self.s1a, instructor=self.a)
        m = Meeting.objects.create(offering=o, day=2, start=480, end=570, room=self.lec2, locked=True)
        solver.run(self.p, self.term, time_limit=5)
        m.refresh_from_db()
        self.assertEqual((m.day, m.start, m.room_id), (2, 480, self.lec2.pk))
        self.assertEqual(sum(x.minutes for x in o.meetings.all()), 180)

    def test_unplaceable_class_reports_reason(self):
        o = self.offering(self.dsa, self.s1a, group=1, instructor=self.a)
        Room.objects.filter(room_type=Room.LAB).update(is_active=False)
        run = solver.run(self.p, self.term, time_limit=5)
        self.assertEqual(run.placed, 0)
        self.assertTrue(any('no laboratory' in i['text'] for i in run.issues))
        self.assertFalse(o.meetings.exists())


class ExportTests(Base):
    def test_workbooks_have_no_overlapping_merges(self):
        o1 = self.offering(self.math, self.s1a, instructor=self.a)
        o2 = self.offering(self.math, self.s1b, instructor=self.b)
        Meeting.objects.create(offering=o1, day=0, start=480, end=570, room=self.lec)
        Meeting.objects.create(offering=o2, day=0, start=510, end=600, room=self.lec)  # deliberate conflict
        Meeting.objects.create(offering=o2, day=1, start=690, end=780, room=self.lec)  # through the noon band
        ctx = {'chair_for': lambda f: None, 'section_offerings': lambda s: list(s.offerings.all()),
               'section_meetings': lambda s: list(services.section_meetings(s)),
               'room_meetings': lambda r: list(Meeting.objects.filter(room=r)), 'default_college': self.coe}
        for kind, items in (('faculty', [self.a, self.b]), ('section', [self.s1a, self.s1b]), ('room', [self.lec])):
            wb = openpyxl.load_workbook(io.BytesIO(build_workbook(kind, items, self.term, dict(ctx))))
            for ws in wb.worksheets:
                seen = set()
                for rng in ws.merged_cells.ranges:
                    for cell in rng.cells:
                        self.assertNotIn(cell, seen, f'{kind} {ws.title} overlaps at {cell}')
                        seen.add(cell)


class AccessTests(Base):
    def test_dean_is_read_only_and_chair_can_edit(self):
        dean = User.objects.create_user('dean', password='x', role='dean', college=self.coe)
        chair = User.objects.create_user('chair', password='x', role='chair', program=self.p, college=self.coe)
        self.assertFalse(services.can_edit(dean, self.p, self.term))
        self.assertTrue(services.can_edit(chair, self.p, self.term))
        self.client.force_login(dean)
        self.assertEqual(self.client.get('/dashboard/').status_code, 200)
        resp = self.client.post('/schedule/auto/')
        self.assertEqual(resp.status_code, 302)
        self.assertFalse(Meeting.objects.exists())


class OnboardingTests(Base):
    """Any program (not only BSCPE) can be created, set up from Excel and scheduled."""

    def setUp(self):
        super().setUp()
        self.admin = User.objects.create_user('root', password='x' * 10, role='admin')
        self.ccis = College.objects.create(code='CCIS', name='College of Computing and Information Sciences')

    def _xlsx(self, client, kind, rows):
        wb = openpyxl.load_workbook(io.BytesIO(client.get(f'/upload/{kind}/template/').content))
        ws = wb.active
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                ws.cell(row=3 + i, column=1 + j, value=v)
        buf = io.BytesIO()
        wb.save(buf)
        buf.seek(0)
        buf.name = f'{kind}.xlsx'
        return buf

    def test_admin_adds_program_and_chair_who_sets_up_from_excel(self):
        self.client.force_login(self.admin)
        self.client.post('/manage/', {'action': 'program', 'p-college': self.ccis.pk, 'p-code': 'bsit',
                                      'p-name': 'BS Information Technology', 'p-section_prefix': ''})
        bsit = Program.objects.get(code='BSIT')
        self.assertEqual(bsit.prefix, 'IT')
        self.client.post('/manage/', {'action': 'account', 'a-role': 'chair', 'a-username': 'itchair',
                                      'a-full_name': 'IT Chair', 'a-program': bsit.pk, 'a-is_active': 'on',
                                      'a-password': 'longenough1'})
        chair = User.objects.get(username='itchair')
        self.assertEqual(chair.college, self.ccis)
        self.assertFalse(chair.tutorial_seen)
        # one chair per program
        r = self.client.post('/manage/', {'action': 'account', 'a-role': 'chair', 'a-username': 'itchair2',
                                          'a-program': bsit.pk, 'a-is_active': 'on', 'a-password': 'longenough1'})
        self.assertContains(r, 'already has a chair')

        c = self.client_class()
        c.force_login(chair)
        r = c.get('/dashboard/')                   # first: the start-of-term welcome (no earlier term to reuse)
        self.assertContains(r, 'welcomeModal')
        self.assertContains(r, 'data-tour-auto="0"')
        c.post('/term-setup/', {'action': 'fresh'})
        self.assertContains(c.get('/sections/'), 'data-tour-auto="1"')   # then the guided tour
        c.post('/upload/courses/', {'file': self._xlsx(c, 'courses', [
            ('IT 101', 'Intro to Computing', 1, '2nd', 2, 1),
            ('GE 5', 'Purposive Communication', 1, '2nd', 3, 0),
            ('BAD', 'No semester', 1, 'fall', 1, 0)])})
        self.assertEqual(Course.objects.filter(program=bsit).count(), 2)
        it101 = Course.objects.get(program=bsit, code='IT 101')
        self.assertEqual((it101.lec_hours, it101.lab_hours), (2, 3))
        c.post('/upload/faculty/', {'file': self._xlsx(c, 'faculty', [('Mr. Juan Dela Cruz', '', 'part-time')])})
        f = Faculty.objects.get(home_program=bsit)
        self.assertEqual((f.block_name, f.employment_type), ('MR. DELA CRUZ', 'part_time'))
        c.post('/sections/', {'year_level': 1, 'letter': 'A'})
        self.assertEqual(ClassOffering.objects.filter(section__program=bsit).count(), 2)
        self.assertEqual(Section.objects.get(program=bsit).code, 'IT1A')

        c.post('/tutorial/done/')
        chair.refresh_from_db()
        self.assertTrue(chair.tutorial_seen)
        self.assertEqual(c.get('/manage/').status_code, 403)

    def test_only_admin_sees_all_colleges_chairs_stay_in_their_program(self):
        bsit = Program.objects.create(code='BSIT', name='BS Information Technology', college=self.ccis)
        chair = User.objects.create_user('cpechair', password='x' * 10, role='chair', program=self.p, college=self.coe)
        dean = User.objects.create_user('coedean', password='x' * 10, role='dean', college=self.coe)

        self.client.force_login(self.admin)
        r = self.client.get('/dashboard/')
        for code in ('COE', 'CAS', 'CCIS'):
            self.assertContains(r, f'/colleges/{code}/')
        self.assertContains(self.client.get('/colleges/ccis/'), f'/programs/{bsit.pk}/')

        self.client.force_login(chair)
        r = self.client.get('/dashboard/')
        self.assertNotContains(r, 'href="/colleges/')
        self.assertContains(r, 'BS Computer Engineering')
        self.assertEqual(self.client.get('/colleges/COE/').status_code, 403)
        self.assertEqual(self.client.get(f'/programs/{bsit.pk}/').status_code, 404)
        r = self.client.get(f'/programs/{self.p.pk}/')
        self.assertContains(r, 'Calculus 2')
        self.assertContains(r, 'CPE1A')
        self.assertContains(r, 'ENGR. NIEL CARLO D. ASGAR')

        self.client.force_login(dean)
        r = self.client.get('/dashboard/')       # the dean's dashboard is their college
        self.assertContains(r, f'/programs/{self.p.pk}/')
        self.assertNotContains(r, f'/programs/{bsit.pk}/')
        self.assertEqual(self.client.get('/colleges/CCIS/').status_code, 403)

    def test_other_programs_classes_show_only_as_in_use(self):
        bsit = Program.objects.create(code='BSIT', name='BS Information Technology', college=self.ccis)
        it_sec = Section.objects.create(program=bsit, term=self.term, year_level=1, letter='A')
        it_course = Course.objects.create(program=bsit, code='IT 999', title='Secret', year_level=1, semester='2nd',
                                          lec_units=3, lec_hours=3)
        o = ClassOffering.objects.create(term=self.term, section=it_sec, course=it_course, lec_units=3, lec_hours=3)
        Meeting.objects.create(offering=o, day=2, start=600, end=690, room=self.lec)
        chair = User.objects.create_user('cpechair2', password='x' * 10, role='chair', program=self.p, college=self.coe)
        self.client.force_login(chair)
        for url in (f'/schedule/?view=room&id={self.lec.pk}', f'/rooms/{self.lec.pk}/'):
            r = self.client.get(url)
            self.assertContains(r, 'In use')
            self.assertNotContains(r, 'IT 999')
        self.client.force_login(self.admin)
        self.assertContains(self.client.get(f'/rooms/{self.lec.pk}/'), 'IT 999')

    def test_program_search_suggests_and_creates_a_program_with_its_chair(self):
        self.client.force_login(self.admin)
        r = self.client.get('/manage/')
        data = r.context['program_search']
        suggested = {s['code'] for s in data['suggested']}
        self.assertIn('BSCE', suggested)                    # Civil Engineering offered although not added yet
        self.assertIn('BSIT', suggested)                    # CCIS exists in this test
        self.assertNotIn('BSCPE', suggested)                # already added -> listed as existing instead
        self.assertIn('BSCPE', {e['code'] for e in data['existing']})
        self.assertNotIn('BSA', suggested)                  # CBT does not exist here, so no CBT suggestions
        self.assertContains(r, 'program-search-data')
        # Picking the suggestion creates BSCE under COE together with its chair.
        r = self.client.post('/manage/', {'action': 'account', 'a-role': 'chair', 'a-username': 'cechair',
                                          'a-full_name': 'CE Chair', 'a-program': '', 'a-new_program': 'BSCE',
                                          'a-is_active': 'on', 'a-password': 'longenough1'}, follow=True)
        ce = Program.objects.get(code='BSCE')
        self.assertEqual((ce.college, ce.name, ce.prefix), (self.coe, 'Bachelor of Science in Civil Engineering', 'CE'))
        chair = User.objects.get(username='cechair')
        self.assertEqual((chair.program, chair.college), (ce, self.coe))
        self.assertContains(r, 'Program BSCE')
        # Now it is "already in the system", not a suggestion; a second chair is refused as usual.
        self.assertNotIn('BSCE', {s['code'] for s in self.client.get('/manage/').context['program_search']['suggested']})
        r = self.client.post('/manage/', {'action': 'account', 'a-role': 'chair', 'a-username': 'cechair2',
                                          'a-new_program': 'BSCE', 'a-is_active': 'on', 'a-password': 'longenough1'})
        self.assertContains(r, 'already has a chair')
        # Codes outside the list cannot be injected; a failed account creates no program.
        r = self.client.post('/manage/', {'action': 'account', 'a-role': 'chair', 'a-username': 'x1',
                                          'a-new_program': 'BSHACK', 'a-is_active': 'on', 'a-password': 'longenough1'})
        self.assertContains(r, 'not in the suggestion list')
        r = self.client.post('/manage/', {'action': 'account', 'a-role': 'chair', 'a-username': 'x2',
                                          'a-new_program': 'BSEE', 'a-is_active': 'on', 'a-password': 'short'})
        self.assertFalse(Program.objects.filter(code='BSEE').exists())


class ReuseTests(Base):
    """Next year's same semester can reuse this year's setup; only real changes are flagged."""

    def setUp(self):
        super().setUp()
        self.chair = User.objects.create_user('reusechair', password='x' * 10, role='chair', program=self.p, college=self.coe)
        self.m1 = self.offering(self.math, self.s1a, instructor=self.a)
        self.m2 = self.offering(self.math, self.s1b, instructor=self.a)
        self.m2.combined_into = self.m1
        self.m2.save()
        self.g1 = self.offering(self.dsa, self.s1a, group=1, instructor=self.b, category='extra')
        Meeting.objects.create(offering=self.m1, day=0, start=540, end=630, room=self.lec, locked=True)
        Meeting.objects.create(offering=self.m1, day=2, start=540, end=630, room=self.lec)
        Meeting.objects.create(offering=self.g1, day=1, start=1050, end=1230, room=self.lab)
        FacultyTermLoad.objects.create(faculty=self.a, term=self.term, teaching_load_hours=18, designation='Program Chair')
        self.next = Term.objects.create(school_year='2026-2027', semester='2nd')

    def test_nothing_changed_copies_everything_and_reports_nothing(self):
        from . import reuse
        self.assertTrue(reuse.needs_welcome(self.p, self.next))
        self.assertEqual(list(reuse.sources(self.p, self.next)), [self.term])
        report = reuse.reuse(self.p, self.term, self.next)
        self.assertEqual(report['issues'], [])
        self.assertEqual(report['copied']['sections'], 2)
        new_m1 = ClassOffering.objects.get(term=self.next, section__letter='A', course=self.math)
        new_m2 = ClassOffering.objects.get(term=self.next, section__letter='B', course=self.math)
        self.assertEqual(new_m2.combined_into, new_m1)
        self.assertEqual(new_m1.instructor, self.a)
        self.assertEqual(ClassOffering.objects.get(term=self.next, course=self.dsa, group=1).category, 'extra')
        self.assertEqual(sorted(Meeting.objects.filter(offering__term=self.next).values_list('day', 'start', 'room__code', 'locked')),
                         [(0, 540, 'EB 401', True), (1, 1050, 'EB 204', False), (2, 540, 'EB 401', False)])
        self.assertEqual(FacultyTermLoad.objects.get(faculty=self.a, term=self.next).teaching_load_hours, 18)
        self.assertFalse(reuse.needs_welcome(self.p, self.next))
        # the old term is untouched
        self.assertEqual(Meeting.objects.filter(offering__term=self.term).count(), 3)

    def test_changes_are_flagged_not_guessed(self):
        from . import reuse
        self.b.is_active = False
        self.b.save()
        self.lab.is_active = False
        self.lab.save()
        self.math.lec_hours = 4
        self.math.save()
        Course.objects.create(program=self.p, code='CpE 199', title='New Course', year_level=1, semester='2nd',
                              lec_units=2, lec_hours=2)
        report = reuse.reuse(self.p, self.term, self.next)
        kinds = sorted(i['kind'] for i in report['issues'])
        self.assertEqual(kinds, ['hours', 'instructor', 'new', 'room'])
        g1 = ClassOffering.objects.get(term=self.next, course=self.dsa, group=1)
        self.assertIsNone(g1.instructor)
        self.assertFalse(g1.meetings.exists())                      # closed room: slot left open
        m1 = ClassOffering.objects.get(term=self.next, section__letter='A', course=self.math)
        self.assertEqual(m1.lec_hours, 4)
        self.assertFalse(m1.meetings.exists())                      # hours changed: old slots not reused
        self.assertTrue(ClassOffering.objects.filter(term=self.next, course__code='CpE 199').exists())

    def test_welcome_popup_flow(self):
        self.client.force_login(self.chair)
        self.client.post('/switch/', {'term': self.next.pk})
        r = self.client.get('/dashboard/')
        self.assertContains(r, 'welcomeModal')
        self.assertContains(r, 'data-tour-auto="0"')
        sec_a = self.s1a.pk
        self.client.post('/term-setup/', {'action': 'reuse', 'source': self.term.pk, 'sections': [sec_a]})
        self.assertEqual(list(Section.objects.filter(term=self.next).values_list('letter', flat=True)), ['A'])
        r = self.client.get('/dashboard/')
        self.assertNotContains(r, 'welcomeModal')
        self.assertContains(r, 'Carried over from')
        self.client.post('/term-setup/', {'action': 'dismiss'})
        self.assertNotContains(self.client.get('/dashboard/'), 'Carried over from')

    def test_start_fresh_and_no_source(self):
        first = Term.objects.create(school_year='2026-2027', semester='1st')
        self.client.force_login(self.chair)
        self.client.post('/switch/', {'term': first.pk})
        r = self.client.get('/dashboard/')
        self.assertContains(r, 'no earlier')
        self.client.post('/term-setup/', {'action': 'fresh'})
        self.assertNotContains(self.client.get('/dashboard/'), 'welcomeModal')


class SuggestionTests(Base):
    """The Issues page proposes concrete, valid fixes."""

    def setUp(self):
        super().setUp()
        self.chair = User.objects.create_user('sugchair', password='x' * 10, role='chair', program=self.p, college=self.coe)
        self.client.force_login(self.chair)

    def test_conflict_gets_valid_moves_and_combine(self):
        from . import suggest
        a = self.offering(self.math, self.s1a, instructor=self.a)
        b = self.offering(self.math, self.s1b, instructor=self.a)
        Meeting.objects.create(offering=a, day=0, start=540, end=630, room=self.lec)
        mb = Meeting.objects.create(offering=b, day=0, start=540, end=630, room=self.lec)
        conflicts = services.term_conflicts(self.term, self.p)
        suggest.for_issues(self.p, self.term, conflicts, [], [])
        c = conflicts[0]
        self.assertEqual(c['combine']['parent'].course, self.math)
        self.assertTrue(c['suggestions'])
        for s in c['suggestions']:  # every suggestion passes the same check as a manual edit
            self.assertEqual(services.meeting_conflicts(c['move'].offering, s['day'], s['start'], s['end'], s['room'],
                                                        exclude_id=c['move'].pk), [])
        s = c['suggestions'][0]
        self.client.post('/schedule/save/', {'meeting_id': c['move'].pk, 'offering': c['move'].offering_id, 'day': s['day'],
                                             'start': s['start'], 'end': s['end'], 'room': s['room'].pk})
        self.assertEqual(services.term_conflicts(self.term, self.p), [])

    def test_unscheduled_and_unassigned_suggestions(self):
        o = self.offering(self.math, self.s1a, instructor=self.a, category='extra')
        lab = self.offering(self.dsa, self.s1a, group=1)
        r = self.client.get('/issues/')
        un = {x.pk: x for x in r.context['unscheduled']}
        self.assertTrue(un[o.pk].slot_suggestions)
        self.assertTrue(all(s['start'] >= timegrid.EVENING_START for s in un[o.pk].slot_suggestions))  # extra load: evening
        self.assertTrue(all(s['room'].is_lab for s in un[lab.pk].slot_suggestions))
        self.assertEqual(un[lab.pk].next_minutes, 180)
        ua = {x.pk: x for x in r.context['unassigned']}
        pick = ua[lab.pk].teacher_suggestions[0]['faculty']
        self.client.post(f'/classes/{lab.pk}/action/', {'action': 'assign', 'instructor': pick.pk})
        lab.refresh_from_db()
        self.assertEqual(lab.instructor, pick)


class CrossCollegeRequestTests(Base):
    """GE classes marked 'Instructor from: CAS' go to CAS chairs; the requesting chair only schedules them."""

    def setUp(self):
        super().setUp()
        self.math.service_college = self.cas
        self.math.save()
        self.bsmath = Program.objects.create(code='BSMATH', name='BS Mathematics', college=self.cas)
        self.bsbio = Program.objects.create(code='BSBIO', name='BS Biology', college=self.cas)
        self.prof = Faculty.objects.create(full_name='DR. ANA M. CRUZ', home_program=self.bsmath)
        self.busy_prof = Faculty.objects.create(full_name='MR. BEN T. REYES', home_program=self.bsmath)
        self.bio_prof = Faculty.objects.create(full_name='MS. CARLA P. DIAZ', home_program=self.bsbio)
        self.cpe_chair = User.objects.create_user('cpe', password='x' * 10, role='chair', program=self.p, college=self.coe)
        self.math_chair = User.objects.create_user('mth', password='x' * 10, role='chair', program=self.bsmath, college=self.cas)
        self.bio_chair = User.objects.create_user('bio', password='x' * 10, role='chair', program=self.bsbio, college=self.cas)
        self.ge = self.offering(self.math, self.s1a)
        self.meeting = Meeting.objects.create(offering=self.ge, day=0, start=540, end=630, room=self.lec)

    def test_requesting_chair_cannot_assign_and_sees_no_cas_faculty(self):
        self.assertEqual(self.ge.requested_college, self.cas)
        self.client.force_login(self.cpe_chair)
        r = self.client.get('/loading/')
        self.assertContains(r, 'Requested from CAS')
        self.assertNotContains(r, 'DR. ANA M. CRUZ')
        self.client.post(f'/classes/{self.ge.pk}/action/', {'action': 'assign', 'instructor': self.prof.pk})
        self.client.post(f'/classes/{self.ge.pk}/action/', {'action': 'assign', 'instructor': self.a.pk})
        self.ge.refresh_from_db()
        self.assertIsNone(self.ge.instructor)
        self.assertContains(self.client.get('/requests/'), 'No requests waiting')   # their inbox is COE's, not CAS's

    def test_cas_chair_accepts_with_own_free_faculty_and_meetings_lock(self):
        other = self.offering(self.dsa, self.s1b, instructor=self.busy_prof)
        Meeting.objects.create(offering=other, day=0, start=540, end=630, room=self.lab)
        self.client.force_login(self.math_chair)
        r = self.client.get('/requests/')
        self.assertContains(r, 'Math 112')
        self.assertNotContains(r, 'MS. CARLA P. DIAZ')       # another program's faculty is not offered
        self.client.post('/requests/', {'action': 'accept', 'offering': self.ge.pk, 'instructor': self.bio_prof.pk})
        self.client.post('/requests/', {'action': 'accept', 'offering': self.ge.pk, 'instructor': self.busy_prof.pk})
        self.ge.refresh_from_db()
        self.assertIsNone(self.ge.instructor)                  # other program's / busy teacher refused
        self.client.post('/requests/', {'action': 'accept', 'offering': self.ge.pk, 'instructor': self.prof.pk,
                                        'category': 'cto'})
        self.ge.refresh_from_db()
        self.meeting.refresh_from_db()
        self.assertEqual(self.ge.instructor, self.prof)
        self.assertEqual(self.ge.category, 'cto')
        self.assertTrue(self.meeting.locked)

        self.client.force_login(self.bio_chair)                # another CAS chair cannot release it
        self.client.post('/requests/', {'action': 'release', 'offering': self.ge.pk})
        self.ge.refresh_from_db()
        self.assertEqual(self.ge.instructor, self.prof)
        self.client.force_login(self.math_chair)
        self.client.post('/requests/', {'action': 'release', 'offering': self.ge.pk})
        self.ge.refresh_from_db()
        self.assertIsNone(self.ge.instructor)

    def test_coe_chair_cannot_accept_cas_requests(self):
        self.client.force_login(self.cpe_chair)
        self.client.post('/requests/', {'action': 'accept', 'offering': self.ge.pk, 'instructor': self.a.pk})
        self.ge.refresh_from_db()
        self.assertIsNone(self.ge.instructor)

    def test_curriculum_shows_instructor_column(self):
        self.offering(self.dsa, self.s1a, instructor=self.a)
        self.client.force_login(self.cpe_chair)
        r = self.client.get('/courses/')
        self.assertContains(r, 'Instructor')
        self.assertContains(r, 'ASGAR')
        self.assertContains(r, 'Instructor from CAS')


class AdminSettingsTests(Base):
    def setUp(self):
        super().setUp()
        self.admin = User.objects.create_user('root', password='x' * 10, role='admin')
        self.chair = User.objects.create_user('cpe', password='x' * 10, role='chair', program=self.p, college=self.coe)
        self.client.force_login(self.admin)

    def test_priority_rooms_are_set_in_program_settings(self):
        bsee = Program.objects.create(code='BSEE', name='BS Electrical Engineering', college=self.coe)
        self.lab.in_charge = bsee
        self.lab.save()
        r = self.client.post(f'/manage/programs/{self.p.pk}/', {
            'college': self.coe.pk, 'code': 'BSCPE', 'name': self.p.name, 'section_prefix': '',
            'priority_rooms': [self.lec.pk, self.lab.pk]})
        self.assertEqual(r.status_code, 302)
        self.assertEqual(set(Room.objects.filter(in_charge=self.p)), {self.lec, self.lab})
        self.client.post(f'/manage/programs/{self.p.pk}/', {
            'college': self.coe.pk, 'code': 'BSCPE', 'name': self.p.name, 'section_prefix': '',
            'priority_rooms': [self.lab.pk]})
        self.assertEqual(list(Room.objects.filter(in_charge=self.p)), [self.lab])
        self.assertIn('EB 204', self.client.get('/rooms/').content.decode())

    def test_admin_sets_chair_password(self):
        url = f'/manage/accounts/{self.chair.pk}/'
        self.client.post(url, {'action': 'password', 'password': 'short', 'password2': 'short'})
        self.client.post(url, {'action': 'password', 'password': 'newpass123', 'password2': 'different1'})
        self.chair.refresh_from_db()
        self.assertTrue(self.chair.check_password('x' * 10))
        self.client.post(url, {'action': 'password', 'password': 'newpass123', 'password2': 'newpass123'})
        self.chair.refresh_from_db()
        self.assertTrue(self.chair.check_password('newpass123'))

    def test_chair_cannot_set_passwords(self):
        self.client.force_login(self.chair)
        self.client.post(f'/manage/accounts/{self.admin.pk}/', {'action': 'password', 'password': 'hijack1234',
                                                                'password2': 'hijack1234'})
        self.admin.refresh_from_db()
        self.assertFalse(self.admin.check_password('hijack1234'))

    def test_loading_summary_is_alphabetical(self):
        Faculty.objects.create(full_name='DR. ZENAIDA A. ABAD', home_program=self.p)
        self.client.force_login(self.chair)
        html = self.client.get('/loading/').content.decode()
        panel = html[html.index('load-panel'):]
        self.assertLess(panel.index('ABAD'), panel.index('ASGAR'))
        self.assertLess(panel.index('ASGAR'), panel.index('BORJA'))


class SuggestScheduleTests(Base):
    def setUp(self):
        super().setUp()
        self.chair = User.objects.create_user('cpe', password='x' * 10, role='chair', program=self.p, college=self.coe)
        self.client.force_login(self.chair)
        self.o1 = self.offering(self.math, self.s1a, instructor=self.a)
        self.o2 = self.offering(self.math, self.s1b, instructor=self.a)

    def test_suggestion_changes_nothing_until_accepted(self):
        r = self.client.post('/schedule/suggest/', {'seconds': 5})
        self.assertRedirects(r, '/schedule/', fetch_redirect_response=False)
        self.assertEqual(Meeting.objects.count(), 0)
        page = self.client.get('/schedule/suggest/review/').content.decode()
        self.assertIn('Suggested schedule', page)
        self.assertIn('Math 112', page)
        self.assertIn('Classes with all their hours', page)
        # the class program grid shows the suggestion as faded blocks of the section on screen only
        board = self.client.get(f'/schedule/?view=section&id={self.s1a.pk}')
        self.assertContains(board, f'data-ghost="{self.o1.pk}"')
        self.assertNotContains(board, f'data-ghost="{self.o2.pk}"')
        self.assertContains(board, '2 classes would change')
        self.assertNotContains(board, 'CONFLICT')
        # accept only CPE1A (clicking its faded block); the CPE1B suggestion stays waiting
        r = self.client.post('/schedule/suggest/review/', {'action': 'apply', 'offering': [self.o1.pk],
                                                           'next': f'/schedule/?view=section&id={self.s1a.pk}'})
        self.assertRedirects(r, f'/schedule/?view=section&id={self.s1a.pk}', fetch_redirect_response=False)
        self.assertTrue(Meeting.objects.filter(offering=self.o1).exists())
        self.assertFalse(Meeting.objects.filter(offering=self.o2).exists())
        self.assertEqual(self.o1.scheduled_minutes(), self.o1.required_minutes)
        board = self.client.get(f'/schedule/?view=section&id={self.s1b.pk}')
        self.assertContains(board, f'data-ghost="{self.o2.pk}"')
        self.assertContains(board, '1 class would change')
        # accept the rest at once; the suggestion is then used up
        self.client.post('/schedule/suggest/review/', {'action': 'apply_all', 'next': 'https://evil.example/'})
        self.assertEqual(self.o2.scheduled_minutes(), self.o2.required_minutes)
        self.assertIsNone(self.client.session.get('schedule_proposal'))

    def test_discard_and_clash_since_suggestion_is_skipped(self):
        self.client.post('/schedule/suggest/', {'seconds': 5})
        data = self.client.session['schedule_proposal']
        p = next(x for x in data['placements'] if x['offering'] == self.o1.pk)
        # meanwhile another class takes the instructor's suggested slot
        other = self.offering(self.dsa, self.s1b, group=1, instructor=self.a)
        Meeting.objects.create(offering=other, day=p['day'], start=p['start'], end=p['end'], room=self.lab, locked=True)
        self.client.post('/schedule/suggest/review/', {'action': 'apply', 'offering': [self.o1.pk]})
        clash = Meeting.objects.filter(offering=self.o1, day=p['day'], start=p['start'])
        self.assertFalse(clash.exists())
        self.client.post('/schedule/suggest/', {'seconds': 5})
        self.client.post('/schedule/suggest/review/', {'action': 'discard'})
        self.assertIsNone(self.client.session.get('schedule_proposal'))

    def test_dean_cannot_suggest(self):
        dean = User.objects.create_user('dean', password='x' * 10, role='dean', college=self.coe)
        self.client.force_login(dean)
        self.client.post('/schedule/suggest/', {'seconds': 5})
        self.assertIsNone(self.client.session.get('schedule_proposal'))


class ExistingChairEditTests(AdminSettingsTests):
    def test_password_change_not_blocked_by_second_chair(self):
        # Two active chairs on one program (older data): editing either one must still save.
        other = User.objects.create_user('demo', password='x' * 10, role='chair', program=self.p, college=self.coe)
        r = self.client.post(f'/manage/accounts/{other.pk}/', {
            'role': 'chair', 'username': 'demo', 'full_name': 'Demo Chair', 'signatory_name': '',
            'program': self.p.pk, 'is_active': 'on', 'password': 'brandnew123'})
        self.assertEqual(r.status_code, 302)
        other.refresh_from_db()
        self.assertTrue(other.check_password('brandnew123'))
        self.assertNotContains(self.client.get(f'/manage/accounts/{other.pk}/'), '>New program<')
        # Moving a different chair onto an occupied program is still refused.
        bsee = Program.objects.create(code='BSEE', name='BS Electrical Engineering', college=self.coe)
        ee = User.objects.create_user('ee', password='x' * 10, role='chair', program=bsee, college=self.coe)
        r = self.client.post(f'/manage/accounts/{ee.pk}/', {
            'role': 'chair', 'username': 'ee', 'full_name': '', 'signatory_name': '',
            'program': self.p.pk, 'is_active': 'on', 'password': ''})
        self.assertContains(r, 'already has a chair')


class PerClassRequestTests(CrossCollegeRequestTests):
    """A chair with no teacher for one class asks another college from Faculty Loading (subject not marked)."""

    def setUp(self):
        super().setUp()
        self.nstp = Course.objects.create(program=self.p, code='NSTP 2', title='NSTP', year_level=1, semester='2nd',
                                          lec_units=3, lec_hours=3)
        self.cls = self.offering(self.nstp, self.s1a, instructor=self.a)

    def test_request_accept_and_cancel(self):
        self.client.force_login(self.cpe_chair)
        self.assertContains(self.client.get('/loading/'), 'Request from CAS')
        self.client.post(f'/classes/{self.cls.pk}/action/', {'action': 'request', 'college': self.cas.pk})
        self.cls.refresh_from_db()
        self.assertEqual(self.cls.requested_college, self.cas)
        self.assertIsNone(self.cls.instructor)              # own teacher cleared; CAS will assign
        # can't request from own college
        self.client.post(f'/classes/{self.cls.pk}/action/', {'action': 'request', 'college': self.coe.pk})
        self.cls.refresh_from_db()
        self.assertEqual(self.cls.request_college, self.cas)
        # CAS chair sees and accepts it
        self.client.force_login(self.math_chair)
        self.assertContains(self.client.get('/requests/'), 'NSTP 2')
        self.client.post('/requests/', {'offering': self.cls.pk, 'action': 'accept', 'instructor': self.prof.pk,
                                        'category': 'regular'})
        self.cls.refresh_from_db()
        self.assertEqual(self.cls.instructor, self.prof)
        # requester cannot cancel once accepted
        self.client.force_login(self.cpe_chair)
        self.client.post(f'/classes/{self.cls.pk}/action/', {'action': 'unrequest'})
        self.cls.refresh_from_db()
        self.assertEqual(self.cls.request_college, self.cas)
        # after CAS releases, the requester can cancel and assign their own teacher again
        self.client.force_login(self.math_chair)
        self.client.post('/requests/', {'offering': self.cls.pk, 'action': 'release'})
        self.client.force_login(self.cpe_chair)
        self.client.post(f'/classes/{self.cls.pk}/action/', {'action': 'unrequest'})
        self.cls.refresh_from_db()
        self.assertIsNone(self.cls.requested_college)
        self.assertNotIn(self.cls, list(services.incoming_requests(self.cas, self.term)))

    def test_subject_marked_request_cannot_be_cancelled_per_class(self):
        self.client.force_login(self.cpe_chair)
        self.client.post(f'/classes/{self.ge.pk}/action/', {'action': 'unrequest'})
        self.ge.refresh_from_db()
        self.assertEqual(self.ge.requested_college, self.cas)


    def test_request_from_the_instructor_dropdown(self):
        self.client.force_login(self.cpe_chair)
        self.client.post('/loading/', {f'instructor_{self.cls.pk}': f'req:{self.cas.pk}',
                                       f'category_{self.cls.pk}': 'regular'})
        self.cls.refresh_from_db()
        self.assertEqual((self.cls.request_college, self.cls.instructor), (self.cas, None))
        self.assertIn(self.cls, list(services.incoming_requests(self.cas, self.term)))
        page = self.client.get('/loading/').content.decode()
        self.assertIn(f'value="req:{self.cas.pk}" selected', page)       # still changeable while waiting
        self.assertNotIn('DR. ANA M. CRUZ', page)                       # CAS faculty never listed
        # own college can't be "requested"; picking an own teacher cancels the request
        self.client.post('/loading/', {f'instructor_{self.cls.pk}': f'req:{self.coe.pk}', f'category_{self.cls.pk}': 'regular'})
        self.cls.refresh_from_db()
        self.assertEqual(self.cls.request_college, self.cas)
        self.client.post('/loading/', {f'instructor_{self.cls.pk}': str(self.a.pk), f'category_{self.cls.pk}': 'regular'})
        self.cls.refresh_from_db()
        self.assertEqual((self.cls.request_college, self.cls.instructor), (None, self.a))


class CurriculumTransitionTests(Base):
    """2026 curriculum starts with the A.Y. 2026-2027 freshmen; older batches keep the 2022 one."""

    def setUp(self):
        super().setUp()
        from academics.models import curriculum_year
        self.cy = curriculum_year
        for y in (1, 2, 3, 4):
            Course.objects.create(program=self.p, code=f'OLD {y}', title='Old', year_level=y, semester='1st',
                                  lec_units=3, lec_hours=3, curriculum='2022 Curricula', effective_year=2022)
            Course.objects.create(program=self.p, code=f'NEW {y}', title='New', year_level=y, semester='1st',
                                  lec_units=3, lec_hours=3, curriculum='2025 Curricula', effective_year=2026)

    def test_year_by_year_rollout(self):
        expected = {
            '2025-2026': [2022, 2022, 2022, 2022],
            '2026-2027': [2026, 2022, 2022, 2022],
            '2027-2028': [2026, 2026, 2022, 2022],
            '2028-2029': [2026, 2026, 2026, 2022],
            '2029-2030': [2026, 2026, 2026, 2026],
        }
        for sy, years in expected.items():
            self.assertEqual([self.cy(self.p, y, sy) for y in (1, 2, 3, 4)], years, sy)

    def test_new_sections_get_their_batch_curriculum(self):
        term = Term.objects.create(school_year='2027-2028', semester='1st')
        codes = {}
        for y in (1, 2, 3, 4):
            s = Section.objects.create(program=self.p, term=term, year_level=y, letter='A')
            services.generate_offerings(s)
            codes[y] = sorted(s.offerings.values_list('course__code', flat=True))
        self.assertEqual(codes, {1: ['NEW 1'], 2: ['NEW 2'], 3: ['OLD 3'], 4: ['OLD 4']})

    def test_undated_courses_apply_to_every_batch(self):
        self.assertEqual(self.cy(Program.objects.create(code='BSX', name='X', college=self.coe), 1, '2026-2027'), None)
        Course.objects.create(program=self.p, code='NSTP X', title='Any', year_level=1, semester='1st',
                              lec_units=3, lec_hours=3)
        term = Term.objects.create(school_year='2026-2027', semester='1st')
        s = Section.objects.create(program=self.p, term=term, year_level=1, letter='A')
        services.generate_offerings(s)
        self.assertEqual(sorted(s.offerings.values_list('course__code', flat=True)), ['NEW 1', 'NSTP X'])


class TermCreateTests(Base):
    def test_admin_and_chair_can_add_terms_in_any_common_format(self):
        admin = User.objects.create_user('adm', password='x', role=User.Role.ADMIN)
        self.client.force_login(admin)
        self.assertContains(self.client.get('/', follow=True), '+ Term')
        self.client.post('/terms/new/', {'school_year': '2026 - 27', 'semester': '1st'})
        self.assertTrue(Term.objects.filter(school_year='2026-2027', semester='1st').exists())
        r = self.client.post('/terms/new/', {'school_year': '2026-2027', 'semester': '1st'}, follow=True)
        self.assertContains(r, 'already exists')
        self.assertEqual(Term.objects.filter(school_year='2026-2027', semester='1st').count(), 1)
        r = self.client.post('/terms/new/', {'school_year': '2026-2028', 'semester': '1st'}, follow=True)
        self.assertContains(r, 'runs one year')


class LoadCurriculumCommandTests(Base):
    def test_official_curricula_replace_typed_in_courses(self):
        from django.core.management import call_command
        Course.objects.create(program=self.p, code='GE Uself', title='typed in', year_level=1, semester='2nd',
                              lec_units=3, lec_hours=3)
        Program.objects.create(code='BAET', name='old name', college=self.coe)
        call_command('load_curriculum', 'BSCPE', '--sections', '2026-2027:1st', stdout=io.StringIO())
        # typed-in course matched to the official old one (case/space-insensitive), GE taught by CAS
        ge = Course.objects.get(program=self.p, code='GE USelf')
        self.assertEqual((ge.effective_year, ge.title, ge.service_college), (2022, 'Understanding the Self', self.cas))
        # engineering-specific science/math (e.g. Chemistry for Engineers) stays with the program
        self.assertIsNone(Course.objects.get(program=self.p, code='CHEM 3').service_college)
        self.assertFalse(Course.objects.filter(program=self.p, code='CpE 263', effective_year=None).exists())
        self.assertTrue(Program.objects.filter(code='BET-MET-AT').exists())
        term = Term.objects.get(school_year='2026-2027', semester='1st')
        y1 = Section.objects.get(program=self.p, term=term, year_level=1)
        y2 = Section.objects.get(program=self.p, term=term, year_level=2)
        self.assertIn('CpE 101', y1.offerings.values_list('course__code', flat=True))
        self.assertIn('CpE 164', y2.offerings.values_list('course__code', flat=True))


class FacultyGroupTests(Base):
    def test_ge_groups_are_left_out_of_program_lists(self):
        ge = Program.objects.create(code='GE-MATH', name='GE Faculty - Mathematics', college=self.cas,
                                    is_faculty_group=True)
        bsmath = Program.objects.create(code='BSMATH', name='BS Mathematics', college=self.cas)
        admin = User.objects.create_user('adm', password='x', role='admin')
        dean = User.objects.create_user('casdean', password='x', role='dean', college=self.cas)
        coordinator = User.objects.create_user('gecoord', password='x', role='chair', program=ge, college=self.cas)
        self.assertNotIn(ge, services.viewable_programs(admin))
        self.assertEqual(list(services.viewable_programs(dean)), [bsmath])
        self.assertEqual(list(services.viewable_programs(coordinator)), [ge])  # the coordinator still has theirs
        cas = next(x for x in services.college_overview(self.term) if x['college'] == self.cas)
        self.assertEqual(cas['n_programs'], 1)
        self.client.force_login(admin)
        page = self.client.get('/manage/').content.decode()
        self.assertIn('Faculty groups (not degree programs)', page)

    def test_new_programs_new_colleges_and_mixed_case_codes(self):
        from django.core.management import call_command
        Program.objects.create(code='BHUMS', name='old', college=self.cas)
        call_command('load_curriculum', 'bhumserv', 'mie-ft', '--sections', '2026-2027:1st', stdout=io.StringIO())
        hums = Program.objects.get(code='BHumServ')  # renamed, keeps the same record
        self.assertEqual(hums.courses.count(), 49)
        mie = Program.objects.get(code='MIE-FT')
        self.assertEqual(mie.college.code, 'GS')
        term = Term.objects.get(school_year='2026-2027', semester='1st')
        # new-only programs: only the batches that entered since the curriculum started
        self.assertEqual(sorted(Section.objects.filter(program=hums, term=term).values_list('year_level', flat=True)), [1])
        self.assertEqual(sorted(Section.objects.filter(program=mie, term=term).values_list('year_level', flat=True)), [1, 2])
