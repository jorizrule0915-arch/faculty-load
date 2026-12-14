"""Carry a program's whole setup over from the same semester of an earlier school year.

Sections, faculty loading (instructor + category), teaching loads, unavailable times, combined classes and the
timetable with rooms are copied as they were. Anything that no longer fits is NOT guessed at: it is left open and
listed in the report so the chair fixes only what actually changed.
"""
from decimal import Decimal

from django.db import transaction

from academics.models import Faculty, Section, Term

from . import services, timegrid
from .models import ClassOffering, FacultyBlock, FacultyTermLoad, Meeting, ProgramSchedule


def sources(program, term):
    """Earlier terms of the same semester in which this program has sections, newest first."""
    return (Term.objects.filter(semester=term.semester, school_year__lt=term.school_year, sections__program=program)
            .distinct().order_by('-school_year'))


def summary(program, term):
    offerings = ClassOffering.objects.filter(term=term, section__program=program)
    return {
        'term': term,
        'sections': list(Section.objects.filter(program=program, term=term).select_related('program')),
        'classes': offerings.count(),
        'meetings': Meeting.objects.filter(offering__in=offerings).count(),
        'instructors': offerings.exclude(instructor=None).values('instructor').distinct().count(),
    }


def needs_welcome(program, term):
    """True when the chair should be greeted for this term: nothing set up yet and no answer given."""
    sched = ProgramSchedule.objects.filter(program=program, term=term).first()
    if sched and sched.setup_choice:
        return False
    return not Section.objects.filter(program=program, term=term).exists()


def _expected_hours(course, group):
    """Contact hours a class of `course` should have now, for whole-section (0) or lab-group (1+) classes."""
    split = course.lab_groups > 1 and course.lab_hours
    if split and group == 0:
        return course.lec_units, Decimal(0), course.lec_hours, Decimal(0)
    if split:
        return Decimal(0), course.lab_units, Decimal(0), course.lab_hours
    return course.lec_units, course.lab_units, course.lec_hours, course.lab_hours


@transaction.atomic
def reuse(program, source, target, section_ids=None):
    """Copy `program`'s setup from `source` term into `target` term. Returns a JSON-safe report."""
    issues = []

    def flag(kind, text, link=''):
        issues.append({'kind': kind, 'text': text, 'link': link})

    src_sections = Section.objects.filter(program=program, term=source).select_related('adviser', 'program')
    if section_ids is not None:
        src_sections = src_sections.filter(pk__in=section_ids)

    section_map, offering_map = {}, {}
    copied = {'sections': 0, 'classes': 0, 'meetings': 0, 'loads': 0, 'blocks': 0}

    # 1. sections
    for s in src_sections:
        adviser = s.adviser if s.adviser and s.adviser.is_active else None
        new, created = Section.objects.get_or_create(
            program=program, term=target, year_level=s.year_level, letter=s.letter,
            defaults={'adviser': adviser, 'size': s.size})
        section_map[s.pk] = new
        copied['sections'] += created

    # 2. classes (faculty loading), parents before combined children
    src_offerings = list(ClassOffering.objects.filter(term=source, section__in=section_map.keys())
                         .select_related('course', 'instructor', 'section__program', 'combined_into')
                         .order_by('combined_into_id', 'pk'))
    src_offerings.sort(key=lambda o: o.combined_into_id is not None)
    hours_changed, hours_notes = set(), {}
    for o in src_offerings:
        course, section = o.course, section_map[o.section_id]
        label = f'{course.code} {section.code}{o.group or ""}'
        if (course.year_level != section.year_level or course.semester != target.semester
                or not _in_batch_curriculum(course, section, target)):
            flag('curriculum', f'{course.code} is no longer a Year {section.year_level} {target.get_semester_display()} '
                               f'course, so it was not carried over for {section.code}.', 'course_list')
            continue
        instructor = o.instructor
        if instructor and not instructor.is_active:
            flag('instructor', f'{instructor.full_name} is no longer active. {label} needs an instructor.', 'issues')
            instructor = None
        lec_u, lab_u, lec_h, lab_h = _expected_hours(course, o.group)
        if (lec_h, lab_h) != (o.lec_hours, o.lab_hours):
            hours_changed.add(o.pk)
            note = hours_notes.setdefault(course.code, {'old': o.lec_hours + o.lab_hours, 'new': lec_h + lab_h, 'who': []})
            note['who'].append(f'{section.code}{o.group or ""}')
        new, created = ClassOffering.objects.get_or_create(
            section=section, course=course, group=o.group,
            defaults=dict(term=target, instructor=instructor, category=o.category, preferred_room=o.preferred_room,
                          lec_units=lec_u, lab_units=lab_u, lec_hours=lec_h, lab_hours=lab_h))
        offering_map[o.pk] = new
        copied['classes'] += created
        if o.combined_into_id:
            parent = offering_map.get(o.combined_into_id)
            if parent:
                ClassOffering.objects.filter(pk=new.pk).update(combined_into=parent)
            else:
                flag('combined', f'{label} was combined with a class that was not carried over. It now needs its '
                                 'own schedule.', 'issues')

    for code, n in hours_notes.items():
        flag('hours', f'{code} ({", ".join(n["who"])}): hours changed in the curriculum ({n["old"]:g} → {n["new"]:g} h '
                      "a week), so last year's time slots were not reused.", 'issues')

    # 3. timetable and rooms
    for m in Meeting.objects.filter(offering_id__in=offering_map.keys()).select_related('room', 'offering__course'):
        if m.offering_id in hours_changed:
            continue
        new_offering = offering_map[m.offering_id]
        if new_offering.meetings.filter(day=m.day, start=m.start).exists():
            continue
        when = f'{timegrid.DAYS[m.day]} {timegrid.fmt_range(m.start, m.end)}'
        if m.room_id and not m.room.is_active:
            flag('room', f'{m.room.code} is no longer in use. {m.offering.course.code} '
                         f'{new_offering.own_label} ({when}) needs a room.', 'issues')
            continue
        Meeting.objects.create(offering=new_offering, day=m.day, start=m.start, end=m.end, room=m.room,
                               locked=m.locked, note=m.note)
        copied['meetings'] += 1

    # 4. teaching loads and unavailable times of this program's own faculty
    own = Faculty.objects.filter(home_program=program, is_active=True)
    for tl in FacultyTermLoad.objects.filter(term=source, faculty__in=own):
        _, created = FacultyTermLoad.objects.get_or_create(
            faculty=tl.faculty, term=target,
            defaults={f.name: getattr(tl, f.name) for f in FacultyTermLoad._meta.fields
                      if f.name not in ('id', 'faculty', 'term')})
        copied['loads'] += created
    for f in own:
        if FacultyBlock.objects.filter(faculty=f, term=target).exists():
            continue
        for b in FacultyBlock.objects.filter(faculty=f, term=source):
            FacultyBlock.objects.create(faculty=f, term=target, day=b.day, start=b.start, end=b.end, label=b.label)
            copied['blocks'] += 1

    # 5. courses added to the curriculum since then
    # A course counts as new only if no section of that year level had it last time (a class the chair
    # deliberately did not offer, e.g. one lab group, is not re-added).
    offered_before = {}
    for year, course_id in ClassOffering.objects.filter(term=source, section__program=program).values_list(
            'section__year_level', 'course_id'):
        offered_before.setdefault(year, set()).add(course_id)
    new_classes = []
    for section in section_map.values():
        before = set(section.offerings.values_list('pk', flat=True))
        if services.generate_offerings(section, exclude_courses=offered_before.get(section.year_level, ())):
            for o in section.offerings.exclude(pk__in=before).select_related('course'):
                new_classes.append(f'{o.course.code} {o.own_label}')
    if new_classes:
        flag('new', f'New in the curriculum, needs an instructor and a schedule: {", ".join(new_classes)}.', 'issues')

    # 6. clashes with what other programs already scheduled this term
    for c in services.term_conflicts(target, program)[:10]:
        flag('conflict', c['text'], 'issues')

    report = {'source': str(source), 'source_id': source.pk, 'copied': copied, 'issues': issues}
    sched = ProgramSchedule.for_(program, target)
    sched.setup_choice, sched.reused_from, sched.reuse_report, sched.report_dismissed = 'reused', source, report, False
    sched.save()
    return report


def _in_batch_curriculum(course, section, term):
    """False when the course belongs to a different curriculum than this batch follows."""
    from academics.models import curriculum_year
    if course.effective_year is None:
        return True
    return course.effective_year == curriculum_year(section.program, section.year_level, term.school_year)
