import unittest
from datetime import date, timedelta, datetime
from system_features.data_visualisation import MoodVisualisation

class TestMoodVisualisation(unittest.TestCase):
    # Testing that the constructor default does create the consistent graph sizing
    def test_figure_in_constructor(self):
        graph = MoodVisualisation()
        self.assertEqual(graph.fig_size, (10, 5))

    # Testing using empty inputs for both inputs
    def test_both_empty_data(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([],[])

    # This test should fail from length mismatch too, but testing empty dates input only
    def test_dates_empty_data(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([],[1])

    # This test should fail from length mismatch too, but testing empty moods input only
    def test_moods_empty_data(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([date(2025, 11, 5)],[])

    # Testing a length mismatch when the dates input is longer than mood value list
    def test_length_mismatch_longer_dates(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([date(2025, 11, 5),
                                       date(2025, 12, 1),
                                       date(2025, 12, 2),
                                       date(2025, 12, 3),
                                       date(2025, 11, 4)],[1,3,4,5])

    # Testing a length mismatch when the mood values input is longer than dates
    def test_length_mismatch_longer_moods(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([date(2025, 11, 5),
                                       date(2025, 12, 1)], [1, 3, 4, 5])

    # Testing entering a string integer for mood
    def test_string_integer_mood(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([date(2025, 11, 5),
                                       date(2025, 12, 1)], ["1", "2"])
    # Testing entering a string float for mood
    def test_string_float_mood(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([date(2025, 11, 5),
                                       date(2025, 12, 1)], ["0.1", "2.5"])

    # Testing entering a completely non-numeric string for mood
    def test_string_nonnumeric_mood(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([date(2025, 11, 5),
                                       date(2025, 12, 1)], ["happy", "sad"])

    # Testing entering a string for a date (instead of date)
    def test_string_dates(self):
        graph = MoodVisualisation()
        with self.assertRaises(TypeError):
            graph.plotting_validation(["2025-01-01", "01-02-2025"], [1,2])

    # Testing entering a datetime object for a date (instead of date)
    def test_datetime_dates(self):
        graph = MoodVisualisation()
        with self.assertRaises(TypeError):
            graph.plotting_validation([datetime(2025,4,1)], [1])

    # Testing edge cases of mood limits 1-10
    def test_mood_upper_edge_out_of_range(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([date(2025, 11, 5)], [11])

    def test_mood_lower_edge_out_of_range(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([date(2025, 11, 5)], [0])

    # Testing a negative mood value input
    def test_mood_negative_out_of_range(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([date(2025, 11, 5)], [-1])

    # Testing no data in last 7 days, so nothing available to plot
    def test_no_data_in_last_7_days(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.last_seven_days([date(2025, 11, 5),
                                   date(2025, 11, 4),date(2025, 11, 3) ],
                                  [1,2,3])

    # Calculating the first date that would be out of bounds and testing this
    def test_no_data_in_last_7_days_edge_case(self):
        graph = MoodVisualisation()
        seven_days_ago = date.today() - timedelta(days=8)
        print(seven_days_ago)
        with self.assertRaises(ValueError):
            graph.last_seven_days([seven_days_ago],[1])

    # Testing no data in last 30 days, so nothing available to plot
    def test_no_data_in_last_30_days(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.last_thirty_days([date(2024, 11, 5),
                                   date(2024, 11, 4),date(2024, 11, 3)],
                                  [1,2,3])

    # Calculating the first date that would be out of bounds and testing this
    def test_no_data_in_last_30_days_edge_case(self):
        graph = MoodVisualisation()
        # Calculating the first date that would be out of bounds
        thirty_days_ago = date.today() - timedelta(days=31)
        with self.assertRaises(ValueError):
            graph.last_thirty_days([thirty_days_ago],[3])

    # Testing duplicate months in plotting months function, as overlapping bars should not be allowed
    def test_duplicate_dates(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plot_monthly_average([date(2025, 11, 5),
                                        date(2025, 11, 4),
                                        date(2024,11,1)], [1,2,3])

    # Using a date very far in the future to test not allowed future dates in plotting
    def test_future_dates_(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([date(2025, 12, 10),
                                   date(2027,12,12)], [1,2])

if __name__ == "__main__":
    unittest.main()