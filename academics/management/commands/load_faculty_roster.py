"""Load the faculty lists in academics/rosters.py.

    python manage.py load_faculty_roster --dry-run          # show what would change
    python manage.py load_faculty_roster                    # apply
    python manage.py load_faculty_roster --college CTE      # one college only

Never deletes anyone. A person already in the system (same surname, same college, first name agreeing when
both are known) is updated: full name, home program, rank and employment type. Everyone else is added.
People whose surname also appears in another college are only reported, never merged across colleges.
"""
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from academics import catalog
from academics.models import College, Faculty, Program
from academics.rosters import EXTRA_PROGRAMS, GL, ROSTER

TITLES = {'ENGR', 'DR', 'MR', 'MS', 'MRS', 'PROF', 'ARCH', 'ATTY', 'MA'}
SUFFIXES = {'JR', 'SR', 'II', 'III', 'IV'}
PARTICLES = {'DE', 'DEL', 'DELA', 'DELOS', 'LA', 'LOS', 'SAN', 'STA', 'STO', 'VAN', 'VON', 'DI', 'DA'}


def name_parts(full_name):
    """'ENGR. YANMAR D. DEL ROSARIO, MS' -> ('YANMAR', 'DEL ROSARIO'); 'ENGR.SINUGBUHAN' -> ('', 'SINUGBUHAN')."""
    head = full_name.split(',')[0].replace('.', '. ').upper()
    words = [w.strip('.') for w in head.split() if w.strip('.')]
    while words and words[0] in TITLES and len(words) > 1:
        words = words[1:]
    while words and words[-1] in SUFFIXES and len(words) > 1:
        words = words[:-1]
    if not words:
        return '', ''
    i = len(words) - 1
    while i > 1 and words[i - 1] in PARTICLES:
        i -= 1
    surname = ' '.join(words[i:])
    first = words[0] if i > 0 else ''
    return first, surname


class Command(BaseCommand):
    help = 'Add or update faculty from academics/rosters.py (organizational charts).'

    def add_arguments(self, parser):
        parser.add_argument('--dry-run', action='store_true', help='Show what would change, then undo it.')
        parser.add_argument('--college', help='Only this college code (e.g. COE).')

    def handle(self, *args, dry_run=False, college=None, **opts):
        wanted = {college.upper()} if college else set(ROSTER)
        unknown = wanted - set(ROSTER)
        if unknown:
            raise CommandError(f'No roster for: {", ".join(sorted(unknown))}')
        log, notes = [], []
        added = updated = 0
        with transaction.atomic():
            for ccode in sorted(wanted):
                coll = College.objects.filter(code=ccode).first()
                if not coll:
                    raise CommandError(f'College {ccode} does not exist.')
                existing = list(Faculty.objects.filter(home_program__college=coll).select_related('home_program'))
                elsewhere = list(Faculty.objects.exclude(home_program__college=coll).select_related('home_program__college'))
                claimed = set()
                for pcode, people in ROSTER[ccode].items():
                    program = self.program(coll, pcode, log)
                    for row in people:
                        name, rank = row[0], row[1]
                        employment = 'lecturer' if GL in row[2:] else 'regular'
                        first, surname = name_parts(name)
                        matches = [f for f in existing if f.pk not in claimed and self.same(f, first, surname)]
                        if len(matches) > 1:
                            notes.append(f'? {name}: several existing matches ({", ".join(m.full_name for m in matches)}); added nothing, fix by hand')
                            continue
                        if matches:
                            f = matches[0]
                            claimed.add(f.pk)
                            changes = []
                            for field, value in (('full_name', name), ('home_program', program),
                                                 ('academic_rank', rank or f.academic_rank),
                                                 ('employment_type', employment), ('is_active', True)):
                                if getattr(f, field) != value:
                                    old = getattr(f, field)
                                    setattr(f, field, value)
                                    changes.append(f'{field.replace("_", " ")}: {old} -> {value}')
                            if changes:
                                f.save()
                                updated += 1
                                log.append(f'~ {f.full_name} [{pcode}]: ' + '; '.join(changes))
                        else:
                            f = Faculty.objects.create(full_name=name, home_program=program, academic_rank=rank,
                                                       employment_type=employment)
                            claimed.add(f.pk)
                            added += 1
                            log.append(f'+ {name} [{pcode}]' + (f' - {rank}' if rank else ''))
                        for o in elsewhere:
                            if self.same(o, first, surname):
                                notes.append(f'? {name} ({ccode}) may be the same person as "{o.full_name}" '
                                             f'in {o.home_program.code} ({o.home_program.college.code}); left as is')
            for line in log or ['Nothing to change; already up to date.']:
                self.stdout.write(line)
            for line in notes:
                self.stdout.write(self.style.WARNING(line))
            if dry_run:
                transaction.set_rollback(True)
                self.stdout.write(self.style.WARNING(f'Dry run: nothing saved ({added} to add, {updated} to update).'))
            else:
                self.stdout.write(self.style.SUCCESS(f'Done: {added} added, {updated} updated.'))

    @staticmethod
    def same(f, first, surname):
        f_first, f_surname = name_parts(f.full_name)
        if f_surname != surname:
            return False
        return not (first and f_first) or first == f_first

    def program(self, coll, code, log):
        p = Program.objects.filter(code__iexact=code).first()
        if p:
            if p.college_id != coll.pk:
                raise CommandError(f'Program {code} exists under {p.college.code}, but the roster puts it under {coll.code}.')
            return p
        if code in EXTRA_PROGRAMS:
            _, name, prefix = EXTRA_PROGRAMS[code]
        else:
            entry = catalog.find(code)
            if not entry:
                raise CommandError(f'Program {code} is not in the catalog or EXTRA_PROGRAMS.')
            name, prefix = entry['name'], entry['prefix']
        p = Program.objects.create(college=coll, code=code, name=name, section_prefix=prefix,
                                   is_faculty_group=code.upper().startswith('GE-'))
        log.append(f'+ program {code} ({name}) under {coll.code}')
        return p
