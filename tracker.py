# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from datetime import date, timedelta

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
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
