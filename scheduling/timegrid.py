"""Days, 30-minute slots and the fixed bands used by every timetable and by the scheduler.

Times are stored as minutes after midnight (e.g. 7:30 AM = 450).
"""

DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
DAY_SHORT = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
DAY_CHOICES = list(enumerate(DAYS))
SATURDAY = 5

SLOT = 30
DAY_START = 7 * 60            # 7:00 AM, first row on every form
DAY_END = 20 * 60 + 30        # 8:30 PM, last row on the class program
NOON = (12 * 60, 13 * 60)     # NOON BREAK
BREAK = (17 * 60, 17 * 60 + 30)  # B R E A K band before evening classes
FIXED_BANDS = [(NOON, 'NOON BREAK'), (BREAK, 'B R E A K')]

# Deloading rule: regular load is taught inside official hours; extra load and
# service credits go to the evening, after the 5:00 PM break.
REGULAR_END = 17 * 60
EVENING_START = BREAK[1]


def slots(start=DAY_START, end=DAY_END):
    return list(range(start, end, SLOT))


def fmt(minutes, ampm=False):
    h, m = divmod(minutes, 60)
    h12 = h % 12 or 12
    if ampm:
        return f'{h12}:{m:02d} {"AM" if h < 12 else "PM"}'
    return f'{h12}:{m:02d}'


def fmt_range(start, end):
    return f'{fmt(start)}–{fmt(end)}'


def parse(value):
    """'7:30', '07:30', '19:30', '7:30 PM' -> minutes."""
    value = str(value).strip().upper()
    pm = value.endswith('PM')
    am = value.endswith('AM')
    value = value.replace('AM', '').replace('PM', '').strip()
    h, _, m = value.partition(':')
    h, m = int(h), int(m or 0)
    if pm and h < 12:
        h += 12
    if am and h == 12:
        h = 0
    return h * 60 + m


def overlaps(a_start, a_end, b_start, b_end):
    return a_start < b_end and b_start < a_end


def in_fixed_band(start, end):
    for (b_start, b_end), label in FIXED_BANDS:
        if overlaps(start, end, b_start, b_end):
            return label
    return None


def time_choices(start=DAY_START, end=DAY_END):
    return [(t, fmt(t, ampm=True)) for t in range(start, end + 1, SLOT)]


def split_sessions(hours, is_lab):
    """How a weekly hour requirement is split into meetings (each on a different day), in minutes.

    Labs stay whole 3-hour blocks (labs are the priority, never cut in half unless the chair does it).
    Lectures follow the usual patterns: 3 h -> 2 x 1.5 h, 2 h -> 2 x 1 h, 5 h -> 1.5+1.5+1+1, and so on.
    """
    total = int(round(float(hours) * 60))
    if total <= 0:
        return []
    if is_lab:
        blocks = [180] * (total // 180)
        if total % 180:
            blocks.append(total % 180)
        return blocks
    patterns = {60: [60], 90: [90], 120: [60, 60], 180: [90, 90], 240: [120, 120],
                300: [90, 90, 60, 60], 360: [120, 120, 120]}
    if total in patterns:
        return list(patterns[total])
    blocks = []
    while total > 0:
        take = 90 if total >= 90 else total
        blocks.append(take)
        total -= take
    return blocks
