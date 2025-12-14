
# Data Analysis- By Person 3- Sadegheh

# This Python file has two parts:
# Part 1- "Plain Analysis Functions" (they do not talk to the database)
# They work with a list of dictionaries (mood logs), in the format below:

"""
     {
        "timestamp": any_datetime,
        "rating": 7,
        "keywords": "tired",
        "user_id": 1
     }
"""
# These plain functions calculate daily, weekly and monthly summaries;
# as well as time series data for graphs
# and a cleaned and sorted list for the "view mood history" screen

# Part 2- "Integration Helper" (it talks to the database)
# The helper "run_data_analysis(user_id)", functions as stated below:
# It fetches rows from the mood_logs table via BrightHavenDB class in diary_utils.py
# It then calls the plain analysis functions
# and returns all results in one big dictionary for the UI


from collections import defaultdict   # Importing required libraries
from datetime import datetime, date

from source_code.core_services.tuple_to_dict_converter import tuples_to_dict


# Below we are creating a class called "MoodSummary" which stores mood information for "one time period"; a day, a week or a month

# Period start: starting date for the period
# for days: the day's date e.g. 2025-08-09
# for weeks: the Monday of that week
# for months: the 1st of the month

# Average: average mood rating for that period
# Count: how many logs in that period
# minimum: lowest mood rating in that period
# maximum: highest mood rating in that period

# We use this so the rest of the program can easily access: "for this day/week/month; what was the average mood, min, max etc.?"



class MoodSummary:
    def __init__(self, period_start, average, count, minimum, maximum):
        self.period_start = period_start
        self.average = float(average)
        self.count = int(count)
        self.minimum = int(minimum)
        self.maximum = int(maximum)

# __repr__ is telling Python what to print when a MoodSummary is printed
# It makes the printed output nicer and human-readable
    def __repr__(self):
        return (f"MoodSummary(period_start={self.period_start}, "
                f"average={self.average:.2f}, count={self.count},"
                f"minimum={self.minimum}, maximum={self.maximum})")
                
# Below we are creating a function that accepts the mood rating (1-10) and which saves it with a timestamp.
# It creates one "mood log" as a dictionary
# Returns a dictionary like below:
"""
     {
        "timestamp": <datetime>,
        "rating": <int 1-10>,
        "keywords": <str or None>,
        "user_id": <int or None>"
     }
"""

# User_id can be optional (int or None) as this app is a single user app; however it can be used for multiple users later if needed.

def create_mood_log(rating, timestamp=None, keywords=None, user_id=None):
    if timestamp is None:
        timestamp = datetime.now()

    rating = int(rating)
# Below is to make sure rating is in the range 1-10
# In case the menu becomes faulty and accidentally passes numbers outside this range

    if rating < 1: rating = 1
    if rating > 10:
        rating = 10

    return {
        "timestamp": timestamp,
        "rating": rating,
        "keywords": keywords,
        "user_id": user_id
    }




# Function below is the main logic that wil be used by each period type: day, week and month summaries later.
# It takes many mood logs, groups them by day, week or month and calculates stats for each group.
# Mood_logs is a list of dictionaries with at least: "timestamp" and "rating"
# Extra fields like "keywords" and "user_id" may be present,  but are not used in the averaging.
# Returns a list of MoodSummary records.

def group_by_period(mood_logs, period_type):

    groups = defaultdict(list)

    for log in mood_logs:
        tstamp = log["timestamp"]
        rating = int(log["rating"])

        if rating < 1: rating = 1
        if rating > 10:
            rating = 10

# Picking the date representing this period
        if period_type == "day":
            key_date = tstamp.date()

# We always use Monday as the label for that week; hence using isocalendar
        elif period_type == "week":
            year, week_number, _ = tstamp.isocalendar()
            key_date = date.fromisocalendar(year, week_number, 1)

# One summary per month, labelled with the 1st of that month
        elif period_type == "month":
            key_date = date(tstamp.year, tstamp.month, 1)
        else:
            raise ValueError(f"Invalid period type- must be day, week or month: {period_type}")

        groups[key_date].append(rating)
    summaries = []

# Sorting dates so results come out in order (oldest to newest)
    for period_start in sorted(groups.keys()):
        ratings = groups[period_start]
        count = len(ratings)
        average = sum(ratings) / count
        minimum = min(ratings)
        maximum = max(ratings)

        summaries.append(MoodSummary(period_start, average, count, minimum, maximum))

# Summaries now holds one MoonSummary record per period
# Each with date, average, min, max and count for that period
    return summaries

# Daily averages- It calls group_by_period function to create daily mood summaries:
# For all three helper functions below; each MoodSummary contains the summary statistics: average mood rating, minimum mood rating, maximum mood rating and count of ratings.
def summarise_daily_mood(mood_logs):
    return group_by_period(mood_logs, "day")



# Weekly averages- It calls group_by_period function to create weekly mood summaries
def summarise_weekly_mood(mood_logs):
    return group_by_period(mood_logs, "week")

# Monthly averages- It calls group_by_period function to create monthly mood summaries.
def summarise_monthly_mood(mood_logs):
    return group_by_period(mood_logs, "month")



# Below is a data aggregation function that prepare cleaned group data e.g. list of average scores over 30 days that are ordered by date for graphing section.
# It doesn't calculate anything new; it just rearranges the previous functions' results into two simple lists that are easy for graphs; dates and averages (time and mood).
# Inputs are a list of summaries (MoodSummary records) which already contain the summary stats (average, minimum, maximum, count) for each period.
# This function takes those mood summaries (aggregated mood data) and extracts two simple lists:
# dates (period_start values) and
# averages (average mood for each period)
def build_time_series(summaries):

    def get_period_start(summary):
        return summary.period_start

    ordered = sorted(summaries, key=get_period_start)

    dates = []
    averages = []

    for summary in ordered:
        dates.append(summary.period_start)
        averages.append(summary.average)

    return dates, averages

# Below we are defining a function to cleanly retrieve historical logs for viewing.
# Inputs are mood_logs (list of mood log dictionaries from database)
# It sorts logs by timestamp (newest first)
# Keeps only simple fields for display: "timestamp", "rating" and "keywords".
# It builds a table-like structure of raw entries.
# If limit is given; returns only that many logs.
# Keywords are optional; we are using .get to avoid errors if keyword is missing.
# .get means: if this mood log has keywords, use them; if not, just set keywords to None and don't crash
""" Example of how the data might be displayed:

        Time                    Mood   Keywords
        ---------------------   ----   --------
        2025-06-02 18:00        8      "tired"
        2025-06-02 10:30        5      "stressed
"""
def slice_logs_for_display(mood_logs, limit=None):

    def get_timestamp(log):
        return log["timestamp"]

    sorted_logs = sorted(mood_logs, key=get_timestamp, reverse=True)

    if limit is not None:
        sorted_logs = sorted_logs[: int(limit)]

    result = []

    for log in sorted_logs:
        rating = int(log["rating"])
        if rating < 1: rating = 1
        if rating > 10:
            rating = 10

        keywords = log.get("keywords")

        result.append({
            "timestamp": log["timestamp"],
            "rating": rating,
            "keywords": keywords
        })

    return result


# Below is a helper that gets a user's mood rows from the database as tuples; convert them into dictionaries; runs data analysis functions and returns everything in one big dictionary.

def run_data_analysis(user_id: int):
    from source_code.core_services.diary_utils import BrightHavenDB
    db = BrightHavenDB()

    query = """
        SELECT timestamp, mood_rating, keywords, user_id
        FROM mood_logs
        WHERE user_id = %s
    """

    # Getting rows from Database as tuples
    rows = db.get_all_logs(query, (user_id,))

    # Converting tuples to dictionaries (the helper)
    mood_logs = tuples_to_dict(rows)

# Using data analysis functions
    daily_summaries = summarise_daily_mood(mood_logs)
    weekly_summaries = summarise_weekly_mood(mood_logs)
    monthly_summaries = summarise_monthly_mood(mood_logs)

    # Daily time-series (for 7-day / 30-day graphs)
    graph_dates, graph_averages = build_time_series(daily_summaries)

    # Monthly time-series (for 12-month graph)
    monthly_dates, monthly_averages = build_time_series(monthly_summaries)

    # Keep only the last 12 months
    if len(monthly_dates) > 12:
        monthly_dates = monthly_dates[-12:]
        monthly_averages = monthly_averages[-12:]

    # Get view-history logs for display
    history_rows = slice_logs_for_display(mood_logs)

    return {
        "daily": daily_summaries,
        "weekly": weekly_summaries,
        "monthly": monthly_summaries,
        "graph_dates": graph_dates,
        "graph_averages": graph_averages,
        "monthly_dates": monthly_dates,
        "monthly_averages": monthly_averages,
        "history": history_rows,
    }




