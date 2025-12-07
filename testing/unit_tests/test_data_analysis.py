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
        "rating": 4,
        "keywords": "tired",
        "user_id": 1,
        },

        {
        "timestamp": datetime(2025, 8, 12, 9, 0),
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