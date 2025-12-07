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
        },
    ]
