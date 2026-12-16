"""Load the official curricula from academics/curricula.py (transcribed from the CHED-noted prospectuses).

For each program:
  * the new curriculum (2025 Curricula, first used by the A.Y. 2026-2027 freshmen) is added or updated;
  * the old curriculum (2022 Curricula) replaces whatever courses were typed in before. Existing courses with
    the same code are updated in place (so their classes keep working); courses that are not in the official
    prospectus are deleted when no class uses them, otherwise they are kept and listed;
  * general-education subjects (GE, MATH, PHYS, CHEM) are set to "Instructor from: CAS".

Old BET-family programs (BAET, BEET, BEXET, BMET) are renamed to their new codes first, so they keep their
faculty, chair and older batches.

  python manage.py load_curriculum                 # every program in curricula.py
  python manage.py load_curriculum BSCPE BSCE      # only these
  python manage.py load_curriculum --sections 2026-2027:1st
      also gives every year level a section A in that term (if it has none) and refreshes the classes of the
      term's sections from the curriculum each batch follows (classes that have a schedule are never removed)
"""
import re
from decimal import Decimal

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.db.models import Q

from academics import curricula
from academics.models import College, Course, Program, Section, Term, curriculum_courses

# Only general-education subjects go to CAS; MATH/PHYS/CHEM here are engineering-specific ("for Engineers").
GE_CODE = re.compile(r'^\s*GE(?!OL)', re.I)


def _key(code):
    return re.sub(r'[^a-z0-9]', '', code.lower())


class Command(BaseCommand):
    help = __doc__

    def add_arguments(self, parser):
        parser.add_argument('programs', nargs='*', help='Program codes (default: all in curricula.py)')
        parser.add_argument('--sections', metavar='SCHOOLYEAR:SEM',
                            help='e.g. 2026-2027:1st — add missing sections and refresh their classes')
        parser.add_argument('--dry-run', action='store_true')

    @transaction.atomic
    def handle(self, programs, sections, dry_run, **kw):
        self.rename_programs()
        self.cas = College.objects.filter(code='CAS').first()
        known = {c.upper(): c for c in curricula.CURRICULA}  # codes may be mixed case, e.g. BHumServ
        for c in programs:
            if c.upper() not in known:
                raise CommandError(f'{c} is not in academics/curricula.py')
        codes = [known[c.upper()] for c in programs] or list(curricula.CURRICULA)
        term = self.term(sections) if sections else None
        for code in codes:
            program = Program.objects.filter(code__iexact=code).first()
            if not program:
                self.stdout.write(self.style.WARNING(f'{code}: program not found, skipped'))
                continue
            self.load(program, curricula.CURRICULA[code], curricula.OLD.get(code))
            if term:
                self.refresh_sections(program, term, curricula.CURRICULA[code])
        if dry_run:
            transaction.set_rollback(True)
            self.stdout.write('Dry run: nothing saved.')

    # ------------------------------------------------------------------ programs
    def rename_programs(self):
        for code, name in curricula.NEW_COLLEGES.items():
            if not College.objects.filter(code__iexact=code).exists():
                College.objects.create(code=code, name=name)
                self.stdout.write(f'Added college {code}')
        coe = College.objects.filter(code='COE').first()
        for old, (new, name) in curricula.RENAMED.items():
            p = Program.objects.filter(code__iexact=old).first()
            if p and not Program.objects.filter(code__iexact=new).exists():
                p.code, p.name, p.section_prefix = new, name, curricula.PREFIX.get(new, p.section_prefix)
                p.save()
                self.stdout.write(f'Renamed {old} -> {new}')
        for new, (name, college) in curricula.NEW_PROGRAMS.items():
            c = College.objects.filter(code=college).first() or coe
            if c and not Program.objects.filter(code__iexact=new).exists():
                Program.objects.create(code=new, name=name, college=c, section_prefix=curricula.PREFIX.get(new, ''))
                self.stdout.write(f'Added program {new}')
        # Fresh installation: create any other curriculum program (and its college) from the catalog.
        from academics import catalog
        listed = {p[1].upper(): p for p in catalog.PROGRAMS}
        for code in curricula.CURRICULA:
            entry = listed.get(code.upper())
            if not entry or Program.objects.filter(code__iexact=code).exists():
                continue
            ccode, _, name, prefix, _ = entry
            college = College.objects.filter(code__iexact=ccode).first()
            if college is None:
                college = College.objects.create(code=ccode, name=catalog.COLLEGES.get(ccode, ccode))
                self.stdout.write(f'Added college {ccode}')
            Program.objects.create(code=code, name=name, college=college,
                                   section_prefix=curricula.PREFIX.get(code, prefix))
            self.stdout.write(f'Added program {code}')

    def term(self, spec):
        try:
            sy, sem = spec.split(':')
        except ValueError:
            raise CommandError('--sections needs SCHOOLYEAR:SEM, e.g. 2026-2027:1st')
        term, _ = Term.objects.get_or_create(school_year=sy, semester=sem)
        return term

    # ------------------------------------------------------------------ courses
    def values(self, program, year, sem, row, eff, label, order=0):
        code, title, lec, lab, *opts = row
        lec, lab = Decimal(str(lec)), Decimal(str(lab))
        svc = self.cas if (self.cas and GE_CODE.match(code) and program.college_id != self.cas.pk) else None
        return dict(code=code, title=title, year_level=year, semester=sem, sort_order=order,
                    curriculum=label, effective_year=eff,
                    lec_units=lec, lab_units=lab, lec_hours=lec, lab_hours=lab * 3,
                    needs_room='noroom' not in opts, service_college=svc)

    def upsert(self, program, existing, values):
        """existing: {normalised code: Course} for this curriculum, consumed as courses are matched."""
        c = existing.pop(_key(values['code']), None)
        if c is None:
            Course.objects.create(program=program, **values)
            return 'new'
        for k, v in values.items():
            setattr(c, k, v)
        c.save()
        return 'updated'

    def load(self, program, new, old):
        out = []
        self.leftover = []
        # old curriculum: replaces the courses typed in before (undated, or already tagged old)
        if not new['old']:  # a new program: no older curriculum
            old = None
            old_label = old_year = None
            before = program.courses.none()
        else:
            old_label, old_year = new['old']
            before = program.courses.filter(Q(effective_year=None) | Q(effective_year=old_year))
        if old:
            existing = {}
            for c in before:
                existing.setdefault(_key(c.code), c)
            counts = {'new': 0, 'updated': 0}
            for (year, sem), rows in old.items():
                for i, row in enumerate(rows, 1):
                    counts[self.upsert(program, existing,
                                       self.values(program, year, sem, row, old_year, old_label, i))] += 1
            kept = []
            self.leftover = [c.pk for c in existing.values()]
            for c in existing.values():
                if c.offerings.exists():
                    c.curriculum, c.effective_year = old_label, old_year
                    c.save(update_fields=['curriculum', 'effective_year'])
                    kept.append(c.code)
                else:
                    c.delete()
            out.append(f'{old_label}: {counts["new"]} new, {counts["updated"]} updated'
                       + (f'; kept (has classes, not in prospectus): {", ".join(kept)}' if kept else ''))
        elif old_label:
            n = before.update(curriculum=old_label, effective_year=old_year)
            out.append(f'{n} existing courses tagged {old_label}')
        # new curriculum
        existing = {_key(c.code): c for c in program.courses.filter(effective_year=new['effective_year'])}
        counts = {'new': 0, 'updated': 0}
        for (year, sem), rows in new['courses'].items():
            for i, row in enumerate(rows, 1):
                counts[self.upsert(program, existing,
                                   self.values(program, year, sem, row, new['effective_year'], new['label'], i))] += 1
        gone = [c.code for c in existing.values() if not c.offerings.exists()]
        program.courses.filter(pk__in=[c.pk for c in existing.values() if c.code in gone]).delete()
        out.append(f'{new["label"]}: {counts["new"]} new, {counts["updated"]} updated'
                   + (f', removed {", ".join(gone)}' if gone else ''))
        self.stdout.write(f'{program.code}: ' + '; '.join(out))

    # ------------------------------------------------------------------ sections
    def refresh_sections(self, program, term, cur=None):
        from scheduling import services
        top = max(program.courses.values_list('year_level', flat=True), default=4)
        if cur and not cur['old']:
            # a new program only has the batches that entered since it opened
            top = min(top, max(0, int(term.school_year[:4]) - cur['effective_year'] + 1))
        added = []
        for year in range(1, top + 1):
            if not Section.objects.filter(program=program, term=term, year_level=year).exists():
                added.append(Section.objects.create(program=program, term=term, year_level=year, letter='A').code)
        removed = made = 0
        for s in Section.objects.filter(program=program, term=term):
            wanted = set(curriculum_courses(program, s.year_level, term.semester, term.school_year)
                         .values_list('pk', flat=True))
            for o in s.offerings.exclude(course_id__in=wanted):
                if not o.meetings.exists() and not o.combined.exists():
                    o.delete()
                    removed += 1
            made += services.generate_offerings(s)
        # courses that are not in the prospectus and whose last classes were just removed
        gone = Course.objects.filter(pk__in=getattr(self, 'leftover', []), offerings=None)
        gone_codes = list(gone.values_list('code', flat=True))
        gone.delete()
        self.leftover = []
        if gone_codes:
            self.stdout.write(f'   removed old typed-in courses: {", ".join(gone_codes)}')
        self.stdout.write(f'   {term.short_label}: sections added {", ".join(added) or "none"}; '
                          f'{made} classes added, {removed} wrong-curriculum classes removed')
