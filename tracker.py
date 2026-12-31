# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from datetime import date, datetime, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


# -------- Level 1 --------
# Helper: the set of days with a check in for this resolution.
# A set keeps each day once, so checking in twice still counts as one day.
def get_days(checkins, resolution):
    days = set()
    for day, name in checkins:
        if name == resolution:
            days.add(date.fromisoformat(day))
    return days


# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    return len(get_days(checkins, resolution))


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    days = get_days(checkins, resolution)
    if not days:
        return (0, 0)

    today = date.fromisoformat(today)
    longest = 0
    current = 0
    day = min(days)
    while day <= today:
        if day in days:
            current += 1
            longest = max(longest, current)
        elif day < today:  # today isn't over, so it can't be a missed day
            current = 0
        day += timedelta(days=1)
    return (longest, current)


# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    days = get_days(checkins, resolution)
    if not days:
        return (0, 0)

    today = date.fromisoformat(today)
    used_freezes = set()  # months whose freeze is gone, like (2027, 1)
    longest = 0
    current = 0
    day = min(days)
    while day <= today:
        if day in days:
            current += 1
            longest = max(longest, current)
        elif day < today:
            month = (day.year, day.month)
            if month not in used_freezes:
                used_freezes.add(month)  # streak is kept, but doesn't grow
            else:
                current = 0
        day += timedelta(days=1)
    return (longest, current)


# -------- Level 4 --------
# Helper: the Monday of the week this day is in. Monday's weekday() is 0.
def get_monday(day):
    return day - timedelta(days=day.weekday())


# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    days = get_days(checkins, resolution)
    if not days:
        return (0, 0)

    today = date.fromisoformat(today)
    days_in_week = {}  # Monday of the week -> how many days were done
    for day in days:
        if day <= today:
            monday = get_monday(day)
            days_in_week[monday] = days_in_week.get(monday, 0) + 1

    this_week = get_monday(today)
    longest = 0
    current = 0
    week = get_monday(min(days))
    while week <= this_week:
        if days_in_week.get(week, 0) >= per_week:
            current += 1
            longest = max(longest, current)
        elif week < this_week:  # this week isn't over, so it can't break it
            current = 0
        week += timedelta(days=7)
    return (longest, current)


# -------- Level 5 --------
# Helper: turn a typed date into "2027-01-13" form, or None if it's bad.
def parse_date(text):
    if "-" in text and len(text) != 10: 
        return None
    for pattern in ("%Y-%m-%d", "%m/%d/%Y"):
        try:
            return datetime.strptime(text, pattern).date().isoformat()
        except ValueError:
            pass  
    return None


# Helper: remove the most recently typed check in for this resolution.
# Returns True if it removed one, False if there was nothing to undo.
def undo_last(checkins, resolution):
    for i in range(len(checkins) - 1, -1, -1):  # last item back to the first
        if checkins[i][1] == resolution:
            checkins.pop(i)
            return True
    return False


# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    checkins = []
    bad_lines = []
    for number, line in enumerate(lines, start=1):
        parts = [part.strip().lower() for part in line.split(",")]
        if len(parts) != 2:
            bad_lines.append(number)
            continue

        first, resolution = parts
        if first == "undo":
            if not undo_last(checkins, resolution):
                bad_lines.append(number)
            continue

        day = parse_date(first)
        if day is None or day > today or resolution not in goals:
            bad_lines.append(number)
        else:
            checkins.append((day, resolution))
    return (checkins, bad_lines)


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    checkins, bad_lines = clean_log(lines, goals, today)
    rows = []
    for resolution, goal in goals.items():
        days = days_done(checkins, resolution)
        if goal == "daily":
            longest, current = freeze_streaks(checkins, resolution, today)
            unit = "days"
        else:
            longest, current = weekly_streaks(checkins, resolution, goal, today)
            unit = "weeks"
        rows.append((resolution, days, longest, current, unit))
    # -row[1] puts the most days first; row[0] breaks ties by name.
    rows.sort(key=lambda row: (-row[1], row[0]))
    return rows


if __name__ == "__main__":
    # Try your functions here.
    for name in GOALS:
        print(name, "days done:", days_done(CHECKINS, name))
    for row in report(RAW_LOG, GOALS, TODAY):
        print(row)
