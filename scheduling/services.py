"""Business rules: access, conflicts, load computation, offering generation."""
from collections import OrderedDict, defaultdict
from dataclasses import dataclass, field
from decimal import Decimal

from django.db import transaction
from django.db.models import Prefetch, Q

from academics.models import Faculty, Program, Room, Section, Term

from . import timegrid
from .models import ClassOffering, FacultyBlock, FacultyTermLoad, Meeting, ProgramSchedule

ZERO = Decimal(0)


# --------------------------------------------------------------------------- access

def visible_program_ids(user):
    """Programs whose class details this user may see in shared timetables (None = everything)."""
    if user.is_system_admin:
        return None
    return set(viewable_programs(user).values_list('pk', flat=True))


def viewable_programs(user):
    degree = Program.objects.filter(is_faculty_group=False).select_related('college')
    if user.is_system_admin:
        return degree
    if user.is_dean and user.college_id:
        return degree.filter(college_id=user.college_id)
    if user.is_chair and user.program_id:
        return Program.objects.filter(pk=user.program_id).select_related('college')
    return Program.objects.none()


def can_edit(user, program, term=None):
    if program is None:
        return False
    if term is not None and ProgramSchedule.objects.filter(program=program, term=term, status=ProgramSchedule.FINAL).exists():
        return False
    if user.is_system_admin:
        return True
    return user.is_chair and user.program_id == program.pk


def current_term(request):
    term_id = request.session.get('term_id')
    term = Term.objects.filter(pk=term_id).first() if term_id else None
    return term or Term.objects.filter(is_current=True).first() or Term.objects.first()


def current_program(request):
    programs = viewable_programs(request.user)
    program_id = request.session.get('program_id')
    program = programs.filter(pk=program_id).first() if program_id else None
    return program or programs.first()


# --------------------------------------------------------------------------- labels

def block_text(meeting, view):
    """Text inside a timetable block, matching the printed forms.

    class program:     CPE 263 CPE1A1 / EB 204 / ENGR. ASGAR
    room utilization:  CPE 263 CPE1A1 / ENGR. ASGAR
    faculty load:      CPE 263 CPE1A1 / EB 204
    """
    o = meeting.offering
    code = o.course.code.upper()
    room = meeting.room.code if meeting.room_id else ('TBA' if not o.course.needs_room else '')
    who = o.instructor.block_name if o.instructor_id else 'TBA'
    group = o.section_label if o.group else ''
    if view == 'section':
        return [f'{code} {group}'.strip(), room, who]
    if view == 'room':
        return [f'{code} {o.section_label}', who]
    return [f'{code} {o.section_label}', room]


# --------------------------------------------------------------------------- conflicts

def _section_clash(a, b):
    """Two classes clash if any section attends both, unless they are different lab groups of it.
    Combined classes count every section that attends them."""
    for sa, ga in a.member_keys():
        for sb, gb in b.member_keys():
            if sa == sb and (ga == 0 or gb == 0 or ga == gb):
                return True
    return False


def meeting_conflicts(offering, day, start, end, room, exclude_id=None):
    """Plain-language reasons why this block cannot go here. Empty list = valid."""
    problems = []
    band = timegrid.in_fixed_band(start, end)
    if band:
        problems.append(f'Overlaps the {band.replace("  ", " ").title()} period.')
    if start < timegrid.DAY_START or end > timegrid.DAY_END:
        problems.append('Outside school hours (7:00 AM – 8:30 PM).')
    if end <= start:
        problems.append('End time must be after start time.')

    others = (Meeting.objects.filter(offering__term_id=offering.term_id, day=day, start__lt=end, end__gt=start)
              .exclude(pk=exclude_id)
              .select_related('offering__course', 'offering__section__program', 'offering__instructor', 'room')
              .prefetch_related('offering__combined__section'))
    for m in others:
        o = m.offering
        when = f'{timegrid.DAY_SHORT[m.day]} {timegrid.fmt_range(m.start, m.end)}'
        if o.pk == offering.pk:
            problems.append(f'This class already meets on {when}.')
            continue
        if offering.instructor_id and o.instructor_id == offering.instructor_id:
            problems.append(f'{o.instructor.block_name} already teaches {o.course.code} {o.section_label} on {when}.')
        if _section_clash(offering, o):
            problems.append(f'{offering.section_label} already has {o.course.code} on {when}.')
        if room is not None and m.room_id == room.pk:
            problems.append(f'{room.code} is used by {o.course.code} {o.section_label} ({o.section.program.code}) on {when}.')
    if offering.instructor_id:
        for b in FacultyBlock.objects.filter(faculty_id=offering.instructor_id, term_id=offering.term_id, day=day,
                                             start__lt=end, end__gt=start):
            problems.append(f'{offering.instructor.block_name} is unavailable ({b.label}) {timegrid.fmt_range(b.start, b.end)}.')
    seen, unique = set(), []
    for p in problems:
        if p not in seen:
            seen.add(p)
            unique.append(p)
    return unique


def policy_warnings(offering, day, start, end, room):
    """Rules the chair may knowingly override."""
    warnings = []
    evening_only = offering.category in ClassOffering.OUTSIDE_REGULAR
    if evening_only and start < timegrid.EVENING_START and day != timegrid.SATURDAY:
        warnings.append(f'{offering.get_category_display()} is normally scheduled after 5:00 PM (deloading rule).')
    if offering.category == ClassOffering.REGULAR and end > timegrid.REGULAR_END and day != timegrid.SATURDAY:
        warnings.append('Regular load is normally inside official hours (before 5:00 PM).')
    if room is not None and offering.needs_lab_room and not room.is_lab:
        warnings.append(f'{room.code} is not a laboratory.')
    if room is not None and offering.section.size and room.capacity and room.capacity < offering.section.size:
        warnings.append(f'{room.code} seats {room.capacity}; {offering.section.code} has {offering.section.size} students.')
    return warnings


def term_conflicts(term, program=None):
    """All hard conflicts among saved meetings in a term (optionally touching one program)."""
    meetings = list(Meeting.objects.filter(offering__term=term)
                    .select_related('offering__course', 'offering__section__program', 'offering__instructor', 'room')
                    .prefetch_related('offering__combined__section'))
    by_day = defaultdict(list)
    for m in meetings:
        by_day[m.day].append(m)
    issues = []
    for day, items in by_day.items():
        items.sort(key=lambda m: m.start)
        for i, a in enumerate(items):
            for b in items[i + 1:]:
                if b.start >= a.end:
                    break
                if program and program.pk not in (a.offering.section.program_id, b.offering.section.program_id):
                    continue
                if a.offering_id == b.offering_id:
                    issues.append({'a': a, 'b': b, 'reasons': ['class'],
                                   'text': f'{a.offering} has two overlapping meetings on {timegrid.DAYS[day]}.'})
                    continue
                reasons = []
                if a.offering.instructor_id and a.offering.instructor_id == b.offering.instructor_id:
                    reasons.append(f'instructor {a.offering.instructor.block_name}')
                if _section_clash(a.offering, b.offering):
                    reasons.append(f'section {a.offering.section.code}')
                if a.room_id and a.room_id == b.room_id:
                    reasons.append(f'room {a.room.code}')
                if reasons:
                    issues.append({
                        'a': a, 'b': b, 'reasons': reasons,
                        'text': (f'{a.offering} and {b.offering} overlap on {timegrid.DAYS[day]} '
                                 f'{timegrid.fmt_range(max(a.start, b.start), min(a.end, b.end))} — same {", ".join(reasons)}.'),
                    })
    return issues


# --------------------------------------------------------------------------- loads

@dataclass
class LoadRow:
    category: str
    course: object
    offerings: list = field(default_factory=list)

    @property
    def units(self):
        return self.offerings[0].units

    @property
    def loads(self):
        return len(self.offerings)

    @property
    def lec(self):
        return self.offerings[0].lec_hours

    @property
    def lab(self):
        return self.offerings[0].lab_hours

    @property
    def total(self):
        return (self.lec + self.lab) * self.loads

    @property
    def man_hours(self):
        return self.total

    @property
    def sections_label(self):
        labels = [o.section_label for o in self.offerings]
        if len(labels) == 1:
            return labels[0]
        prefix = self.offerings[0].section.program.prefix.upper()
        return labels[0] + ''.join('/' + (lbl[len(prefix):] if lbl.startswith(prefix) else lbl) for lbl in labels[1:])

    @property
    def description(self):
        nf = f'  ({self.course.nf_code})' if self.course.nf_code else ''
        return f'{self.course.title} ({self.sections_label}){nf}'


def _group_rows(offerings):
    """Group offerings with the same course, category and hours into one form row (Number of Loads)."""
    rows = OrderedDict()
    for o in offerings:
        key = (o.category, o.course_id, o.lec_units, o.lab_units, o.lec_hours, o.lab_hours)
        rows.setdefault(key, LoadRow(o.category, o.course)).offerings.append(o)
    return list(rows.values())


def faculty_load(faculty, term):
    term_load = FacultyTermLoad.objects.filter(faculty=faculty, term=term).first() or FacultyTermLoad(faculty=faculty, term=term)
    offerings = list(ClassOffering.objects.filter(term=term, instructor=faculty, combined_into__isnull=True)
                     .select_related('course', 'section__program')
                     .prefetch_related(Prefetch('meetings', queryset=Meeting.objects.select_related('room')),
                                       'combined__section__program')
                     .order_by('category', 'course__code', 'section__year_level', 'section__letter', 'group'))
    groups = []
    for cat, label in ClassOffering.CATEGORY_CHOICES:
        rows = _group_rows([o for o in offerings if o.category == cat])
        if rows:
            groups.append({'key': cat, 'label': label.upper().replace('SERVICE CREDIT', 'SERVICE CREDITS'), 'rows': rows})
    all_rows = [r for g in groups for r in g['rows']]
    teaching_hours = sum((r.man_hours for r in all_rows), ZERO)
    meetings = [m for o in offerings for m in o.meetings.all()]
    days_with_class = {m.day for m in meetings}
    scheduled_hours = Decimal(sum(m.minutes for m in meetings)) / 60
    regular_hours = sum((r.man_hours for r in all_rows if r.category == ClassOffering.REGULAR), ZERO)
    sizes = [o.section.size for o in offerings if o.section.size]
    return {
        'faculty': faculty,
        'term': term,
        'term_load': term_load,
        'groups': groups,
        'rows': all_rows,
        'offerings': offerings,
        'meetings': meetings,
        'blocks': list(FacultyBlock.objects.filter(faculty=faculty, term=term)),
        'totals': {
            'units': sum((r.units for r in all_rows), ZERO),
            'loads': sum(r.loads for r in all_rows),
            'lec': sum((r.lec for r in all_rows), ZERO),
            'lab': sum((r.lab for r in all_rows), ZERO),
            'total': teaching_hours,
            'man_hours': teaching_hours,
        },
        'classroom_hours': teaching_hours,
        'regular_hours': regular_hours,
        'overload': max(teaching_hours - term_load.teaching_load_hours, ZERO),
        'over_regular_cap': regular_hours > term_load.teaching_load_hours,
        'preparations': len({o.course_id for o in offerings}),
        'programs': len({o.section.program_id for o in offerings}),
        'average_class_size': term_load.average_class_size or (round(sum(sizes) / len(sizes)) if sizes else ''),
        'avg_hours_per_day': round(scheduled_hours / len(days_with_class), 2) if days_with_class else ZERO,
        'scheduled_hours': scheduled_hours,
        'unscheduled': [o for o in offerings if o.scheduled_minutes() < o.required_minutes],
    }


def faculty_summary(term, faculty_qs):
    """Quick per-instructor totals for list pages."""
    hours = defaultdict(lambda: ZERO)
    lab = defaultdict(lambda: ZERO)
    regular = defaultdict(lambda: ZERO)
    preps = defaultdict(set)
    for o in ClassOffering.objects.filter(term=term, instructor__in=faculty_qs, combined_into__isnull=True).only(
            'instructor_id', 'course_id', 'lec_hours', 'lab_hours', 'category'):
        hours[o.instructor_id] += o.lec_hours + o.lab_hours
        lab[o.instructor_id] += o.lab_hours
        preps[o.instructor_id].add(o.course_id)
        if o.category == ClassOffering.REGULAR:
            regular[o.instructor_id] += o.lec_hours + o.lab_hours
    loads = {tl.faculty_id: tl for tl in FacultyTermLoad.objects.filter(term=term, faculty__in=faculty_qs)}
    out = {}
    for f in faculty_qs:
        cap = loads[f.pk].teaching_load_hours if f.pk in loads else Decimal('21')
        out[f.pk] = {'hours': hours[f.pk], 'lab': lab[f.pk], 'regular': regular[f.pk], 'cap': cap,
                     'preps': len(preps[f.pk]), 'over': regular[f.pk] > cap,
                     'pct': min(int(hours[f.pk] / cap * 100), 100) if cap else 0}
    return out


def suggest_categories(faculty, term, program):
    """Fill the instructor's regular load up to their teaching load; the rest becomes extra load.
    Classes for another program's sections become service credits."""
    term_load = FacultyTermLoad.objects.filter(faculty=faculty, term=term).first()
    cap = term_load.teaching_load_hours if term_load else Decimal('21')
    used = ZERO
    changed = 0
    offerings = (ClassOffering.objects.filter(term=term, instructor=faculty, combined_into__isnull=True)
                 .select_related('section').order_by('-lab_hours', 'course__code', 'section__year_level', 'group'))
    for o in offerings:
        if o.section.program_id != faculty.home_program_id:
            new = ClassOffering.SERVICE
        elif used + o.hours <= cap:
            new = ClassOffering.REGULAR
            used += o.hours
        else:
            new = ClassOffering.EXTRA
        if o.category != new and (o.section.program_id == program.pk):
            o.category = new
            o.save(update_fields=['category'])
            changed += 1
    return changed


# --------------------------------------------------------------------------- offerings

@transaction.atomic
def generate_offerings(section, exclude_courses=()):
    """Create the classes a section takes this term from the curriculum. Existing ones are kept."""
    created = 0
    from academics.models import curriculum_courses
    courses = (curriculum_courses(section.program, section.year_level, section.term.semester,
                                  section.term.school_year)
               .exclude(pk__in=list(exclude_courses)))
    for course in courses:
        groups = course.lab_groups if course.lab_hours and course.lab_groups > 1 else 1
        if groups > 1:
            if course.lec_hours:
                _, new = ClassOffering.objects.get_or_create(
                    section=section, course=course, group=0,
                    defaults=dict(term=section.term, lec_units=course.lec_units, lec_hours=course.lec_hours))
                created += new
            for g in range(1, groups + 1):
                _, new = ClassOffering.objects.get_or_create(
                    section=section, course=course, group=g,
                    defaults=dict(term=section.term, lab_units=course.lab_units, lab_hours=course.lab_hours))
                created += new
        else:
            _, new = ClassOffering.objects.get_or_create(
                section=section, course=course, group=0,
                defaults=dict(term=section.term, lec_units=course.lec_units, lab_units=course.lab_units,
                              lec_hours=course.lec_hours, lab_hours=course.lab_hours))
            created += new
    return created


def program_progress(program, term):
    offerings = list(ClassOffering.objects.filter(term=term, section__program=program)
                     .select_related('combined_into').prefetch_related('meetings', 'combined_into__meetings'))
    total = len(offerings)
    assigned = sum(1 for o in offerings if o.instructor_id)
    scheduled = sum(1 for o in offerings if o.scheduled_minutes() >= o.required_minutes and o.required_minutes)
    return {'total': total, 'assigned': assigned, 'scheduled': scheduled,
            'unassigned': total - assigned, 'unscheduled': total - scheduled}


@transaction.atomic
def combine(child, parent):
    """Make `child` attend `parent`'s meetings (one class, one load)."""
    if child.pk == parent.pk or child.course_id != parent.course_id or child.term_id != parent.term_id:
        raise ValueError('Only the same course in the same term can be combined.')
    if parent.combined_into_id:
        parent = parent.combined_into
    for grandchild in child.combined.all():
        grandchild.combined_into = parent
        grandchild.save(update_fields=['combined_into'])
    child.meetings.all().delete()
    child.combined_into = parent
    child.instructor_id = parent.instructor_id
    child.category = parent.category
    child.save(update_fields=['combined_into', 'instructor', 'category'])
    return parent


def section_meetings(section):
    """Meetings a section attends, including combined classes hosted by another section."""
    return (Meeting.objects.filter(Q(offering__section=section) | Q(offering__combined__section=section))
            .distinct().select_related('offering__course', 'offering__section__program', 'offering__instructor', 'room')
            .prefetch_related('offering__combined__section'))


def rooms_for(program):
    """Active rooms, the program's own college buildings first."""
    rooms = list(Room.objects.filter(is_active=True).select_related('building__college', 'in_charge'))
    rooms.sort(key=lambda r: (r.owner_college_id != program.college_id, r.code))
    return rooms


def sections_for(program, term):
    return Section.objects.filter(program=program, term=term).select_related('adviser', 'program')


def faculty_for(program, term):
    """Faculty of the program plus anyone from elsewhere already teaching its sections."""
    ids = set(Faculty.objects.filter(home_program=program, is_active=True).values_list('pk', flat=True))
    ids |= set(ClassOffering.objects.filter(term=term, section__program=program, instructor__isnull=False)
               .values_list('instructor_id', flat=True))
    return Faculty.objects.filter(pk__in=ids).select_related('home_program')


# --------------------------------------------------------------------------- directory: colleges -> programs

def program_card(program, term):
    """Progress figures for one program, used on the college and program pages."""
    prog = program_progress(program, term)
    status = ProgramSchedule.objects.filter(program=program, term=term).first()
    total = prog['total']
    prog.update({
        'program': program,
        'final': bool(status and status.is_final),
        'sections': Section.objects.filter(program=program, term=term).count(),
        'faculty': Faculty.objects.filter(home_program=program, is_active=True).count(),
        'courses': program.courses.count(),
        'pct': int(prog['scheduled'] / total * 100) if total else 0,
        'started': total > 0,
    })
    return prog


def college_overview(term):
    """One entry per college with its programs' combined progress."""
    from academics.models import College
    out = []
    for c in College.objects.prefetch_related('programs'):
        cards = [program_card(p, term) for p in c.programs.all() if not p.is_faculty_group]
        total = sum(x['total'] for x in cards)
        scheduled = sum(x['scheduled'] for x in cards)
        out.append({
            'college': c, 'programs': cards, 'n_programs': len(cards),
            'final': sum(x['final'] for x in cards), 'total': total, 'scheduled': scheduled,
            'pct': int(scheduled / total * 100) if total else 0,
            'dean': c.dean,
        })
    return out


# --------------------------------------------------------------------------- requests between colleges

def incoming_requests(college, term):
    """Classes of other colleges' sections whose subject asks this college for the instructor (e.g. GE -> CAS)."""
    from django.db.models import Q
    asked = Q(request_college=college) | Q(request_college__isnull=True, course__service_college=college)
    return (ClassOffering.objects.filter(asked, term=term, combined_into__isnull=True)
            .exclude(section__program__college=college)
            .select_related('course', 'section__program__college', 'instructor__home_program')
            .prefetch_related('meetings__room', 'combined__section')
            .order_by('section__program__code', 'section__year_level', 'section__letter', 'course__code'))


def pending_request_count(user, term):
    if not term or not getattr(user, 'college_id', None) or not (user.is_chair or user.is_dean):
        return 0
    return incoming_requests(user.college, term).filter(instructor__isnull=True).count()


def course_instructors(program, term):
    """{course_id: [{'section', 'name', 'state'}]} for this term, for the Instructor column of the curriculum.
    state: 'assigned' | 'requested' (waiting for another college) | 'none'."""
    out = {}
    if not term:
        return out
    qs = (ClassOffering.objects.filter(term=term, section__program=program)
          .select_related('course__service_college', 'section__program', 'instructor', 'combined_into__instructor')
          .order_by('section__year_level', 'section__letter', 'group'))
    for o in qs:
        teacher = o.combined_into.instructor if o.combined_into_id else o.instructor
        if teacher:
            state, name = 'assigned', teacher.block_name
        elif o.requested_college:
            state, name = 'requested', f'Requested from {o.requested_college.code}'
        else:
            state, name = 'none', 'No instructor yet'
        out.setdefault(o.course_id, []).append({'section': o.own_label, 'name': name, 'state': state})
    # One line when every section has the same teacher.
    for cid, rows in out.items():
        if len({(r['name'], r['state']) for r in rows}) == 1:
            out[cid] = [dict(rows[0], section='')]
    return out
