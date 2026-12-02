"""Copy users, college, program, courses and saved faculty loads from the old system's database."""
import json
import sqlite3
from decimal import Decimal
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from accounts.models import User
from academics.models import College, Course, Faculty, Program, Section, Term
from scheduling.models import ClassOffering

COLLEGES = [
    ('COE', 'College of Engineering'),
    ('CCIS', 'College of Computing and Information Sciences'),
    ('CTE', 'College of Teacher Education'),
    ('CBT', 'College of Business and Technology'),
    ('CAS', 'College of Arts and Sciences'),
]


def ensure_colleges():
    for code, name in COLLEGES:
        College.objects.get_or_create(code=code, defaults={'name': name})


class Command(BaseCommand):
    help = 'Import data from the previous system (db_legacy.sqlite3).'

    def add_arguments(self, parser):
        parser.add_argument('--db', default=str(Path(settings.BASE_DIR) / 'db_legacy.sqlite3'))

    @transaction.atomic
    def handle(self, *args, **opts):
        path = Path(opts['db'])
        if not path.exists():
            raise CommandError(f'{path} not found')
        con = sqlite3.connect(path)
        con.row_factory = sqlite3.Row
        ensure_colleges()

        colleges = {}
        for d in con.execute('select * from dashboard_department'):
            code = (d['code'] or d['name'][:10]).upper()
            colleges[d['name']] = College.objects.update_or_create(code=code, defaults={'name': d['name']})[0]

        programs = {}
        for p in con.execute('select * from dashboard_program'):
            college = colleges.get(p['department']) or College.objects.get(code=(p['department_code'] or 'COE'))
            programs[p['id']] = Program.objects.update_or_create(
                code=p['code'].upper(), defaults={'name': p['name'], 'college': college})[0]

        faculty_by_user = {}
        for u in con.execute('select * from accounts_customuser'):
            program = None
            college = colleges.get(u['department'])
            if u['is_teacher']:
                prog = next(iter(programs.values()), None)
                f, _ = Faculty.objects.get_or_create(full_name=(u['full_name'] or u['username']).upper(),
                                                     defaults={'home_program': prog})
                faculty_by_user[u['id']] = f
                continue
            role = User.Role.ADMIN if u['is_superuser'] else (
                User.Role.DEAN if u['admin_subrole'] == 'dean' else User.Role.CHAIR)
            if role == User.Role.CHAIR:
                program = next(iter(programs.values()), None)
            user, created = User.objects.get_or_create(username=u['username'], defaults={'email': u['email']})
            user.password = u['password']
            user.email = u['email']
            user.full_name = u['full_name'] or ''
            user.role = role
            user.college = college or (program.college if program else None)
            user.program = program
            user.is_superuser = bool(u['is_superuser'])
            user.is_staff = bool(u['is_superuser'] or u['is_staff'])
            user.is_active = bool(u['is_active'])
            user.save()
            self.stdout.write(f'  user {user.username} -> {user.get_role_display()}')

        courses = {}
        for c in con.execute('select * from dashboard_course where section = "" or section is null'):
            program = programs.get(c['program_id'])
            if not program:
                continue
            lec = Decimal(str(c['lecture'] or 0))
            lab = Decimal(str(c['laboratory'] or 0))
            obj, _ = Course.objects.get_or_create(
                program=program, curriculum='Legacy', code=c['code'],
                defaults=dict(title=c['name'], year_level=c['year_level'], semester=c['semester'],
                              lec_units=lec, lab_units=lab / 3 if lab else 0, lec_hours=lec, lab_hours=lab))
            courses[c['id']] = obj

        for st in con.execute('select * from dashboard_facultyloadstate where deleted_at is null'):
            program = programs.get(st['program_id'])
            faculty = faculty_by_user.get(st['faculty_id'])
            if not (program and faculty and st['school_year']):
                continue
            term, _ = Term.objects.get_or_create(school_year=st['school_year'], semester=st['semester'] or '1st')
            for a in json.loads(st['assignments_json'] or '[]'):
                course = Course.objects.filter(program=program, code=a['code']).first()
                if not course:
                    continue
                section, _ = Section.objects.get_or_create(program=program, term=term, year_level=a['year_level'],
                                                           letter=(a.get('section') or 'A').upper())
                ClassOffering.objects.update_or_create(
                    section=section, course=course, group=0,
                    defaults=dict(term=term, instructor=faculty, lec_units=course.lec_units, lab_units=course.lab_units,
                                  lec_hours=course.lec_hours, lab_hours=course.lab_hours))
            self.stdout.write(f'  faculty load {faculty} {term}')
        self.stdout.write(self.style.SUCCESS('Legacy import complete.'))
