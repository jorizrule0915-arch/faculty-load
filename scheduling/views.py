from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.db.models import Count, Max, Prefetch, Q
from django.http import HttpResponse, HttpResponseForbidden, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from academics.models import Building, College, Course, Faculty, Program, Room, Section, Term

from . import grid as gridmod
from . import services, solver, timegrid
from .exporting.pdf import PdfUnavailable, xlsx_to_pdf
from .exporting.xlsx import build_workbook
from .forms import (BuildingForm, CourseForm, FacultyBlockForm, FacultyForm, FacultyTermLoadForm, MeetingForm,
                    RoomForm, SectionForm, TermForm)
from .models import ClassOffering, FacultyBlock, FacultyTermLoad, Meeting, ProgramSchedule, SolverRun


# --------------------------------------------------------------------------- helpers

def scoped(view):
    """Login required; attaches request.term, request.program and request.can_edit."""
    @login_required
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        request.term = services.current_term(request)
        request.program = services.current_program(request)
        request.can_edit = bool(request.term and services.can_edit(request.user, request.program, request.term))
        request.can_manage = bool(request.program and services.can_edit(request.user, request.program))
        if request.term is None or request.program is None:
            return redirect('setup_needed')
        return view(request, *args, **kwargs)
    return wrapper


def editor_only(view):
    """POST handlers that change the schedule: chairs (and admins) of the current program only."""
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not request.can_edit:
            msg = 'This schedule is final or view-only.' if request.user.is_chair else 'Deans have view-only access.'
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'ok': False, 'errors': [msg]}, status=403)
            messages.error(request, msg)
            return redirect(request.META.get('HTTP_REFERER') or 'dashboard')
        return view(request, *args, **kwargs)
    return wrapper


def back(request, default='dashboard'):
    return redirect(request.POST.get('next') or request.META.get('HTTP_REFERER') or default)


def program_offerings(program, term):
    return (ClassOffering.objects.filter(term=term, section__program=program)
            .select_related('course__service_college', 'request_college', 'section__program', 'instructor__home_program',
                            'preferred_room'))


def meetings_qs(term):
    return Meeting.objects.filter(offering__term=term).select_related(
        'offering__course', 'offering__section__program__college', 'offering__instructor', 'room')


# --------------------------------------------------------------------------- setup / switching

@login_required
def setup_needed(request):
    programs = services.viewable_programs(request.user)
    return render(request, 'app/setup_needed.html', {
        'has_term': Term.objects.exists(), 'has_program': programs.exists(), 'form': TermForm(),
    })


@login_required
@require_POST
def term_create(request):
    if request.user.is_dean:
        messages.error(request, 'Deans have view-only access.')
        return back(request)
    form = TermForm(request.POST)
    if form.is_valid():
        d = form.cleaned_data
        term = Term.objects.filter(school_year=d['school_year'], semester=d['semester']).first()
        if term:
            if d.get('is_current') and not term.is_current:
                term.is_current = True
                term.save()
            messages.info(request, f'{term} already exists, so it is now open.')
        else:
            term = form.save()
            messages.success(request, f'Term {term} added and opened.')
        request.session['term_id'] = term.pk
    else:
        messages.error(request, 'Could not add term: ' + '; '.join(e for errs in form.errors.values() for e in errs))
    return back(request)


@login_required
@require_POST
def switch(request):
    if request.POST.get('term'):
        request.session['term_id'] = int(request.POST['term'])
    if request.POST.get('program'):
        request.session['program_id'] = int(request.POST['program'])
    return back(request)


# --------------------------------------------------------------------------- dashboard

@scoped
def dashboard(request):
    """Admin: all colleges as tiles. Dean: the programs of their college. Chair: their own program."""
    term, user = request.term, request.user
    if user.is_system_admin:
        return render(request, 'app/dashboard_admin.html', {'colleges': services.college_overview(term)})
    if user.is_dean and user.college_id:
        return college_detail(request, user.college.code)
    program = request.program
    progress = services.program_progress(program, term)
    faculty = services.faculty_for(program, term)
    conflicts = services.term_conflicts(term, program)
    from . import reuse
    schedule = ProgramSchedule.for_(program, term)
    welcome = None
    if request.can_edit and reuse.needs_welcome(program, term):
        srcs = list(reuse.sources(program, term))
        welcome = {'sources': [reuse.summary(program, t) for t in srcs]}
    return render(request, 'app/dashboard.html', {
        'progress': progress, 'faculty': faculty, 'summary': services.faculty_summary(term, faculty),
        'conflict_count': len(conflicts), 'schedule': schedule,
        'n_sections': services.sections_for(program, term).count(),
        'welcome': welcome, 'suppress_tour': bool(welcome),
        'report': schedule.reuse_report if schedule.setup_choice == 'reused' and not schedule.report_dismissed else None,
    })


@scoped
@editor_only
@require_POST
def term_setup(request):
    """Answer to the start-of-term welcome: reuse a past term, start fresh, or hide the carry-over report."""
    from . import reuse
    program, term = request.program, request.term
    action = request.POST.get('action')
    sched = ProgramSchedule.for_(program, term)
    if action == 'reuse':
        source = get_object_or_404(reuse.sources(program, term), pk=request.POST.get('source'))
        ids = [int(x) for x in request.POST.getlist('sections') if x.isdigit()]
        if not ids:
            messages.error(request, 'Choose at least one section to carry over.')
            return redirect('dashboard')
        reuse.reuse(program, source, term, section_ids=ids)  # the dashboard shows the report card
    elif action == 'fresh':
        sched.setup_choice = 'fresh'
        sched.save(update_fields=['setup_choice'])
        return redirect('section_list')
    elif action == 'dismiss':
        sched.report_dismissed = True
        sched.save(update_fields=['report_dismissed'])
    return redirect('dashboard')


@scoped
@require_POST
def finalize(request):
    sched = ProgramSchedule.for_(request.program, request.term)
    if not services.can_edit(request.user, request.program):
        messages.error(request, 'Only the program chair can finalize this schedule.')
        return back(request)
    if sched.is_final:
        sched.status, sched.finalized_by, sched.finalized_at = ProgramSchedule.DRAFT, None, None
        messages.info(request, 'Schedule reopened for editing.')
    else:
        conflicts = services.term_conflicts(request.term, request.program)
        if conflicts:
            messages.error(request, f'Resolve {len(conflicts)} conflict(s) before finalizing.')
            return back(request)
        sched.status, sched.finalized_by, sched.finalized_at = ProgramSchedule.FINAL, request.user, timezone.now()
        messages.success(request, 'Schedule finalized. It is now read-only until reopened.')
    sched.save()
    return back(request)


# --------------------------------------------------------------------------- faculty

@scoped
def faculty_list(request):
    faculty = services.faculty_for(request.program, request.term)
    summary = services.faculty_summary(request.term, faculty)
    rows = [{'f': f, 's': summary[f.pk]} for f in faculty]
    form = FacultyForm() if request.can_manage else None
    if request.method == 'POST' and request.can_manage:
        form = FacultyForm(request.POST)
        if form.is_valid():
            f = form.save(commit=False)
            f.home_program = request.program
            f.save()
            messages.success(request, f'{f.full_name} added.')
            return redirect('faculty_load', pk=f.pk)
    return render(request, 'app/faculty_list.html', {'rows': rows, 'form': form})


@scoped
def faculty_edit(request, pk):
    f = get_object_or_404(Faculty, pk=pk)
    if not services.can_edit(request.user, f.home_program):
        return HttpResponseForbidden('You can only edit faculty of your own program.')
    form = FacultyForm(request.POST or None, instance=f)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Faculty profile saved.')
        return redirect('faculty_load', pk=f.pk)
    return render(request, 'app/form_page.html', {'form': form, 'title': f'Edit {f.full_name}',
                                                  'cancel': reverse('faculty_load', args=[f.pk])})


@scoped
def faculty_load(request, pk):
    f = get_object_or_404(Faculty.objects.select_related('home_program__college'), pk=pk)
    term = request.term
    data = services.faculty_load(f, term)
    term_load, _ = (FacultyTermLoad.objects.get_or_create(faculty=f, term=term)
                    if request.can_edit else (data['term_load'], False))
    load_form = FacultyTermLoadForm(instance=term_load)
    block_form = FacultyBlockForm()
    if request.method == 'POST' and request.can_edit:
        action = request.POST.get('action')
        if action == 'load':
            load_form = FacultyTermLoadForm(request.POST, instance=term_load)
            if load_form.is_valid():
                load_form.save()
                messages.success(request, 'Load hours saved.')
                return redirect('faculty_load', pk=f.pk)
        elif action == 'block':
            block_form = FacultyBlockForm(request.POST)
            if block_form.is_valid():
                b = block_form.save(commit=False)
                b.faculty, b.term = f, term
                b.save()
                messages.success(request, 'Unavailable time added.')
                return redirect('faculty_load', pk=f.pk)
        elif action == 'delete_block':
            FacultyBlock.objects.filter(pk=request.POST.get('block'), faculty=f).delete()
            return redirect('faculty_load', pk=f.pk)
        elif action == 'suggest':
            n = services.suggest_categories(f, term, request.program)
            messages.success(request, f'Load categories updated ({n} changed).')
            return redirect('faculty_load', pk=f.pk)
    items = gridmod.meeting_items(data['meetings'], 'faculty', services.block_text,
                                  visible=services.visible_program_ids(request.user))
    items += [{'day': b.day, 'start': b.start, 'end': b.end, 'lines': [b.label], 'kind': 'block', 'color': 'stone'}
              for b in data['blocks']]
    return render(request, 'app/faculty_load.html', {
        'f': f, 'data': data, 'grid': gridmod.build(items), 'load_form': load_form, 'block_form': block_form,
        'can_edit_profile': services.can_edit(request.user, f.home_program),
    })


# --------------------------------------------------------------------------- courses

@scoped
def course_list(request):
    program = request.program
    courses = Course.objects.filter(program=program).select_related('service_college')
    year = request.GET.get('year')
    sem = request.GET.get('sem')
    if year:
        courses = courses.filter(year_level=year)
    if sem:
        courses = courses.filter(semester=sem)
    curricula = _curricula(program, request.term)
    cur = request.GET.get('cur', '')
    if cur == 'all':
        pass
    elif cur.isdigit():
        courses = courses.filter(effective_year=int(cur))
    elif curricula and not cur:  # default: the newest curriculum
        cur = str(curricula[0]['year'])
        courses = courses.filter(effective_year=curricula[0]['year'])
    form = CourseForm(initial={'semester': request.term.semester,
                               'effective_year': cur if cur.isdigit() else None}) if request.can_manage else None
    if request.method == 'POST' and request.can_manage:
        form = CourseForm(request.POST)
        if form.is_valid():
            c = form.save(commit=False)
            c.program = program
            try:
                c.save()
                messages.success(request, f'{c.code} added.')
                return redirect(request.get_full_path())
            except IntegrityError:
                form.add_error('code', 'This course already exists in this curriculum.')
    prospectus = _prospectus(courses) if cur != 'all' else None
    shown = next((k for k in curricula if str(k['year']) == cur), None)
    return render(request, 'app/course_list.html', {'courses': courses, 'form': form, 'year': year, 'sem': sem,
                                                    'curricula': curricula, 'cur': cur, 'prospectus': prospectus,
                                                    'shown_curriculum': shown,
                                                    'teachers': services.course_instructors(program, request.term)})


YEAR_WORDS = {1: 'First Year', 2: 'Second Year', 3: 'Third Year', 4: 'Fourth Year', 5: 'Fifth Year', 6: 'Sixth Year'}
SEM_WORDS = {'1st': 'First Semester', '2nd': 'Second Semester', 'summer': 'Summer'}


def _prospectus(courses):
    """Courses laid out like the printed prospectus: years, then semesters with sub-totals, then a grand total."""
    from decimal import Decimal
    zero = Decimal(0)
    years, grand = [], {'lec': zero, 'lab': zero, 'units': zero}
    order = {'1st': 0, '2nd': 1, 'summer': 2}
    for c in sorted(courses, key=lambda c: (c.year_level, order.get(c.semester, 3), c.sort_order or 999, c.code)):
        if not years or years[-1]['year'] != c.year_level:
            years.append({'year': c.year_level, 'label': YEAR_WORDS.get(c.year_level, f'Year {c.year_level}'),
                          'sems': []})
        sems = years[-1]['sems']
        if not sems or sems[-1]['sem'] != c.semester:
            sems.append({'sem': c.semester, 'label': SEM_WORDS.get(c.semester, c.semester),
                         'rows': [], 'lec': zero, 'lab': zero, 'units': zero})
        block = sems[-1]
        block['rows'].append(c)
        for t in (block, grand):
            t['lec'] += c.lec_units or zero
            t['lab'] += c.lab_units or zero
            t['units'] += c.units
    return {'years': years, 'grand': grand} if years else None


def _curricula(program, term):
    """The program's dated curricula, newest first, with the year levels that follow each one this term."""
    from academics.models import curriculum_year
    rows = {}
    for y, label in (program.courses.exclude(effective_year=None)
                     .values_list('effective_year', 'curriculum').distinct()):
        rows.setdefault(y, {'year': y, 'label': label or f'{y} curriculum', 'levels': []})
    if not rows:
        return []
    top = program.courses.aggregate(m=Max('year_level'))['m'] or 4
    for level in range(1, max(top, 4) + 1):
        y = curriculum_year(program, level, term.school_year)
        if y in rows:
            rows[y]['levels'].append(level)
    return sorted(rows.values(), key=lambda r: -r['year'])


@scoped
def course_edit(request, pk):
    c = get_object_or_404(Course, pk=pk, program=request.program)
    if not request.can_manage:
        return HttpResponseForbidden()
    if request.method == 'POST' and request.POST.get('action') == 'delete':
        if c.offerings.exists():
            messages.error(request, 'This course has classes this term; remove them first.')
        else:
            c.delete()
            messages.success(request, 'Course deleted.')
            return redirect('course_list')
    form = CourseForm(request.POST or None, instance=c)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Course saved. Existing classes keep their hours; regenerate sections to add new ones.')
        return redirect('course_list')
    return render(request, 'app/form_page.html', {'form': form, 'title': f'Edit {c.code}', 'cancel': reverse('course_list'),
                                                  'delete': True})


# --------------------------------------------------------------------------- sections & class program

@scoped
def section_list(request):
    program, term = request.program, request.term
    form = SectionForm(program=program) if request.can_edit else None
    if request.method == 'POST' and request.can_edit:
        form = SectionForm(request.POST, program=program)
        if form.is_valid():
            s = form.save(commit=False)
            s.program, s.term = program, term
            try:
                s.save()
            except IntegrityError:
                messages.error(request, 'That section already exists.')
                return redirect('section_list')
            n = services.generate_offerings(s)
            messages.success(request, f'Section {s.code} added with {n} classes from the curriculum.')
            return redirect('section_list')
    sections = services.sections_for(program, term).prefetch_related(
        Prefetch('offerings', queryset=ClassOffering.objects.select_related('course', 'instructor').prefetch_related('meetings')))
    rows = []
    for s in sections:
        offs = list(s.offerings.all())
        rows.append({'s': s, 'count': len(offs), 'units': sum(o.units for o in offs if o.group <= 1),
                     'assigned': sum(1 for o in offs if o.instructor_id),
                     'scheduled': sum(1 for o in offs if o.required_minutes and o.scheduled_minutes() >= o.required_minutes)})
    return render(request, 'app/section_list.html', {'rows': rows, 'form': form})


@scoped
@editor_only
@require_POST
def section_action(request, pk):
    s = get_object_or_404(Section, pk=pk, program=request.program, term=request.term)
    action = request.POST.get('action')
    if action == 'generate':
        n = services.generate_offerings(s)
        messages.success(request, f'{n} new class(es) added to {s.code}.')
    elif action == 'delete':
        if Meeting.objects.filter(offering__section=s).exists() and not request.POST.get('confirm'):
            messages.error(request, f'{s.code} has scheduled classes. Tick "confirm" to delete anyway.')
        else:
            code = s.code
            s.delete()
            messages.success(request, f'Section {code} deleted.')
            return redirect('section_list')
    elif action == 'update':
        form = SectionForm(request.POST, instance=s, program=request.program)
        if form.is_valid():
            form.save()
            messages.success(request, 'Section saved.')
    return back(request)


def _section_offerings(section):
    return list(section.offerings.select_related('course', 'instructor', 'section__program', 'combined_into__section__program')
                .prefetch_related('combined_into__combined__section', 'combined__section')
                .order_by('course__code', 'group'))


@scoped
def class_program(request, pk):
    s = get_object_or_404(Section.objects.select_related('program__college', 'adviser'), pk=pk,
                          program__in=services.viewable_programs(request.user))
    offerings = _section_offerings(s)
    meetings = list(services.section_meetings(s))
    courses = []
    for o in offerings:
        if o.course not in courses:
            courses.append(o.course)
    items = gridmod.meeting_items(meetings, 'section', services.block_text)
    return render(request, 'app/class_program.html', {
        's': s, 'offerings': offerings, 'courses': courses, 'grid': gridmod.build(items),
        'total_units': sum(c.units for c in courses), 'total_hours': sum(o.hours for o in offerings),
        'sections': services.sections_for(request.program, request.term),
    })


# --------------------------------------------------------------------------- loading (assign instructors)

def _request_locked(o):
    """True when the instructor is not this chair's choice: the subject itself is marked 'Instructor from' another
    college (change it in the Curriculum), or the other college already assigned someone (they release it)."""
    return bool(o.requested_college and (not o.request_college_id or o.instructor_id))


@scoped
def loading(request):
    program, term = request.program, request.term
    offerings = list(program_offerings(program, term).select_related('combined_into__section__program')
                     .prefetch_related('meetings', 'combined_into__meetings', 'combined__section'))
    if request.method == 'POST':
        if not request.can_edit:
            messages.error(request, 'View-only.')
            return redirect('loading')
        changed = 0
        # Only the college's own faculty: other colleges' faculty lists are not visible (they are requested instead).
        valid_faculty = set(Faculty.objects.filter(is_active=True, home_program__college=program.college)
                            .values_list('pk', flat=True))
        other_colleges = {c.pk: c for c in College.objects.exclude(pk=program.college_id)}
        requested = []
        with transaction.atomic():
            for o in offerings:
                if o.is_combined_child or _request_locked(o):
                    continue  # follows its parent class / the other college assigns the instructor
                inst = request.POST.get(f'instructor_{o.pk}')
                cat = request.POST.get(f'category_{o.pk}')
                if inst is None and cat is None:
                    continue
                new_cat = cat if cat in dict(ClassOffering.CATEGORY_CHOICES) else o.category
                if inst and inst.startswith('req:'):
                    # "Request from CAS" picked in the instructor list: that college's chairs assign the teacher.
                    c = other_colleges.get(int(inst[4:]) if inst[4:].isdigit() else 0)
                    if c and (o.request_college_id != c.pk or o.instructor_id or new_cat != o.category):
                        o.request_college, o.instructor_id, o.category = c, None, new_cat
                        o.save(update_fields=['request_college', 'instructor', 'category'])
                        o.combined.update(instructor_id=None, category=new_cat)
                        requested.append(f'{o.course.code} {o.section_label} → {c.code}')
                        changed += 1
                    continue
                new_inst = int(inst) if inst and inst.isdigit() and int(inst) in valid_faculty else None
                if new_inst != o.instructor_id or new_cat != o.category or o.request_college_id:
                    o.instructor_id, o.category, o.request_college = new_inst, new_cat, None
                    o.save(update_fields=['instructor', 'category', 'request_college'])
                    o.combined.update(instructor_id=new_inst, category=new_cat)
                    changed += 1
        messages.success(request, f'{changed} class(es) updated.')
        if requested:
            messages.info(request, 'Requested: ' + '; '.join(requested) + '. Their program chairs assign the '
                                   'instructor under Requests. You still set the time and room.')
        return redirect(request.get_full_path())
    sections = services.sections_for(program, term)
    sec = request.GET.get('section')
    if sec:
        offerings = [o for o in offerings if str(o.section_id) == sec]
    if request.GET.get('unassigned'):
        offerings = [o for o in offerings if not o.instructor_id]
    own = sorted(Faculty.objects.filter(home_program=program, is_active=True), key=lambda f: f.sort_key)
    others = sorted(Faculty.objects.filter(is_active=True, home_program__college=program.college)
                    .exclude(home_program=program).select_related('home_program'), key=lambda f: f.sort_key)
    # Load totals: own faculty plus same-college faculty teaching here (not other colleges' requested teachers).
    faculty_ids = {f.pk for f in own} | {o.instructor_id for o in offerings
                                         if o.instructor_id and not o.requested_college}
    summary = services.faculty_summary(term, Faculty.objects.filter(pk__in=faculty_ids))
    by_course = {}
    for o in program_offerings(program, term).filter(combined_into__isnull=True).prefetch_related('combined__section'):
        by_course.setdefault(o.course_id, []).append(o)
    for o in offerings:
        hosts_others = bool(o.combined.all())
        o.combine_options = [] if hosts_others else [
            p for p in by_course.get(o.course_id, []) if p.pk != o.pk and p.section_id != o.section_id]
    summary_faculty = sorted(Faculty.objects.filter(pk__in=faculty_ids), key=lambda f: f.sort_key)
    for f in summary_faculty:
        f.s = summary[f.pk]
        f.left = f.s['cap'] - f.s['regular']
        f.over_by = -f.left
    for o in offerings:
        o.request_locked = _request_locked(o)
    countable = [o for o in offerings if not o.is_combined_child]
    return render(request, 'app/loading.html', {
        'offerings': offerings, 'sections': sections, 'own': own, 'others': others, 'summary': summary,
        'summary_faculty': summary_faculty,
        'n_assigned': sum(1 for o in countable if o.instructor_id),
        'n_unassigned': sum(1 for o in countable if not o.instructor_id and not o.requested_college),
        'n_requested': sum(1 for o in countable if o.requested_college and not o.instructor_id),
        'n_over': sum(1 for f in summary_faculty if f.s['over']),
        'categories': ClassOffering.CATEGORY_CHOICES, 'section_filter': sec,
        'other_colleges': College.objects.exclude(pk=request.program.college_id),
    })


@scoped
@editor_only
@require_POST
def offering_action(request, pk):
    o = get_object_or_404(ClassOffering, pk=pk, section__program=request.program, term=request.term)
    action = request.POST.get('action')
    if action == 'delete':
        o.delete()
        messages.success(request, 'Class removed.')
    elif action == 'combine':
        parent = get_object_or_404(ClassOffering, pk=request.POST.get('parent'), term=request.term)
        try:
            parent = services.combine(o, parent)
            messages.success(request, f'{o.own_label} now attends {parent.course.code} {parent.section_label} (one class, one load).')
        except ValueError as exc:
            messages.error(request, str(exc))
    elif action == 'uncombine':
        o.combined_into = None
        o.save(update_fields=['combined_into'])
        messages.success(request, f'{o} is a separate class again. Schedule its meetings.')
    elif action == 'hours':
        for f in ('lec_hours', 'lab_hours', 'lec_units', 'lab_units'):
            if request.POST.get(f) not in (None, ''):
                setattr(o, f, request.POST[f])
        o.preferred_room_id = request.POST.get('preferred_room') or None
        o.save()
        messages.success(request, 'Class updated.')
    elif action == 'request':
        from academics.models import College
        c = get_object_or_404(College.objects.exclude(pk=request.program.college_id), pk=request.POST.get('college'))
        if o.is_combined_child:
            messages.error(request, 'This class attends another class; request the instructor there.')
            return back(request, 'loading')
        with transaction.atomic():
            o.request_college, o.instructor = c, None
            o.save(update_fields=['request_college', 'instructor'])
            o.combined.update(instructor=None)
        messages.success(request, f'Asked {c.code} for an instructor for {o.course.code} {o.section_label}. '
                                  f'{c.code} program chairs see it under Requests; you still set its time and room.')
    elif action == 'unrequest':
        if not o.request_college_id:
            messages.error(request, 'This request comes from the subject in the Curriculum; change it there.')
        elif o.instructor_id and o.instructor.home_program.college_id != request.program.college_id:
            messages.error(request, f'{o.instructor.home_program.code} already assigned {o.instructor.full_name}. '
                                    f'Ask them to release it first.')
        else:
            o.request_college = None
            o.save(update_fields=['request_college'])
            messages.success(request, f'Request cancelled. Assign {o.course.code} {o.section_label} from your own faculty.')
    elif action == 'assign':
        if o.requested_college:
            messages.error(request, f'{o.course.code} is requested from {o.requested_college.code}; '
                                    f'a {o.requested_college.code} chair assigns its instructor.')
            return back(request, 'loading')
        f = get_object_or_404(Faculty, pk=request.POST.get('instructor'), is_active=True,
                              home_program__college=request.program.college)
        o.instructor = f
        o.save(update_fields=['instructor'])
        o.combined.update(instructor=f)
        messages.success(request, f'{f.full_name} now teaches {o}.')
    return back(request)


# --------------------------------------------------------------------------- schedule board

@scoped
def schedule(request):
    program, term = request.program, request.term
    view = request.GET.get('view', 'section')
    sections = list(services.sections_for(program, term))
    faculty = list(services.faculty_for(program, term))
    rooms = services.rooms_for(program)
    target, meetings = None, []
    all_meetings = meetings_qs(term)
    if view == 'faculty':
        target = next((f for f in faculty if str(f.pk) == request.GET.get('id')), faculty[0] if faculty else None)
        if target:
            meetings = all_meetings.filter(offering__instructor=target)
    elif view == 'room':
        target = next((r for r in rooms if str(r.pk) == request.GET.get('id')), rooms[0] if rooms else None)
        if target:
            meetings = all_meetings.filter(room=target)
    else:
        view = 'section'
        target = next((s for s in sections if str(s.pk) == request.GET.get('id')), sections[0] if sections else None)
        if target:
            meetings = services.section_meetings(target)
    meetings = list(meetings)
    for m in meetings:
        m.mine = m.offering.section.program_id == program.pk
    items = gridmod.meeting_items(meetings, view, services.block_text, editable=request.can_edit,
                                  visible=services.visible_program_ids(request.user))
    # A waiting "Suggest schedule" result is drawn on the grid as faded blocks the chair can accept one by one.
    ghosts, moving, n_suggested = [], set(), 0
    if request.can_edit:
        from . import proposal
        waiting = proposal.load(request)
        if waiting:
            ghosts, moving, n_suggested = proposal.preview(waiting, view, target)
    for it, m in zip(items, meetings):
        it['editable'] = request.can_edit and m.mine
        it['foreign'] = not m.mine
        it['moving'] = m.pk in moving
    offerings = list(program_offerings(program, term).prefetch_related('meetings'))
    pending = [o for o in offerings if not o.is_combined_child and o.scheduled_minutes() < o.required_minutes]
    for o in pending:
        o.remaining = o.required_minutes - o.scheduled_minutes()
        o.drop_minutes = min(o.remaining, 180 if o.is_lab else 90)
    if view == 'section' and target:
        relevant = [o for o in offerings if o.section_id == target.pk]
    elif view == 'faculty' and target:
        relevant = [o for o in offerings if o.instructor_id == target.pk]
    else:
        relevant = offerings
    last_run = SolverRun.objects.filter(program=program, term=term).first()
    return render(request, 'app/schedule.html', {
        'view': view, 'target': target, 'sections': sections, 'faculty': faculty, 'rooms': rooms,
        'grid': gridmod.build(items + ghosts), 'pending': pending, 'relevant': relevant,
        'n_suggested': n_suggested, 'n_ghosts': len(ghosts),
        'meeting_form': MeetingForm(offerings=program_offerings(program, term)),
        'last_run': last_run, 'conflicts': services.term_conflicts(term, program),
        'time_choices': timegrid.time_choices(), 'days': timegrid.DAY_CHOICES,
        'meetings_json': {m.pk: {'offering': m.offering_id, 'day': m.day, 'start': m.start, 'end': m.end,
                                 'room': m.room_id, 'locked': m.locked, 'note': m.note,
                                 'label': str(m.offering)} for m in meetings if m.mine},
    })


def _meeting_payload(request, program, term, instance=None):
    form = MeetingForm(request.POST, offerings=program_offerings(program, term))
    if not form.is_valid():
        return None, {'ok': False, 'errors': [f'{k}: {", ".join(v)}' for k, v in form.errors.items()]}
    d = form.cleaned_data
    o, room = d['offering'], d['room']
    errors = services.meeting_conflicts(o, d['day'], d['start'], d['end'], room, exclude_id=instance.pk if instance else None)
    warnings = services.policy_warnings(o, d['day'], d['start'], d['end'], room)
    return d, {'ok': not errors and (not warnings or d['override']), 'errors': errors, 'warnings': warnings}


@scoped
@editor_only
@require_POST
def meeting_check(request):
    instance = Meeting.objects.filter(pk=request.POST.get('meeting_id') or 0, offering__section__program=request.program).first()
    _, result = _meeting_payload(request, request.program, request.term, instance)
    return JsonResponse(result)


@scoped
@editor_only
@require_POST
def meeting_save(request):
    instance = None
    if request.POST.get('meeting_id'):
        instance = get_object_or_404(Meeting, pk=request.POST['meeting_id'], offering__section__program=request.program)
    d, result = _meeting_payload(request, request.program, request.term, instance)
    if not result['ok']:
        for e in result['errors']:
            messages.error(request, e)
        for w in result.get('warnings', []):
            messages.warning(request, w + ' Tick "Save anyway" to override.')
        return back(request, 'schedule')
    m = instance or Meeting()
    m.offering, m.day, m.start, m.end, m.room, m.locked = d['offering'], d['day'], d['start'], d['end'], d['room'], d['locked']
    m.note = 'Placed manually by the program chair.'
    m.save()
    messages.success(request, f'{m} saved.')
    return back(request, 'schedule')


@scoped
@editor_only
@require_POST
def meeting_action(request, pk):
    m = get_object_or_404(Meeting, pk=pk, offering__section__program=request.program, offering__term=request.term)
    action = request.POST.get('action')
    if action == 'delete':
        m.delete()
        messages.success(request, 'Block removed.')
    elif action == 'lock':
        m.locked = not m.locked
        m.save(update_fields=['locked'])
    return back(request, 'schedule')


@scoped
@editor_only
@require_POST
def bulk_lock(request):
    lock = request.POST.get('lock') == '1'
    n = Meeting.objects.filter(offering__section__program=request.program, offering__term=request.term).update(locked=lock)
    messages.success(request, f'{n} block(s) {"locked" if lock else "unlocked"}.')
    return back(request, 'schedule')


@scoped
@editor_only
@require_POST
def auto_schedule(request):
    seconds = min(max(int(request.POST.get('seconds', 20) or 20), 5), 120)
    run = solver.run(request.program, request.term, request.user, time_limit=seconds)
    if run.unplaced:
        messages.warning(request, f'Auto-schedule placed {run.placed} meeting(s); {run.unplaced} could not be placed — see Issues.')
    else:
        messages.success(request, f'Auto-schedule placed all {run.placed} meeting(s) with no conflicts ({run.seconds}s).')
    return back(request, 'schedule')


@scoped
@editor_only
@require_POST
def suggest_schedule(request):
    """Ask the scheduler for a suggestion only; the chair reviews it before anything changes."""
    from . import proposal
    seconds = min(max(int(request.POST.get('seconds', 25) or 25), 5), 120)
    data = proposal.make(request, seconds)
    if not data['placed'] and not data['unplaced']:
        messages.info(request, 'Every class is locked or already complete; there is nothing to suggest.')
        proposal.discard(request)
        return back(request, 'schedule')
    n = len(proposal.changed_ids(data))
    if not n:
        proposal.discard(request)
        messages.success(request, 'The suggestion matches your current timetable; nothing would change.')
    else:
        messages.info(request, f'Suggestion ready: {n} class(es) would change. The faded blocks show where the '
                               f'scheduler would put them. Click one to accept it, or accept all.')
    return back(request, 'schedule')


@scoped
@editor_only
def suggest_review(request):
    from . import proposal
    data = proposal.load(request)
    if not data:
        messages.info(request, 'No suggestion waiting. Click "Suggest schedule" on the Class Program page.')
        return redirect('schedule')
    if request.method == 'POST':
        done = request.POST.get('next') or ''
        if not done.startswith('/') or done.startswith('//'):
            done = 'schedule'   # only pages of this site
        if request.POST.get('action') == 'discard':
            proposal.discard(request)
            messages.success(request, 'Suggestion discarded. Your timetable was not changed.')
            return redirect(done)
        if request.POST.get('action') == 'apply_all':
            ids = proposal.changed_ids(data)
        else:
            ids = [int(v) for v in request.POST.getlist('offering') if v.isdigit()]
        if not ids:
            messages.error(request, 'Tick at least one class to accept.')
            return redirect('suggest_review')
        n, placed, skipped = proposal.apply(request, data, ids)
        proposal.forget(request, data, ids)
        messages.success(request, f'Accepted the suggestion for {n} class(es): {placed} block(s) placed.')
        for line in skipped[:8]:
            messages.warning(request, f'Skipped (timetable changed since the suggestion) — {line}')
        return redirect(done)
    rows, summary = proposal.review(request, data)
    return render(request, 'app/suggest_review.html', {
        'data': data, 'rows': rows, 'summary': summary,
        'n_changed': sum(1 for r in rows if not r['same'] and r['has_new']),
    })


@scoped
def issues(request):
    program, term = request.program, request.term
    from . import suggest
    offerings = list(program_offerings(program, term).select_related('combined_into')
                     .prefetch_related('meetings', 'combined__section', 'combined_into__meetings'))
    conflicts = services.term_conflicts(term, program)
    unassigned = [o for o in offerings if not o.instructor_id and not o.is_combined_child and not o.requested_college]
    waiting = [o for o in offerings if not o.instructor_id and not o.is_combined_child and o.requested_college]
    unscheduled = [o for o in offerings if not o.is_combined_child and o.scheduled_minutes() < o.required_minutes]
    if request.can_edit:
        suggest.for_issues(program, term, conflicts, unassigned, unscheduled)
    return render(request, 'app/issues.html', {
        'conflicts': conflicts, 'unassigned': unassigned, 'unscheduled': unscheduled, 'waiting': waiting,
        'runs': SolverRun.objects.filter(program=program, term=term)[:5],
    })


# --------------------------------------------------------------------------- requests between colleges

@scoped
def requests_inbox(request):
    """Classes other colleges need an instructor for (e.g. GE subjects asked of CAS).
    Every chair of the college sees them; the first to accept assigns one of their own faculty."""
    from . import suggest
    user, term = request.user, request.term
    college = user.college if (user.is_chair or user.is_dean) else None
    if user.is_system_admin:
        from academics.models import College
        college = College.objects.filter(code__iexact=request.GET.get('college', '')).first() or college
    if not college:
        messages.info(request, 'Requests go to program chairs of the college that provides the instructor.')
        return redirect('dashboard')
    mine = user.program if user.is_chair else None
    can_accept = bool(mine and user.is_active)

    if request.method == 'POST':
        if not can_accept:
            messages.error(request, 'Only a program chair of this college can accept requests.')
            return redirect('requests_inbox')
        o = get_object_or_404(services.incoming_requests(college, term), pk=request.POST.get('offering'))
        action = request.POST.get('action')
        if action == 'accept':
            if o.instructor_id and o.instructor.home_program_id != mine.pk:
                messages.error(request, f'{o.instructor.home_program.code} already accepted this request.')
                return redirect('requests_inbox')
            f = get_object_or_404(Faculty, pk=request.POST.get('instructor'), home_program=mine, is_active=True)
            snap = suggest.Snapshot(term, mine)
            busy = [m for m in o.meetings.all() if snap._busy_instructor(f.pk, m)]
            if busy:
                m = busy[0]
                messages.error(request, f'{f.full_name} is not free on {timegrid.DAYS[m.day]} '
                                        f'{timegrid.fmt_range(m.start, m.end)}. Pick someone who is free at its time.')
                return redirect('requests_inbox')
            cat = request.POST.get('category')
            o.instructor = f
            o.category = cat if cat in dict(ClassOffering.CATEGORY_CHOICES) else o.category
            with transaction.atomic():
                o.save(update_fields=['instructor', 'category'])
                o.combined.update(instructor=f, category=o.category)
                # Keep its time fixed so the other college's Auto-schedule does not move it under our teacher.
                Meeting.objects.filter(offering=o).update(locked=True)
            messages.success(request, f'{f.full_name} now teaches {o.course.code} {o.section_label} '
                                      f'({o.section.program.code}). Its schedule is locked.')
        elif action == 'release':
            if not o.instructor_id or o.instructor.home_program_id != mine.pk:
                messages.error(request, 'You can only release requests your program accepted.')
            else:
                with transaction.atomic():
                    o.instructor = None
                    o.save(update_fields=['instructor'])
                    o.combined.update(instructor=None)
                messages.success(request, f'{o.course.code} {o.section_label} is back in the waiting list.')
        return redirect('requests_inbox')

    items = list(services.incoming_requests(college, term))
    pending = [o for o in items if not o.instructor_id]
    accepted_mine = [o for o in items if o.instructor_id and mine and o.instructor.home_program_id == mine.pk]
    accepted_other = [o for o in items if o.instructor_id and o not in accepted_mine]
    if can_accept and pending:
        snap = suggest.Snapshot(term, mine)
        cache = {}
        faculty = sorted(Faculty.objects.filter(home_program=mine, is_active=True), key=lambda f: f.sort_key)
        for o in pending:
            o.candidates = snap.free_faculty(o, faculty, cache)
    return render(request, 'app/requests.html', {
        'college': college, 'pending': pending, 'accepted_mine': accepted_mine, 'accepted_other': accepted_other,
        'can_accept': can_accept, 'mine': mine, 'categories': ClassOffering.CATEGORY_CHOICES,
    })


# --------------------------------------------------------------------------- rooms

@scoped
def room_list(request):
    rooms = Room.objects.select_related('building__college', 'in_charge').annotate(
        used=Count('meetings', filter=Q(meetings__offering__term=request.term)))
    form = RoomForm() if request.can_manage else None
    bform = BuildingForm() if request.can_manage else None
    if request.method == 'POST' and request.can_manage:
        if request.POST.get('action') == 'building':
            bform = BuildingForm(request.POST)
            if bform.is_valid():
                bform.save()
                messages.success(request, 'Building added.')
                return redirect('room_list')
        else:
            form = RoomForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, 'Room added.')
                return redirect('room_list')
    from django.db.models import F, Sum
    used = dict(Meeting.objects.filter(offering__term=request.term, room__isnull=False).values('room_id')
                .annotate(m=Sum(F('end') - F('start'))).values_list('room_id', 'm'))
    week = (timegrid.DAY_END - timegrid.DAY_START - 90) * 6
    rows = []
    for r in rooms:
        minutes = used.get(r.pk) or 0
        rows.append({'r': r, 'hours': round(minutes / 60, 1), 'pct': min(round(minutes / week * 100), 100) if week else 0})
    # Group by the building's college; inside, each program's priority rooms, then the college's shared rooms.
    from academics.models import College
    mine = request.program.college_id if request.program else None
    groups = []
    for c in sorted(College.objects.all(), key=lambda c: (c.pk != mine, c.code)):
        crow = [x for x in rows if x['r'].owner_college_id == c.pk]
        if not crow:
            continue
        subs = {}
        for x in crow:
            key = x['r'].in_charge.code if x['r'].in_charge_id else ''
            subs.setdefault(key, []).append(x)
        parts = [{'title': f'{k} priority rooms', 'program': k, 'rows': v} for k, v in sorted(subs.items()) if k]
        if '' in subs:
            parts.append({'title': f'Shared by all {c.code} programs', 'program': '', 'rows': subs['']})
        groups.append({'college': c, 'parts': parts, 'n': len(crow), 'hours': sum(x['hours'] for x in crow)})
    loose = [x for x in rows if not x['r'].owner_college_id]
    if loose:
        groups.append({'college': None, 'parts': [{'title': 'Rooms not linked to a college', 'program': '', 'rows': loose}],
                       'n': len(loose), 'hours': sum(x['hours'] for x in loose)})
    return render(request, 'app/room_list.html', {'groups': groups, 'form': form, 'bform': bform,
                                                  'buildings': Building.objects.select_related('college')})


@scoped
def room_edit(request, pk):
    r = get_object_or_404(Room, pk=pk)
    if not request.can_manage:
        return HttpResponseForbidden()
    form = RoomForm(request.POST or None, instance=r)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Room saved.')
        return redirect('room_util', pk=r.pk)
    return render(request, 'app/form_page.html', {'form': form, 'title': f'Edit {r.code}', 'cancel': reverse('room_util', args=[r.pk])})


@scoped
def room_util(request, pk):
    r = get_object_or_404(Room.objects.select_related('building__college', 'in_charge'), pk=pk)
    meetings = list(meetings_qs(request.term).filter(room=r))
    items = gridmod.meeting_items(meetings, 'room', services.block_text, visible=services.visible_program_ids(request.user))
    by_program = {}
    for m in meetings:
        code = m.offering.section.program.code
        by_program[code] = by_program.get(code, 0) + m.minutes / 60
    return render(request, 'app/room_util.html', {
        'r': r, 'grid': gridmod.build(items), 'hours': round(sum(m.minutes for m in meetings) / 60, 1),
        'by_program': sorted(by_program.items(), key=lambda kv: -kv[1]),
        'rooms': Room.objects.filter(is_active=True),
    })


# --------------------------------------------------------------------------- exports

def _export_ctx(request):
    term = request.term
    chair_cache = {}

    def chair_for(faculty):
        p = faculty.home_program
        if p.pk not in chair_cache:
            chair_cache[p.pk] = p.chair
        return chair_cache[p.pk]

    def room_meetings(room):
        return list(meetings_qs(term).filter(room=room))

    return {'chair_for': chair_for, 'section_offerings': _section_offerings, 'room_meetings': room_meetings,
            'section_meetings': lambda s: list(services.section_meetings(s)),
            'default_college': request.program.college}


@scoped
def export(request, kind, pk=None):
    term, program = request.term, request.program
    fmt = request.GET.get('fmt', 'xlsx')
    if kind == 'faculty':
        items = [get_object_or_404(Faculty, pk=pk)] if pk else [f for f in services.faculty_for(program, term)
                                                                 if ClassOffering.objects.filter(term=term, instructor=f).exists()]
        name = f'Faculty Load - {items[0].short_name or items[0].full_name}' if pk else f'Faculty Load - {program.code}'
    elif kind == 'section':
        items = [get_object_or_404(Section, pk=pk)] if pk else list(services.sections_for(program, term))
        name = f'Class Program - {items[0].code}' if pk else f'Class Program - {program.code}'
    elif kind == 'room':
        if pk:
            items = [get_object_or_404(Room, pk=pk)]
        else:
            used = Meeting.objects.filter(offering__term=term, offering__section__program=program).values_list('room_id', flat=True)
            items = list(Room.objects.filter(pk__in=set(used)))
        name = f'Room Utilization - {items[0].code}' if pk else f'Room Utilization - {program.code}'
    else:
        return HttpResponse(status=404)
    data = build_workbook(kind, items, term, _export_ctx(request))
    filename = f'{name} - {term.short_label}'.replace('/', '-')
    if fmt == 'pdf':
        try:
            data = xlsx_to_pdf(data)
        except PdfUnavailable as exc:
            messages.error(request, f'PDF export needs Microsoft Excel or LibreOffice on the server ({exc}). Excel export still works.')
            return back(request)
        resp = HttpResponse(data, content_type='application/pdf')
        resp['Content-Disposition'] = f'attachment; filename="{filename}.pdf"'
        return resp
    resp = HttpResponse(data, content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    resp['Content-Disposition'] = f'attachment; filename="{filename}.xlsx"'
    return resp


@scoped
def exports(request):
    program, term = request.program, request.term
    used_rooms = set(Meeting.objects.filter(offering__term=term, offering__section__program=program).values_list('room_id', flat=True))
    return render(request, 'app/exports.html', {
        'faculty': [f for f in services.faculty_for(program, term)],
        'sections': services.sections_for(program, term),
        'rooms': Room.objects.filter(pk__in=used_rooms),
    })


# --------------------------------------------------------------------------- bulk upload (any program)

@scoped
def data_template(request, kind):
    from . import importing
    if kind not in importing.KINDS:
        return HttpResponseForbidden()
    data = importing.template(kind, request.program)
    resp = HttpResponse(data, content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    resp['Content-Disposition'] = f'attachment; filename="{request.program.code}-{kind}-template.xlsx"'
    return resp


@scoped
@require_POST
def data_import(request, kind):
    from . import importing
    target = 'course_list' if kind == 'courses' else 'faculty_list'
    if kind not in importing.IMPORTERS or not request.can_manage:
        messages.error(request, 'Only the program chair can upload.')
        return redirect(target)
    f = request.FILES.get('file')
    if not f or not f.name.lower().endswith(('.xlsx', '.xlsm')):
        messages.error(request, 'Choose an Excel file (.xlsx). Download the template first if you need one.')
        return redirect(target)
    try:
        res = importing.IMPORTERS[kind](f, request.program)
    except Exception as e:  # unreadable workbook or missing headers
        messages.error(request, f'Could not read the file: {e}')
        return redirect(target)
    (messages.success if not res.errors else messages.warning)(request, f'Upload finished: {res}.')
    for err in res.errors[:8]:
        messages.warning(request, err)
    if len(res.errors) > 8:
        messages.warning(request, f'...and {len(res.errors) - 8} more row(s) skipped.')
    return redirect(target)


# --------------------------------------------------------------------------- guided tour

@login_required
@require_POST
def tutorial_done(request):
    if not request.user.tutorial_seen:
        request.user.tutorial_seen = True
        request.user.save(update_fields=['tutorial_seen'])
    return JsonResponse({'ok': True})


# --------------------------------------------------------------------------- administration: programs & accounts

def admin_only(view):
    @login_required
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_system_admin:
            return HttpResponseForbidden('Only the system administrator can manage programs and accounts.')
        return view(request, *args, **kwargs)
    return wrapper


@admin_only
def manage(request):
    from academics.models import College
    from accounts.models import User
    from .forms import AccountForm, CollegeForm, ProgramForm
    program_form, college_form, account_form = ProgramForm(prefix='p'), CollegeForm(prefix='c'), AccountForm(prefix='a')
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'program':
            program_form = ProgramForm(request.POST, prefix='p')
            if program_form.is_valid():
                p = program_form.save()
                messages.success(request, f'Program {p.code} added. Now create its chair account below.')
                return redirect(reverse('manage') + f'?chair_for={p.pk}#accounts')
        elif action == 'college':
            college_form = CollegeForm(request.POST, prefix='c')
            if college_form.is_valid():
                c = college_form.save()
                messages.success(request, f'College {c.code} added.')
                return redirect('manage')
        elif action == 'account':
            account_form = AccountForm(request.POST, prefix='a')
            if account_form.is_valid():
                u = account_form.save()
                if account_form.created_program:
                    p = account_form.created_program
                    messages.success(request, f'Program {p.code} ({p.name}) added under {p.college.code}.')
                messages.success(request, f'Account "{u.username}" created for {u.display_name}. '
                                          'They will see the guided tour on first sign-in.')
                return redirect(reverse('manage') + '#accounts')
    elif request.GET.get('chair_for'):
        p = Program.objects.filter(pk=request.GET['chair_for']).first()
        if p:
            account_form = AccountForm(prefix='a', initial={'role': User.Role.CHAIR, 'program': p.pk, 'is_active': True})
    elif request.GET.get('dean_for'):
        c = College.objects.filter(pk=request.GET['dean_for']).first()
        if c:
            account_form = AccountForm(prefix='a', initial={'role': User.Role.DEAN, 'college': c.pk, 'is_active': True})
    elif request.GET.get('college'):
        c = College.objects.filter(pk=request.GET['college']).first()
        if c:
            program_form = ProgramForm(prefix='p', initial={'college': c.pk})
    colleges = College.objects.prefetch_related(
        Prefetch('programs', queryset=Program.objects.filter(is_faculty_group=False).annotate(
            n_courses=Count('courses', distinct=True), n_faculty=Count('faculty', distinct=True))),
        Prefetch('programs', to_attr='faculty_groups', queryset=Program.objects.filter(is_faculty_group=True).annotate(
            n_faculty=Count('faculty', distinct=True))))
    users = User.objects.select_related('program', 'college').order_by('role', 'college__code', 'program__code', 'username')
    # Program search data: programs already in the system, plus suggestions that are not added yet.
    from academics import catalog
    existing = list(Program.objects.select_related('college').annotate(has_chair=Count(
        'chairs', filter=Q(chairs__role=User.Role.CHAIR, chairs__is_active=True))))
    taken = {p.code.upper() for p in existing}
    program_search = {
        'existing': [{'id': p.pk, 'code': p.code, 'name': p.name, 'college': p.college.code,
                      'college_id': p.college_id, 'prefix': p.prefix, 'has_chair': bool(p.has_chair)} for p in existing],
        'suggested': [s for s in catalog.suggestions({c.code: c for c in College.objects.all()})
                      if s['code'].upper() not in taken],
    }
    return render(request, 'app/manage.html', {
        'colleges': colleges, 'users': users, 'program_form': program_form, 'college_form': college_form,
        'account_form': account_form, 'program_search': program_search,
    })


@admin_only
def program_edit(request, pk):
    from .forms import ProgramForm
    p = get_object_or_404(Program, pk=pk)
    if request.method == 'POST' and request.POST.get('action') == 'delete':
        if p.courses.exists() or p.faculty.exists() or Section.objects.filter(program=p).exists():
            messages.error(request, f'{p.code} has courses, faculty or sections and cannot be deleted.')
        else:
            p.delete()
            messages.success(request, 'Program deleted.')
            return redirect('manage')
    form = ProgramForm(request.POST or None, instance=p)
    if request.method == 'POST' and request.POST.get('action') != 'delete' and form.is_valid():
        form.save()
        messages.success(request, f'{p.code} saved.')
        return redirect('manage')
    return render(request, 'app/form_page.html', {'form': form, 'title': f'Edit program {p.code}',
                                                  'cancel': reverse('manage'), 'delete': True})


@admin_only
def account_edit(request, pk):
    from accounts.models import User
    from .forms import AccountForm
    u = get_object_or_404(User, pk=pk)
    if request.method == 'POST' and request.POST.get('action') == 'tour':
        u.tutorial_seen = False
        u.save(update_fields=['tutorial_seen'])
        messages.success(request, f'{u.display_name} will see the guided tour on next page load.')
        return redirect('manage')
    if request.method == 'POST' and request.POST.get('action') == 'password':
        pw, pw2 = request.POST.get('password', ''), request.POST.get('password2', '')
        if len(pw) < 8:
            messages.error(request, f'Password for {u.username} not changed: use at least 8 characters.')
        elif pw != pw2:
            messages.error(request, f'Password for {u.username} not changed: the two passwords do not match.')
        else:
            u.set_password(pw)
            u.save(update_fields=['password'])
            if u.pk == request.user.pk:
                from django.contrib.auth import update_session_auth_hash
                update_session_auth_hash(request, u)  # stay signed in after changing your own password
            messages.success(request, f'New password set for {u.display_name} ({u.username}). Give it to them privately.')
        return redirect(reverse('manage') + '#accounts')
    form = AccountForm(request.POST or None, instance=u)
    if request.method == 'POST' and form.is_valid():
        if u.pk == request.user.pk and (not form.cleaned_data.get('is_active') or form.cleaned_data.get('role') != u.role):
            messages.error(request, 'You cannot deactivate or change the role of your own account.')
        else:
            form.save()
            messages.success(request, f'Account "{u.username}" saved.')
            return redirect(reverse('manage') + '#accounts')
    return render(request, 'app/form_page.html', {'form': form, 'title': f'Edit account {u.username}',
                                                  'cancel': reverse('manage')})


# --------------------------------------------------------------------------- directory: colleges -> programs -> details

@scoped
def college_detail(request, code):
    from academics.models import College
    college = get_object_or_404(College, code__iexact=code)
    if not (request.user.is_system_admin or (request.user.is_dean and request.user.college_id == college.pk)):
        return HttpResponseForbidden('You can only view your own college.')
    overview = next(c for c in services.college_overview(request.term) if c['college'].pk == college.pk)
    mine = set(services.viewable_programs(request.user).values_list('pk', flat=True))
    for card in overview['programs']:
        card['mine'] = card['program'].pk in mine
    return render(request, 'app/college_detail.html', {
        'c': overview, 'colleges': services.college_overview(request.term) if request.user.is_system_admin else None})


@scoped
def program_detail(request, pk):
    p = get_object_or_404(services.viewable_programs(request.user), pk=pk)
    term = request.term
    card = services.program_card(p, term)
    can_open = True
    sections = (Section.objects.filter(program=p, term=term).select_related('adviser')
                .annotate(n=Count('offerings', distinct=True),
                          assigned=Count('offerings', filter=Q(offerings__instructor__isnull=False), distinct=True)))
    faculty = Faculty.objects.filter(home_program=p, is_active=True)
    summary = services.faculty_summary(term, faculty)
    courses = list(p.courses.all().order_by('year_level', 'semester', 'code'))
    curriculum = {}
    for c in courses:
        curriculum.setdefault((c.year_level, c.get_semester_display()), []).append(c)
    curriculum = [{'year': y, 'sem': s, 'courses': cs, 'units': sum(c.units for c in cs)}
                  for (y, s), cs in curriculum.items()]
    rooms = Room.objects.filter(in_charge=p, is_active=True)
    return render(request, 'app/program_detail.html', {
        'p': p, 'card': card, 'can_open': can_open, 'sections': sections,
        'faculty_rows': [{'f': f, 's': summary[f.pk]} for f in faculty], 'curriculum': curriculum,
        'n_courses': len(courses), 'conflicts': len(services.term_conflicts(term, p)) if card['started'] else 0,
        'rooms': rooms, 'dean': p.college.dean, 'teachers': services.course_instructors(p, term),
    })
