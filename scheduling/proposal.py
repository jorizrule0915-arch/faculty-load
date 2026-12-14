"""Suggested schedule: the scheduler proposes, the program chair reviews and accepts class by class.

The proposal lives in the chair's session until applied or discarded; nothing on the timetable changes before.
"""
from collections import defaultdict

from django.db import transaction
from django.utils import timezone

from academics.models import Room

from . import services, solver, timegrid
from .models import ClassOffering, Meeting

SESSION_KEY = 'schedule_proposal'


def make(request, seconds=25):
    data = solver.run(request.program, request.term, request.user, time_limit=seconds, apply=False)
    data.update(program=request.program.pk, term=request.term.pk, created=timezone.now().isoformat())
    request.session[SESSION_KEY] = data
    return data


def load(request):
    data = request.session.get(SESSION_KEY)
    if data and data.get('program') == request.program.pk and data.get('term') == request.term.pk:
        return data
    return None


def discard(request):
    request.session.pop(SESSION_KEY, None)


def _fmt(blocks, rooms):
    return [f'{timegrid.DAY_SHORT[b["day"]]} {timegrid.fmt_range(b["start"], b["end"])}'
                      f'{" " + rooms[b["room"]].code if b["room"] in rooms else ""}'
            for b in sorted(blocks, key=lambda b: (b['day'], b['start']))]


def _score(blocks, program, rooms):
    """Plain counts the chair cares about, for 'now' vs 'suggested'."""
    out = {'blocks': len(blocks), 'saturday': 0, 'early': 0, 'outside': 0, 'own_rooms': 0}
    for b in blocks:
        if b['day'] == timegrid.SATURDAY:
            out['saturday'] += 1
        if b['start'] == timegrid.DAY_START:
            out['early'] += 1
        r = rooms.get(b['room'])
        if r:
            if r.owner_college_id and r.owner_college_id != program.college_id:
                out['outside'] += 1
            if r.in_charge_id == program.pk:
                out['own_rooms'] += 1
    return out


def review(request, data):
    """Rows per class (now vs suggested) and a before/after summary."""
    program = request.program
    scope = set(data['scope'])
    offerings = {o.pk: o for o in ClassOffering.objects.filter(pk__in=scope)
                 .select_related('course', 'section', 'instructor').prefetch_related('combined__section')}
    rooms = {r.pk: r for r in Room.objects.all()}
    now = defaultdict(list)
    kept = defaultdict(list)       # locked blocks stay in the suggestion too
    for m in Meeting.objects.filter(offering_id__in=scope):
        b = {'day': m.day, 'start': m.start, 'end': m.end, 'room': m.room_id}
        now[m.offering_id].append(b)
        if m.locked:
            kept[m.offering_id].append(b)
    proposed = defaultdict(list)
    notes = defaultdict(list)
    for p in data['placements']:
        proposed[p['offering']].append(p)
        notes[p['offering']].append(p['note'])

    rows = []
    for pk in scope:
        o = offerings.get(pk)
        if not o:
            continue
        before = now[pk]
        after = kept[pk] + proposed[pk]
        key = lambda bs: sorted((b['day'], b['start'], b['end'], b['room']) for b in bs)
        same = key(before) == key(after)
        need = o.required_minutes
        rows.append({
            'o': o, 'now': _fmt(before, rooms), 'suggested': _fmt(after, rooms), 'same': same,
            'has_new': bool(proposed[pk]), 'locked': len(kept[pk]),
            'complete': sum(b['end'] - b['start'] for b in after) >= need,
            'why': notes[pk],
        })
    rows.sort(key=lambda r: (r['same'], r['o'].section.code, r['o'].course.code))
    all_now = [b for bs in now.values() for b in bs]
    all_after = [b for pk in scope for b in kept[pk] + proposed[pk]]
    s_now, s_after = _score(all_now, program, rooms), _score(all_after, program, rooms)
    complete_now = sum(1 for pk in scope if pk in offerings
                       and sum(b['end'] - b['start'] for b in now[pk]) >= offerings[pk].required_minutes)
    complete_after = sum(1 for r in rows if r['complete'])
    summary = [
        ('Classes with all their hours', complete_now, complete_after, 'up'),
        ('Saturday meetings', s_now['saturday'], s_after['saturday'], 'down'),
        ('7:00 AM starts', s_now['early'], s_after['early'], 'down'),
        ('Rooms outside the college', s_now['outside'], s_after['outside'], 'down'),
        (f'In {program.code} priority rooms', s_now['own_rooms'], s_after['own_rooms'], 'up'),
    ]
    summary = [{'label': l, 'now': a, 'after': b,
                'better': (b > a) if d == 'up' else (b < a), 'worse': (b < a) if d == 'up' else (b > a)}
               for l, a, b, d in summary]
    return rows, summary


def apply(request, data, offering_ids):
    """Replace the unlocked blocks of the chosen classes with the suggested ones. Each block is checked again
    against the live timetable (another chair may have changed something since); clashing ones are skipped."""
    chosen = set(offering_ids) & set(data['scope'])
    offerings = {o.pk: o for o in ClassOffering.objects.filter(
        pk__in=chosen, term=request.term, section__program=request.program).select_related('instructor')}
    rooms = {r.pk: r for r in Room.objects.filter(pk__in={p['room'] for p in data['placements'] if p['room']})}
    placed, skipped = 0, []
    with transaction.atomic():
        Meeting.objects.filter(offering_id__in=offerings, locked=False).delete()
        for p in data['placements']:
            o = offerings.get(p['offering'])
            if not o:
                continue
            room = rooms.get(p['room'])
            problems = services.meeting_conflicts(o, p['day'], p['start'], p['end'], room)
            if problems:
                skipped.append(f'{o.course.code} {o.section_label}: {problems[0]}')
                continue
            Meeting.objects.create(offering=o, day=p['day'], start=p['start'], end=p['end'], room=room,
                                   note=('Suggested schedule, accepted by the program chair. ' + p['note'])[:300])
            placed += 1
    return len(offerings), placed, skipped


# --------------------------------------------------------------------------- on-grid preview

def _changed(data):
    """{offering pk: [suggested placements]} for classes whose timetable the suggestion would change."""
    scope = set(data['scope'])
    proposed = defaultdict(list)
    for p in data['placements']:
        proposed[p['offering']].append(p)
    now, kept = defaultdict(list), defaultdict(list)
    for m in Meeting.objects.filter(offering_id__in=scope):
        b = (m.day, m.start, m.end, m.room_id)
        now[m.offering_id].append(b)
        if m.locked:
            kept[m.offering_id].append(b)
    out = {}
    for pk, ps in proposed.items():
        after = kept[pk] + [(p['day'], p['start'], p['end'], p['room']) for p in ps]
        if sorted(after) != sorted(now[pk]):
            out[pk] = ps
    return out


def preview(data, view, target):
    """Faded "suggested" blocks for the timetable on screen, plus the meetings they would replace.

    Returns (ghost items for grid.build, ids of current meetings that would move, number of changed classes)."""
    from types import SimpleNamespace
    from .grid import color_for
    changed = _changed(data)
    if not changed or target is None:
        return [], set(), len(changed)
    offerings = {o.pk: o for o in ClassOffering.objects.filter(pk__in=changed)
                 .select_related('course', 'section__program', 'instructor').prefetch_related('combined__section')}
    rooms = {r.pk: r for r in Room.objects.filter(pk__in={p['room'] for ps in changed.values() for p in ps if p['room']})}

    def shown(o, room_pk):
        if view == 'faculty':
            return o.instructor_id == target.pk
        if view == 'room':
            return room_pk == target.pk
        return any(s == target.pk for s, _ in o.member_keys())

    ghosts = []
    for pk, ps in changed.items():
        o = offerings.get(pk)
        if not o:
            continue
        for p in ps:
            if not shown(o, p['room']):
                continue
            room = rooms.get(p['room'])
            fake = SimpleNamespace(offering=o, room=room, room_id=room.pk if room else None)
            ghosts.append({
                'id': None, 'offering': pk, 'day': p['day'], 'start': p['start'], 'end': p['end'],
                'lines': [l for l in services.block_text(fake, view) if l], 'color': color_for(o.course.code),
                'kind': 'ghost', 'note': p.get('note', ''), 'label': f'{o.course.code} {o.section_label}',
                'time': timegrid.fmt_range(p['start'], p['end']),
            })
    moving = set(Meeting.objects.filter(offering_id__in=changed, locked=False).values_list('pk', flat=True))
    return ghosts, moving, len(changed)


def changed_ids(data):
    return list(_changed(data))


def forget(request, data, offering_ids):
    """Drop accepted classes from the waiting suggestion; discard it once nothing is left to change."""
    done = set(offering_ids)
    data['scope'] = [pk for pk in data['scope'] if pk not in done]
    data['placements'] = [p for p in data['placements'] if p['offering'] not in done]
    if _changed(data):
        request.session[SESSION_KEY] = data
        request.session.modified = True
    else:
        discard(request)
