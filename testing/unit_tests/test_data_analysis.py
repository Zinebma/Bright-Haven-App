# Data Analysis Unit Test- By Person 3- Sadegheh


# Importing required libraries and functions
import unittest
from datetime import datetime, date
from source_code.system_features.data_analysis import (

MoodSummary,
create_mood_log,
group_by_period,
summarise_daily_mood,
summarise_weekly_mood,
summarise_monthly_mood,
build_time_series,
slice_logs_for_display
)


# Below is a helper function which creates a few fake mood logs for testing.
def fake_log_data():
    return [
        {
        "timestamp": datetime(2025, 8, 9, 9, 30),
        "rating": 5,
        "keywords": "tired",
        "user_id": 1,
        },

        {
        "timestamp": datetime(2025, 8, 9, 9, 0),
        "rating": 8,
        "keywords": "happy",
        "user_id": 1,
       },

        {
            "timestamp": datetime(2025, 8, 14, 16, 0),
            "rating": 2,
            "keywords": "sad",
            "user_id": 1,
        },

        {
            "timestamp": datetime(2025, 8, 18, 20, 0),
            "rating": 9,
            "keywords": "energetic",
            "user_id": 1,
        }]


# Below we are creating a test class called TestDataAnalysis
class TestDataAnalysis(unittest.TestCase):

    # Testing that create_mood_log sets timestamp when timestamp is missing and limits rating to 10 when the rating is accidentally above 10.
    def test_create_mood_log_limits_high_rating_and_sets_timestamp(self):
        log = create_mood_log(rating=28, keywords="test", user_id=89)

        # Function should insert timestamp in datetime format automatically if timestamp is missing.
        self.assertIsInstance(log["timestamp"], datetime)

        # Rating should be capped at 10; so the rating above which is 28, will be changed to 10.
        self.assertEqual(log["rating"], 10)

        # keywords and user_id should be passed through without being changed.
        self.assertEqual(log["keywords"], "test")
        self.assertEqual(log["user_id"], 89)



# Testing that create_mood_log passes "an already provided timestamp" through without modifying it; and that if a rating lower than 1 is given; it changes it to 1.
    def test_create_mood_log_fixes_low_rating_and_has_timestamp(self):
        any_timestamp = datetime(2025, 12, 1, 12, 0)
        log = create_mood_log(rating=-5, timestamp=any_timestamp, keywords=None, user_id=None)

        # Low rating (-5), should be changed to 1.
        self.assertEqual(log["rating"], 1)

        # Timestamp should be exactly the one we passed and comes through unchanged.
        self.assertIs(log["timestamp"], any_timestamp)
        # Keyword and user_id also should be passed through as before (empty, None).
        self.assertIsNone(log["keywords"])
        self.assertIsNone(log["user_id"])



# Testing that __repr__ in MoodSummary returns a readable and nicely printed string.
# Created a MoodSummary manually and uses our __repr__ method to call that summary.
# It checks that the output string mentons the class name, includes the period_start date and shows ratings average with 2 decimal places.
    def test_mood_summary_repr(self):
        summary = MoodSummary(
        period_start=date(2025, 11, 6),
        average=6.5,
        count=2,
        minimum=5,
        maximum=8)

        output = repr(summary)
        self.assertIn("MoodSummary(", output)
        self.assertIn("period_start=2025-11-06", output)
        self.assertIn("average=6.50", output)

# Testing that group_by_period rejects invalid period_type.
# If someone calls group_by_period with a wrong period_type e.g. year instead of days/weeks/months, the function should raise a ValueError.
# If no error happens; then it means the test has failed and error handling is not working.
# If error is raised; it means the test has passed and error handling is working.
    def test_group_by_period_invalid_type(self):
        logs = fake_log_data()
        with self.assertRaises(ValueError):
            group_by_period(logs, "year")
            # Above is an invalid period_type; as we only have days, weeks and months period_types in our code.



# Testing daily summaries: grouping by date and calculating stats
# When we give summarise_daily_mood some fake logs across 3 days; it returns 3 daily summaries.
# For the first day (with ratings 5 and 8), it correctly calculates count, min, max and average of ratings.
# However, the test fails if any of the above are wrong
    def test_summarise_daily_mood(self):
        mood_logs = fake_log_data()

        daily = summarise_daily_mood(mood_logs)

        # We expect 3 different days in our fake data
        self.assertEqual(len(daily), 3)
        for item in daily:
            self.assertIsInstance(item, MoodSummary)

        # First day has ratings 5 and 8 → average 6.5, min 5, max 8, count 2
        first_day = daily[0]
        self.assertEqual(first_day.count, 2)
        self.assertEqual(first_day.minimum, 5)
        self.assertEqual(first_day.maximum, 8)
        self.assertEqual(first_day.average, (5 + 8) / 2)



# Testing weekly and monthly summaries "return at least one MoodSummary" without crashing
# Fails when either the list is empty, the first item is not a MoodSummary or Python throws an exception
    def test_summarise_weekly_and_monthly(self):
        mood_logs = fake_log_data()

        weekly = summarise_weekly_mood(mood_logs)
        monthly = summarise_monthly_mood(mood_logs)

        # Checks that number of summaries equals or is greater than 1
        self.assertGreaterEqual(len(weekly), 1)
        self.assertGreaterEqual(len(monthly), 1)
        # Checking the first item is a MoodSummary and not for example a dictionary or a string
        self.assertIsInstance(weekly[0], MoodSummary)
        self.assertIsInstance(monthly[0], MoodSummary)



# Testing that code does not crash when there are no mood logs
# Test passes if given no logs; all three functions return [] and does not crash
# Fails when any of the three returns something else or raises an error
    def test_summaries_empty_input(self):
        empty = []

        daily = summarise_daily_mood(empty)
        weekly = summarise_weekly_mood(empty)
        monthly = summarise_monthly_mood(empty)

        self.assertEqual(daily, [])
        self.assertEqual(weekly, [])
        self.assertEqual(monthly, [])



# Testing that build_time_series matches the MoodSummary objects.
# Passes when build_time_series returns two lists; dates and averages
# and both lists are the same length.
# Passes if all the dates and averages line up perfectly with the summaries; otherwise test fails.
    def test_build_time_series_matches_summaries(self):
        mood_logs = fake_log_data()
        daily = summarise_daily_mood(mood_logs)

        dates, averages = build_time_series(daily)


        # The number of dates and averages should be the number of summaries, otherwise test fails
        self.assertEqual(len(dates), len(daily))
        self.assertEqual(len(averages), len(daily))

        # Each position should match the summary
        # The date/average at position i, must be exactly the same as the date/average in the summary at position i.
        for i, summary in enumerate(daily):
            self.assertEqual(dates[i], summary.period_start)
            self.assertEqual(averages[i], summary.average)



# Testing that build_time_series works with empty list (no summaries)
# Test passes if build_tim_series runs without crashing and dates/averages are returned as empty.
# Test fails if an error raises or dates/averages are returned anything other than empty.
    def test_build_time_series_empty(self):
        dates, averages = build_time_series([])

        # Checks that dates and averages are empty lists
        self.assertEqual(dates, [])
        self.assertEqual(averages, [])



    # Testing slice_logs_for_display: sorts newest dates first and uses the limit correctly
    # Test passes if slice_logs_for_display runs without crashing
    # and return a list that has exactly 2 items (limit=2), is sorted so that the first item is the newest
    # and all ratings are between 1 and 10
    # Test fails if any of the above is wrong
    def test_slice_logs_for_display_sort_and_limit(self):

        #fake list og mood logs that are not in the order of newest first (newest is the last)
        mood_logs = [
            {"timestamp": datetime(2025, 8, 9, 9, 30), "rating": 5, "keywords": "tired", "user_id": 1},
            {"timestamp": datetime(2025, 8, 9, 9, 0), "rating": 8, "keywords": "happy", "user_id": 1},
            {"timestamp": datetime(2025, 8, 14, 16, 0), "rating": 2, "keywords": "sad", "user_id": 1},
        ]

        mood_history = slice_logs_for_display(mood_logs, limit=2)

        # Only 2 items returned
        self.assertEqual(len(mood_history), 2)

        # First item should be the newest timestamp (2025-8-14 16:00)
        self.assertEqual(mood_history[0]["timestamp"], datetime(2025, 8, 14, 16, 0))

        # Ratings should be between 1 and 10
        for row in mood_history:
            self.assertGreaterEqual(row["rating"], 1)
            self.assertLessEqual(row["rating"], 10)



# Testing that slice_logs_for_display handles missing keywords using .get
# Even if the original log had no "keywords" fields; the output row should still always have "keywords" in it with values None.
# It makes all output rows have the same shape
# So the rest of the program e.g. view screen; can safely do row ["keywords"] without crashing
# Test passes if slice_logs_for_display runs without crashing with no input keywords, mood_history has exactly one item, the first item has a "keywords" key and the field says None.
# It fails if any of the above is different/wrong
    def test_slice_logs_for_display_missing_keywords(self):
        mood_logs = [
            {
                "timestamp": datetime(2025, 7, 17, 15, 0),
                "rating": 5,
                # no "keywords" here on purpose
                "user_id": 1,
            }
        ]

        mood_history = slice_logs_for_display(mood_logs, limit=1)

        # Number of items the function returns
        self.assertEqual(len(mood_history), 1)

        # Getting the first log in the returned list
        row = mood_history[0]

        # Making sure the "keywords" key, exists; that the dictionary has a field called "keywords"
        self.assertIn("keywords", row)
        self.assertIsNone(row["keywords"])




if __name__ == "__main__":
    unittest.main()