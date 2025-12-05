import unittest
from datetime import datetime
from system_features.data_visualisation import MoodVisualisation

class TestMoodVisualisation(unittest.TestCase):

    def test_empty_data(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([],[])

    def test_wrong_lengths(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([datetime(2025, 11, 5), datetime(2025, 12, 1), datetime(2025, 12, 2), datetime(2025, 12, 3), datetime(2025, 11, 4)],[1,3,4,5])

    def test_string_numeric_mood(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([datetime(2025, 11, 5), datetime(2025, 12, 1)], ["1", "2"])

    def test_string_nonnumeric_mood(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([datetime(2025, 11, 5), datetime(2025, 12, 1)], ["happy", "sad"])

    def test_string_dates(self):
        graph = MoodVisualisation()
        with self.assertRaises(TypeError):
            graph.plotting_validation(["2025-01-01", "01-02-2025"], [1,2])

    def test_mood_upper_out_of_range(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([datetime(2025, 11, 5)], [11])

    def test_mood_lower_out_of_range(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([datetime(2025, 11, 5)], [0])

    def test_mood_negative_out_of_range(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.plotting_validation([datetime(2025, 11, 5)], [-1])

    def test_no_data_in_last_7_days(self):
        graph = MoodVisualisation()
        with self.assertRaises(ValueError):
            graph.last_seven_days([datetime(2025, 11, 5),
                                   datetime(2025, 11, 4),datetime(2025, 11, 3) ],
                                  [1,2,3])

    # def test_no_data_in_last_7_days_lower_edge_case(self):
    #     graph = MoodVisualisation()
    #     with self.assertRaises(ValueError):
    #         graph.last_seven_days([datetime(2025, 11, 29)],[1])
    #
    # def test_no_data_in_last_30_days(self):
    #     graph = MoodVisualisation()
    #     with self.assertRaises(ValueError):
    #         graph.last_seven_days([datetime(2025, 11, 5),
    #                                datetime(2025, 11, 4),datetime(2025, 11, 3) ],
    #                               [1,2,3])

if __name__ == "__main__":
    unittest.main()