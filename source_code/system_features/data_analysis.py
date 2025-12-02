
# Mood tracking and Data Analysis- Person 3- Sadegheh

# This code does not talk to the database
# It expects a list of "mood logs" from the database that look like this:

"""
     {
        "timestamp": any_datetime,
        "rating": 7,
        "keywords": "tired",
        "user_id": 1
     }
"""


# Next steps:
# Creates "mood log" records
# Calculates averages; daily, weekly and monthly
# Prepares data for graphs
# Prepares data for the view logs (view mood history) screen


# Creating a class called "MoodSummary" which stores mood information for "one time period"; a day, a week or a month

# Period start: starting date for the period
# for days: the day's date e.g. 2025-08-09
# for weeks: the Monday of that week
# for months: the 1st of the month

# Average: average mood rating for that period
# Count: how many logs in that period
# minimum: lowest mood rating in that period
# maximum: highest mood rating in that period

# We use this so the rest of the program can easily access: "for this day/week/month; what was the average mood, min, max etc.?

from collections import defaultdict
from datetime import datetime, date

class MoodSummary:
    def __init__(self, period_start, average, count, minimum, maximum):
        self.period_start = period_start
        self.average = float(average)
        self.count = int(count)
        self.minimum = float(minimum)
        self.maximum = float(maximum)
