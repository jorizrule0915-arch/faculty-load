"""Turns meetings into an HTML-friendly weekly grid (rows of 30 minutes, blocks with rowspans)."""
import hashlib

from . import timegrid

PALETTE = ['emerald', 'sky', 'amber', 'violet', 'rose', 'teal', 'lime', 'orange', 'indigo', 'cyan', 'fuchsia', 'yellow']


def color_for(code):
    return PALETTE[int(hashlib.md5(code.encode()).hexdigest(), 16) % len(PALETTE)]


def build(items, days=6, show_bands=True):
    """items: dicts with day, start, end, lines, plus optional keys (id, color, locked, kind, note, url).

    Overlapping items in the same day are merged into one cell and flagged as a conflict.
    """
    slot_list = timegrid.slots()
    index = {t: i for i, t in enumerate(slot_list)}
    n = len(slot_list)
    cells = [[None] * days for _ in range(n)]  # None = empty, 'skip' = covered by rowspan, dict = cell

    per_day = {d: [] for d in range(days)}
    for it in items:
        if it['day'] < days:
            per_day[it['day']].append(it)
    if show_bands:
        for (a, b), label in timegrid.FIXED_BANDS:
            for d in range(days):
                if not any(timegrid.overlaps(a, b, it['start'], it['end']) for it in per_day[d]):
                    per_day[d].append({'day': d, 'start': a, 'end': b, 'lines': [label.replace('  ', ' ')], 'kind': 'band'})

    for d, its in per_day.items():
        its.sort(key=lambda i: (i['start'], i['end']))
        clusters = []
        for it in its:
            if clusters and it['start'] < clusters[-1]['end']:
                clusters[-1]['items'].append(it)
                clusters[-1]['end'] = max(clusters[-1]['end'], it['end'])
            else:
                clusters.append({'start': it['start'], 'end': it['end'], 'items': [it]})
        for c in clusters:
            start = max(c['start'], slot_list[0])
            end = min(c['end'], timegrid.DAY_END)
            if start not in index or end <= start:
                continue
            first = index[start]
            span = max(1, (end - start) // timegrid.SLOT)
            cells[first][d] = {
                'rowspan': span,
                'items': c['items'],
                # suggested (ghost) blocks and the blocks they would replace are previews, never conflicts
                'conflict': len([i for i in c['items'] if i.get('kind') not in ('band', 'ghost') and not i.get('moving')]) > 1,
                'band': all(i.get('kind') == 'band' for i in c['items']),
            }
            for k in range(first + 1, min(first + span, n)):
                cells[k][d] = 'skip'

    rows = []
    for i, t in enumerate(slot_list):
        rows.append({
            'start': t,
            'label': f'{timegrid.fmt(t)}–{timegrid.fmt(t + timegrid.SLOT)}',
            'hour': t % 60 == 0,
            'cells': [{'day': d, 'start': t, 'cell': cells[i][d]} for d in range(days)],
        })
    return {'days': timegrid.DAYS[:days], 'rows': rows}


def meeting_items(meetings, view, block_text, editable=False, visible=None):
    """`visible`: program ids whose class details may be shown; others appear only as "In use · PROGRAM"."""
    out = []
    for m in meetings:
        o = m.offering
        # Hidden unless it is a viewable program's class, or taught by one of that program's faculty
        # (e.g. a CAS teacher assigned to a requested GE class of a COE section).
        mine = o.section.program_id in visible if visible is not None else True
        if not mine and o.instructor_id and o.instructor.home_program_id in visible:
            mine = True
        if not mine:
            out.append({
                'id': None, 'day': m.day, 'start': m.start, 'end': m.end,
                'lines': ['In use', o.section.program.code], 'color': 'stone', 'locked': False, 'note': '',
                'kind': 'meeting', 'editable': False, 'foreign': True, 'masked': True, 'program': o.section.program.code,
                'time': timegrid.fmt_range(m.start, m.end),
            })
            continue
        out.append({
            'id': m.pk, 'day': m.day, 'start': m.start, 'end': m.end,
            'lines': [l for l in block_text(m, view) if l],
            'color': color_for(o.course.code), 'locked': m.locked, 'note': m.note,
            'kind': 'meeting', 'editable': editable, 'program': o.section.program.code,
            'time': timegrid.fmt_range(m.start, m.end),
        })
    return out
