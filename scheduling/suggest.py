"""Concrete fixes for the Issues page: where to move a clashing class, where to place a missing session,
and who could teach an unassigned class.

Everything is checked in memory against one snapshot of the term, so a page with many issues stays fast.
A suggestion is only offered if it passes the same hard rules as a manual edit (no instructor / section / room
double-booking, no break bands, unavailable times) and the deloading rule for the class's load category.
"""
from collections import defaultdict
from decimal import Decimal

from academics.models import Faculty, Room

from . import services, timegrid
from .models import ClassOffering, FacultyBlock, Meeting

WEEKDAYS = range(5)  # Saturday is only used when nothing else fits


class Snapshot:
    def __init__(self, term, program):
        self.term, self.program = term, program
        self.meetings = list(Meeting.objects.filter(offering__term=term)
                             .select_related('offering__course', 'offering__section__program', 'offering__instructor', 'room')
                             .prefetch_related('offering__combined__section'))
        self.by_day = defaultdict(list)
        for m in self.meetings:
            self.by_day[m.day].append(m)
        self.blocks = defaultdict(list)
        for b in FacultyBlock.objects.filter(term=term):
            self.blocks[(b.faculty_id, b.day)].append(b)
        self.rooms = services.rooms_for(program)

    # ------------------------------------------------------------------ checks

    def _busy(self, offering, day, start, end, exclude_ids, instructor_id):
        """True if instructor or section is taken in [start, end) on `day`."""
        for m in self.by_day[day]:
            if m.pk in exclude_ids or m.start >= end or m.end <= start:
                continue
            o = m.offering
            if o.pk == offering.pk:
                return True
            if instructor_id and o.instructor_id == instructor_id:
                return True
            if services._section_clash(offering, o):
                return True
        if instructor_id:
            for b in self.blocks[(instructor_id, day)]:
                if b.start < end and b.end > start:
                    return True
        return False

    def _room_free(self, room, day, start, end, exclude_ids):
        return not any(m.room_id == room.pk and m.start < end and m.end > start and m.pk not in exclude_ids
                       for m in self.by_day[day])

    def _rooms_in_order(self, offering, prefer):
        needs_lab = offering.needs_lab_room
        size = offering.section.size or 0
        ok = [r for r in self.rooms if r.is_lab == needs_lab and (not size or not r.capacity or r.capacity >= size)]
        first = [r for r in prefer if r and r in ok]
        pid = offering.section.program_id
        rest = sorted((r for r in ok if r not in first),
                      key=lambda r: 0 if r.in_charge_id == pid else (2 if r.in_charge_id else 1))
        return first + rest

    def _window(self, offering):
        if offering.category in ClassOffering.OUTSIDE_REGULAR:
            return timegrid.EVENING_START, timegrid.DAY_END
        return timegrid.DAY_START, timegrid.REGULAR_END

    # ------------------------------------------------------------------ slots

    def slots(self, offering, minutes, exclude=None, limit=3):
        """Best free (day, start, end, room) for a block of `minutes` of this class."""
        exclude_ids = {exclude.pk} if exclude else set()
        own = [m for m in self.meetings if m.offering_id == offering.pk and m.pk not in exclude_ids]
        used_days = {m.day for m in own}
        prefer = [exclude.room if exclude else None, offering.preferred_room] + [m.room for m in own]
        rooms = self._rooms_in_order(offering, prefer)
        lo, hi = self._window(offering)
        found = []
        for days in (WEEKDAYS, [timegrid.SATURDAY]):
            for day in days:
                if day in used_days:
                    continue  # sessions of one class go on different days
                for start in range(lo, hi - minutes + 1, timegrid.SLOT):
                    end = start + minutes
                    if timegrid.in_fixed_band(start, end):
                        continue
                    if self._busy(offering, day, start, end, exclude_ids, offering.instructor_id):
                        continue
                    room = next((r for r in rooms if self._room_free(r, day, start, end, exclude_ids)), None)
                    if room is None:
                        continue
                    found.append(self._score(offering, day, start, end, room, exclude, own, prefer))
            if found:
                break
        found.sort(key=lambda s: s['score'])
        picked, days_seen = [], set()
        for s in found:  # spread suggestions over different days
            if s['day'] in days_seen and len(found) > limit:
                continue
            picked.append(s)
            days_seen.add(s['day'])
            if len(picked) == limit:
                break
        return picked

    def _score(self, offering, day, start, end, room, exclude, own, prefer):
        score = day * 3
        if exclude:
            score += abs(start - exclude.start) / 30 * 2       # keep the familiar time
            score += 0 if day == exclude.day else 4             # ... and day
        if own:
            partner = own[0]
            score += 0 if start == partner.start else 6          # same time as its other sessions (Mon/Wed pattern)
            score += 0 if abs(day - partner.day) >= 2 else 5
        if start == timegrid.DAY_START:
            score += 6
        if room not in prefer:
            score += 3
        if room.owner_college_id and room.owner_college_id != self.program.college_id:
            score += 8
        if room.in_charge_id and room.in_charge_id != offering.section.program_id:
            score += 6       # another program's priority room
        why = []
        if exclude and room == exclude.room:
            why.append('same room')
        elif room in prefer:
            why.append('its usual room')
        elif room.in_charge_id == offering.section.program_id:
            why.append(f'{offering.section.program.code} priority room')
        if own and start == own[0].start:
            why.append(f'same time as its {timegrid.DAY_SHORT[own[0].day]} class')
        if exclude and start == exclude.start and day != exclude.day:
            why.append('same time, other day')
        return {'day': day, 'start': start, 'end': end, 'room': room, 'score': score,
                'label': f'{timegrid.DAYS[day]} {timegrid.fmt_range(start, end)} · {room.code}',
                'why': ', '.join(why) or 'instructor, section and room are free'}

    def next_session_minutes(self, offering):
        remaining = offering.required_minutes - offering.scheduled_minutes()
        if remaining <= 0:
            return 0
        sessions = (timegrid.split_sessions(offering.lab_hours, True) if offering.lab_hours else []) + \
                   (timegrid.split_sessions(offering.lec_hours, False) if offering.lec_hours else [])
        for m in self.meetings:
            if m.offering_id == offering.pk and m.minutes in sessions:
                sessions.remove(m.minutes)
        fitting = [s for s in sessions if s <= remaining]
        return fitting[0] if fitting else min(remaining, 180 if offering.is_lab else 90)

    # ------------------------------------------------------------------ instructors

    def instructors(self, offering, summary_cache, limit=3):
        """Faculty free at every meeting time of this class, with room left in their regular load."""
        program = offering.section.program
        cands = list(Faculty.objects.filter(is_active=True).filter(home_program=program)) + list(
            Faculty.objects.filter(is_active=True, offerings__course=offering.course, offerings__term=offering.term,
                                   home_program__college=program.college)
            .exclude(home_program=program).distinct())
        missing = [f for f in cands if f.pk not in summary_cache]
        if missing:
            summary_cache.update(services.faculty_summary(offering.term, Faculty.objects.filter(pk__in=[f.pk for f in missing])))
        times = list(offering.source.meetings.all())
        teaches_course = set(ClassOffering.objects.filter(term=offering.term, course=offering.course)
                             .exclude(instructor=None).values_list('instructor_id', flat=True))
        out = []
        for f in cands:
            if any(self._busy_instructor(f.pk, m) for m in times):
                continue
            s = summary_cache[f.pk]
            room_left = s['cap'] - s['regular']
            if offering.category == ClassOffering.REGULAR and room_left < offering.hours:
                continue
            same = f.pk in teaches_course
            why = [f'{float(s["regular"]):g}/{float(s["cap"]):g} h regular load']
            if same:
                why.insert(0, f'already teaches {offering.course.code}')
            if times:
                why.append('free at all its times')
            out.append({'faculty': f, 'why': ' · '.join(why),
                        'score': (0 if same else 1, -float(room_left), f.full_name)})
        out.sort(key=lambda x: x['score'])
        return out[:limit]

    def free_faculty(self, offering, faculty, summary_cache):
        """For a request from another college: which of `faculty` are free at all of the class's meetings,
        with their regular load. Free teachers with the most room left come first."""
        faculty = list(faculty)
        missing = [f for f in faculty if f.pk not in summary_cache]
        if missing:
            summary_cache.update(services.faculty_summary(offering.term, Faculty.objects.filter(pk__in=[f.pk for f in missing])))
        times = list(offering.meetings.all())
        out = []
        for f in faculty:
            s = summary_cache[f.pk]
            busy = [m for m in times if self._busy_instructor(f.pk, m)]
            room_left = s['cap'] - s['regular']
            out.append({'faculty': f, 'free': not busy, 'room_left': room_left,
                        'why': (f'{float(s["regular"]):g}/{float(s["cap"]):g} h regular'
                                + (' · busy at its time' if busy else (' · free at its times' if times else ''))),
                        'score': (1 if busy else 0, -float(room_left), f.sort_key)})
        out.sort(key=lambda x: x['score'])
        return out

    def _busy_instructor(self, faculty_id, meeting):
        for m in self.by_day[meeting.day]:
            if m.pk != meeting.pk and m.offering.instructor_id == faculty_id and m.start < meeting.end and m.end > meeting.start:
                return True
        return any(b.start < meeting.end and b.end > meeting.start for b in self.blocks[(faculty_id, meeting.day)])


def for_issues(program, term, conflicts, unassigned, unscheduled):
    """Attach `.suggestions` to each issue in place."""
    snap = Snapshot(term, program)
    for c in conflicts:
        a, b = c['a'], c['b']
        movable = [m for m in (b, a) if m.offering.section.program_id == program.pk]
        movable.sort(key=lambda m: m.locked)
        c['move'] = movable[0] if movable else None
        c['suggestions'] = snap.slots(c['move'].offering, c['move'].minutes, exclude=c['move']) if c['move'] else []
        # Same subject, same instructor, same time: the office almost certainly means one combined class.
        oa, ob = a.offering, b.offering
        c['combine'] = None
        if (oa.pk != ob.pk and oa.course_id == ob.course_id and oa.instructor_id and oa.instructor_id == ob.instructor_id
                and oa.group == ob.group and not oa.combined_into_id and not ob.combined_into_id
                and oa.section.program_id == ob.section.program_id == program.pk):
            c['combine'] = {'child': ob, 'parent': oa}
    summary_cache = {}
    for o in unassigned:
        o.teacher_suggestions = [] if o.is_combined_child else snap.instructors(o, summary_cache)
    for o in unscheduled:
        if o.is_combined_child:
            o.slot_suggestions, o.next_minutes = [], 0
            continue
        o.next_minutes = snap.next_session_minutes(o)
        o.slot_suggestions = snap.slots(o, o.next_minutes) if o.next_minutes else []
