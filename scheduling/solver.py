"""Auto-scheduler: places every class of a program into a day, time and room with zero conflicts.

Uses Google OR-Tools CP-SAT (open source constraint solver).

Hard rules (never broken)
  * no instructor, section (lab groups aware) or room double-booking — across ALL programs
  * noon break and 5:00 PM break are kept free; school hours 7:00 AM – 8:30 PM
  * regular load inside official hours (before 5 PM); extra load / service credit after the 5 PM break
  * labs only in laboratories; room capacity fits the section when both are known
  * instructor unavailable blocks; locked blocks stay where they are
  * one meeting of a class per day

Preferences (scored)
  * place labs first (labs are scarce)
  * rooms in the program's own college building first (e.g. EB for College of Engineering)
  * same room for all meetings of a class
  * avoid Saturday and 7:00 AM starts; keep days compact
"""
import time
from collections import defaultdict
from dataclasses import dataclass, field

from django.db import transaction
from ortools.sat.python import cp_model

from academics.models import Room

from . import timegrid
from .models import ClassOffering, FacultyBlock, Meeting, SolverRun

PLACE_WEIGHT = 1000
LAB_BONUS = 300
SATURDAY_COST = 40
EARLY_COST = 4
LATE_COST_PER_HOUR = 1
FOREIGN_BUILDING_COST = 12
NO_BUILDING_COST = 3
ROOM_SPREAD_COST = 6
PREFERRED_ROOM_BONUS = 5
OWN_PRIORITY_BONUS = 8      # the program's own priority rooms (Room In-Charge = this program)
OTHER_PRIORITY_COST = 10    # another program's priority room: usable when free, but avoided


@dataclass
class Session:
    idx: int
    offering: ClassOffering
    minutes: int
    is_lab: bool
    candidates: list = field(default_factory=list)  # (day, start, room_or_None)
    blocked: dict = field(default_factory=lambda: defaultdict(int))
    windows: int = 0


class Busy:
    """Fixed occupancy that the run must work around."""

    def __init__(self):
        self.intervals = defaultdict(list)  # key -> [(day, start, end)]

    def add(self, key, day, start, end):
        self.intervals[key].append((day, start, end))

    def free(self, key, day, start, end):
        return not any(d == day and s < end and start < e for d, s, e in self.intervals.get(key, ()))


def _sessions_for(offering, locked_meetings):
    lec = timegrid.split_sessions(offering.lec_hours, is_lab=False)
    lab = timegrid.split_sessions(offering.lab_hours, is_lab=True)
    pool = [(m, False) for m in lec] + [(m, True) for m in lab]
    for lm in locked_meetings:
        for i, (minutes, _) in enumerate(pool):
            if minutes == lm.minutes:
                pool.pop(i)
                break
        else:
            # Locked block with an unusual length: take its minutes off the largest remaining session.
            if pool:
                pool.sort(key=lambda p: -p[0])
                minutes, is_lab = pool[0]
                left = minutes - lm.minutes
                pool[0] = (left, is_lab)
                pool = [p for p in pool if p[0] > 0]
    return pool


def _windows(category, day, minutes):
    """Allowed start times for a meeting of this length on this day."""
    regular = category == ClassOffering.REGULAR
    if day == timegrid.SATURDAY:
        # Saturday is outside the weekday official hours, so extra load may use the whole day.
        lo, hi = timegrid.DAY_START, (timegrid.REGULAR_END if regular else timegrid.DAY_END)
    elif regular:
        lo, hi = timegrid.DAY_START, timegrid.REGULAR_END
    else:
        lo, hi = timegrid.EVENING_START, timegrid.DAY_END
    starts = []
    for t in range(lo, hi - minutes + 1, timegrid.SLOT):
        if not timegrid.in_fixed_band(t, t + minutes):
            starts.append(t)
    return starts


LECTURE_SHORTLIST = 7
LAB_SHORTLIST = 10


def _shortlist(offering, pool, is_lab, previous_rooms):
    """Best rooms for a class, so the solver weighs a handful of sensible rooms instead of every room on campus.
    Order: preferred / previously used, this program's priority rooms, shared rooms of its own college,
    other programs' priority rooms in its college, then the rest."""
    program = offering.section.program

    def rank(r):
        return (
            0 if (r.pk == offering.preferred_room_id or r.pk in previous_rooms) else 1,
            0 if r.in_charge_id == program.pk else (2 if r.in_charge_id else 1),
            0 if r.owner_college_id == program.college_id else (1 if r.owner_college_id is None else 2),
            r.code,
        )
    ranked = sorted(pool, key=rank)
    return ranked[:LAB_SHORTLIST if is_lab else LECTURE_SHORTLIST]


def _explain(session, day, start, room, home_room_free):
    o = session.offering
    when = f'{timegrid.DAYS[day]} {timegrid.fmt(start, True)}–{timegrid.fmt(start + session.minutes, True)}'
    parts = [f'{o.course.code} {o.section_label} placed {when}']
    parts.append('in ' + room.code if room else 'with no room needed')
    reasons = ['instructor, section and room were free']
    if room and session.is_lab:
        reasons.append('room is a laboratory')
    if o.category != ClassOffering.REGULAR:
        reasons.append(f'{o.get_category_display().lower()} goes after 5:00 PM')
    if room and room.owner_college_id and room.owner_college_id != o.section.program.college_id:
        reasons.append('no free room in the home building at this time' if not home_room_free else 'kept the same room as its other meetings')
    if day == timegrid.SATURDAY:
        reasons.append('no weekday slot fit')
    return f'{parts[0]} {parts[1]} — ' + '; '.join(reasons) + '.'


def _unplaced_reason(session, rooms_of_type):
    o = session.offering
    label = f'{o.course.code} {o.section_label} ({session.minutes // 60}h{session.minutes % 60:02d}m {"lab" if session.is_lab else "lecture"})'.replace('h00m', 'h')
    if o.course.needs_room and not rooms_of_type:
        kind = 'laboratory' if session.is_lab else 'lecture room'
        return f'{label} could not be placed: no {kind} is registered or large enough for this section.'
    if not session.candidates:
        b = session.blocked
        causes = []
        if b['instructor'] >= session.windows and session.windows:
            who = o.instructor.block_name if o.instructor_id else 'the instructor'
            causes.append(f'{who} is busy or unavailable at every allowed time')
        elif b['instructor']:
            causes.append(f'instructor busy in {b["instructor"]} of {session.windows} time windows')
        if b['section']:
            causes.append(f'section busy in {b["section"]} windows')
        if b['rooms']:
            kind = 'laboratories' if session.is_lab else 'lecture rooms'
            causes.append(f'all {kind} occupied in {b["rooms"]} windows')
        if b['sameday']:
            causes.append('remaining days already hold a meeting of this class')
        if not session.windows:
            causes.append('no time window of this length exists in the allowed hours')
        return f'{label} could not be placed: ' + '; '.join(causes or ['no valid time']) + '.'
    return (f'{label} could not be placed: every valid slot was taken by other classes in this run. '
            f'Try adding a room, unlocking blocks, or splitting the class.')


def run(program, term, user=None, time_limit=30, apply=True):
    """Schedule every unlocked class of the program. apply=False only proposes: nothing is saved and a dict
    {'status', 'placements', 'issues', 'placed', 'unplaced', 'seconds', 'scope'} comes back for the chair to review."""
    t0 = time.time()
    offerings = list(ClassOffering.objects.filter(term=term, section__program=program, combined_into__isnull=True)
                     .select_related('course', 'section__program__college', 'instructor', 'preferred_room')
                     .prefetch_related('combined__section'))
    scope_ids = {o.pk for o in offerings}
    all_term = list(Meeting.objects.filter(offering__term=term)
                    .select_related('offering__section', 'room').prefetch_related('offering__combined'))
    locked = defaultdict(list)
    previous = defaultdict(list)  # current unlocked placements, used as a starting hint
    busy = Busy()
    for m in all_term:
        o = m.offering
        if o.pk in scope_ids and not m.locked:
            previous[o.pk].append((m.day, m.start, m.minutes, m.room_id))
            continue  # will be rescheduled
        if o.pk in scope_ids:
            locked[o.pk].append(m)
        if o.instructor_id:
            busy.add(('i', o.instructor_id), m.day, m.start, m.end)
        if m.room_id:
            busy.add(('r', m.room_id), m.day, m.start, m.end)
        for sec, grp in o.member_keys():
            busy.add(('s', sec, grp), m.day, m.start, m.end)
        busy.add(('o', o.pk), m.day, 0, 24 * 60)
    for b in FacultyBlock.objects.filter(term=term):
        busy.add(('i', b.faculty_id), b.day, b.start, b.end)

    section_keys = defaultdict(list)
    for k in busy.intervals:
        if k[0] == 's':
            section_keys[k[1]].append(k)

    def section_free(o, day, s, e):
        for sec, grp in o.member_keys():
            if grp == 0:
                # whole section: no lab group of it may be busy either
                if not all(busy.free(k, day, s, e) for k in section_keys[sec]):
                    return False
            elif not (busy.free(('s', sec, grp), day, s, e) and busy.free(('s', sec, 0), day, s, e)):
                return False
        return True

    rooms = list(Room.objects.filter(is_active=True).select_related('building'))
    lab_rooms = [r for r in rooms if r.is_lab]
    lecture_rooms = [r for r in rooms if not r.is_lab]

    sessions = []
    issues = []
    for o in offerings:
        if not o.instructor_id:
            issues.append({'level': 'warning', 'text': f'{o.course.code} {o.section_label} has no instructor yet — scheduled for section and room only.'})
        for minutes, is_lab in _sessions_for(o, locked[o.pk]):
            sessions.append(Session(len(sessions), o, minutes, is_lab))

    for s in sessions:
        o = s.offering
        size = o.section.size
        if size:
            size += sum(c.section.size or 0 for c in o.combined.all())
        pool = (lab_rooms if s.is_lab else lecture_rooms) if o.course.needs_room else [None]
        pool = [r for r in pool if r is None or not (size and r.capacity and r.capacity < size)]
        s.rooms_of_type = pool
        full_pool = pool
        if o.course.needs_room:
            pool = _shortlist(o, pool, s.is_lab, {p[3] for p in previous[o.pk]})
        for day in range(len(timegrid.DAYS)):
            for start in _windows(o.category, day, s.minutes):
                end = start + s.minutes
                s.windows += 1
                if not busy.free(('o', o.pk), day, start, end):
                    s.blocked['sameday'] += 1
                    continue
                if o.instructor_id and not busy.free(('i', o.instructor_id), day, start, end):
                    s.blocked['instructor'] += 1
                    continue
                if not section_free(o, day, start, end):
                    s.blocked['section'] += 1
                    continue
                free_rooms = [r for r in pool if r is None or busy.free(('r', r.pk), day, start, end)]
                if not free_rooms:
                    # shortlist full at this time: allow a couple of other free rooms
                    free_rooms = [r for r in full_pool if busy.free(('r', r.pk), day, start, end)][:2]
                if not free_rooms:
                    s.blocked['rooms'] += 1
                    continue
                for r in free_rooms:
                    s.candidates.append((day, start, r))

    model = cp_model.CpModel()
    x = {}
    cover_i = defaultdict(list)
    cover_r = defaultdict(list)
    cover_sec = defaultdict(lambda: defaultdict(list))  # (section, day, slot) -> group -> vars
    per_offering_day = defaultdict(list)
    room_use = defaultdict(list)
    objective = []

    for s in sessions:
        o = s.offering
        vs = []
        hints = {(d, st, mins, rid) for d, st, mins, rid in previous[o.pk]}
        for (day, start, r) in s.candidates:
            v = model.NewBoolVar('')
            x[(s.idx, day, start, r.pk if r else 0)] = v
            vs.append(v)
            if (day, start, s.minutes, r.pk if r else None) in hints:
                model.AddHint(v, 1)
            per_offering_day[(o.pk, day)].append(v)
            for t in range(start, start + s.minutes, timegrid.SLOT):
                if o.instructor_id:
                    cover_i[(o.instructor_id, day, t)].append(v)
                if r:
                    cover_r[(r.pk, day, t)].append(v)
                for sec, grp in o.member_keys():
                    cover_sec[(sec, day, t)][grp].append(v)
            cost = 0
            if day == timegrid.SATURDAY:
                cost += SATURDAY_COST
            if start == timegrid.DAY_START:
                cost += EARLY_COST
            if o.category == ClassOffering.REGULAR and start > 8 * 60:
                cost += LATE_COST_PER_HOUR * ((start - 8 * 60) // 60)
            if r is not None:
                if r.owner_college_id is None:
                    cost += NO_BUILDING_COST
                elif r.owner_college_id != o.section.program.college_id:
                    cost += FOREIGN_BUILDING_COST
                if o.preferred_room_id == r.pk:
                    cost -= PREFERRED_ROOM_BONUS
                if r.in_charge_id == o.section.program_id:
                    cost -= OWN_PRIORITY_BONUS
                elif r.in_charge_id:
                    cost += OTHER_PRIORITY_COST
                room_use[(o.pk, r.pk)].append(v)
            if cost:
                objective.append(-cost * v)
        if vs:
            model.AddAtMostOne(vs)
            objective.append((PLACE_WEIGHT + (LAB_BONUS if s.is_lab else 0)) * sum(vs))

    for vs in per_offering_day.values():
        if len(vs) > 1:
            model.AddAtMostOne(vs)
    for vs in list(cover_i.values()) + list(cover_r.values()):
        if len(vs) > 1:
            model.AddAtMostOne(vs)
    for groups in cover_sec.values():
        whole = groups.get(0, [])
        others = [g for g in groups if g != 0]
        if not others:
            if len(whole) > 1:
                model.AddAtMostOne(whole)
        for g in others:
            vs = whole + groups[g]
            if len(vs) > 1:
                model.AddAtMostOne(vs)
    for (opk, rpk), vs in room_use.items():
        u = model.NewBoolVar('')
        for v in vs:
            model.AddImplication(v, u)
        objective.append(-ROOM_SPREAD_COST * u)

    model.Maximize(sum(objective))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(time_limit)
    solver.parameters.num_workers = 8
    status = solver.Solve(model) if x else cp_model.OPTIMAL
    status_name = {cp_model.OPTIMAL: 'optimal', cp_model.FEASIBLE: 'feasible'}.get(status, 'failed')

    rooms_by_pk = {r.pk: r for r in rooms}
    placements = []
    if status_name != 'failed':
        for (sidx, day, start, rpk), v in x.items():
            if solver.Value(v):
                placements.append((sessions[sidx], day, start, rooms_by_pk.get(rpk)))
    placed_idx = {p[0].idx for p in placements}

    # Occupancy after the run, to explain why a class ended up outside its home building.
    occupied = defaultdict(list)
    for key, ivs in busy.intervals.items():
        if key[0] == 'r':
            occupied[key[1]].extend(ivs)
    for s, day, start, r in placements:
        if r:
            occupied[r.pk].append((day, start, start + s.minutes))

    def home_room_free(s, day, start):
        college = s.offering.section.program.college_id
        for r in s.rooms_of_type:
            if r and r.owner_college_id == college and not any(
                    d == day and a < start + s.minutes and start < b for d, a, b in occupied[r.pk]):
                return True
        return False

    for s in sessions:
        if s.idx not in placed_idx:
            issues.append({'level': 'error', 'text': _unplaced_reason(s, s.rooms_of_type)})

    if not apply:
        return {
            'status': status_name, 'issues': issues, 'scope': sorted(scope_ids),
            'placed': len(placements), 'unplaced': len(sessions) - len(placements),
            'seconds': round(time.time() - t0, 2),
            'placements': [{'offering': s.offering.pk, 'day': day, 'start': start, 'end': start + s.minutes,
                            'room': r.pk if r else None,
                            'note': _explain(s, day, start, r, home_room_free(s, day, start))[:300]}
                           for s, day, start, r in placements],
        }

    with transaction.atomic():
        Meeting.objects.filter(offering_id__in=scope_ids, locked=False).delete()
        Meeting.objects.bulk_create([
            Meeting(offering=s.offering, day=day, start=start, end=start + s.minutes, room=r,
                    note=_explain(s, day, start, r, home_room_free(s, day, start))[:300])
            for s, day, start, r in placements
        ])
        run_rec = SolverRun.objects.create(
            program=program, term=term, created_by=user, status=status_name,
            placed=len(placements), unplaced=len(sessions) - len(placements),
            seconds=round(time.time() - t0, 2), issues=issues)
    return run_rec
