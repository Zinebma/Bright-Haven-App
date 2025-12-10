from datetime import datetime
from system_features.data_visualisation import MoodVisualisation

# Testing the monthly graph with a larger set of dates than necessary
# monthly_dates = [
#     datetime(2025, 12, 4),
#     datetime(2025, 11, 30),
#     datetime(2025, 8, 1),
#     datetime(2025, 7, 1),
#     datetime(2025, 6, 1),
#     datetime(2025, 5, 1),
#     datetime(2025, 4, 1),
#     datetime(2025, 3, 1),
#     datetime(2025, 2, 1),
#     datetime(2025, 1, 1),
#     datetime(2024, 1, 1),
#     datetime(2024, 2, 1),
#     datetime(2024, 3, 1),
#     datetime(2024, 4, 1),
#     datetime(2024, 5, 1),
#     datetime(2024, 6, 1),
#     datetime(2024, 7, 1),
#     datetime(2024, 8, 1),
#     datetime(2023, 1, 1),
#     datetime(2023, 1, 1),
#     datetime(2023, 2, 1),
#     datetime(2023, 3, 1),
#     datetime(2023, 4, 1),
#     datetime(2023, 5, 1),
#     datetime(2023, 6, 1),
#     datetime(2023, 7, 1),
#     datetime(2023, 8, 1)
# ]
#
# monthly_moods =  [1,2,3,4,5,6,7,8,9,10,1,2,3,4,5,6,8,9,1,1,1,1,1,1,1,1,1]
#
# graph = MoodVisualisation()
# graph.plot_monthly_average(monthly_dates, monthly_moods)
#
# # Testing last seven days method with more dates than needed - successfully plotted only the last 7 days
# last_7_dates = [
#     datetime(2025, 11, 29),
#     datetime(2025, 11, 30),
#     datetime(2025, 12, 1),
#     datetime(2025, 12, 2),
#     datetime(2025, 12, 3),
#     datetime(2025, 12, 4),
#     datetime(2025, 12, 5),
#     datetime(2025, 12, 6),
#     datetime(2025, 12, 7),
#     datetime(2025,12,8)
# ]
#
# last_7_moods = [1,2,3,4,5,6,7,8,9,10]
#
# graph = MoodVisualisation()
# graph.last_seven_days(last_7_dates, last_7_moods)
#
# # Testing last thirty days method with more dates than needed - successfully plotted only the last 30 days
# last_30_dates = [
#     datetime(2025,12,8),
#     datetime(2025,12,7),
#     datetime(2025,12,6),
#     datetime(2025,12,5),
#     datetime(2025,12,4),
#     datetime(2025,12,3),
#     datetime(2025,12,2),
#     datetime(2025,12,1),
#     datetime(2025,11,30),
#     datetime(2025,11,29),
#     datetime(2025,11,28),
#     datetime(2025,11,27),
#     datetime(2025,11,26),
#     datetime(2025,11,25),
#     datetime(2025,11,24),
#     datetime(2025,11,23),
#     datetime(2025,11,22),
#     datetime(2025,11,21),
#     datetime(2025,11,20),
#     datetime(2025,11,19),
#     datetime(2025,11,18),
#     datetime(2025,11,17),
#     datetime(2025,11,16),
#     datetime(2025,11,15),
#     datetime(2025,11,14),
#     datetime(2025,11,13),
#     datetime(2025,11,12),
#     datetime(2025,11,11),
#     datetime(2025,11,10),
#     datetime(2025,11,9),
#     datetime(2025,11,8),
#     datetime(2025,11,7),
#     datetime(2025,11,6),
#     datetime(2025,11,5),
#     datetime(2025,11,4),
#     datetime(2025,11,3),
#     datetime(2025,11,2),
#     datetime(2025,11,1)
# ]
#
# last_30_moods = [1,2,3,4,5,6,7,8,9,10,1,2,3,4,5,6,7,8,9,10,1,2,3,4,5,6,7,8,9,10,1,2,3,4,5,6,7,8]
#
# graph = MoodVisualisation()
# graph.last_thirty_days(last_30_dates, last_30_moods)

# Testing what the 30 days graph looks like with only a few data points
# few_last_30_days_dates = [
#     datetime(2025, 12, 8),
#     datetime(2025, 11, 30),
#     datetime(2025, 12, 1),
# ]
#
# few_last_30_days_moods = [1,2,3]
#
# graph = MoodVisualisation()
# graph.last_thirty_days(few_last_30_days_dates,few_last_30_days_moods)
#
# # Testing what the 7 days graph looks like with only a few data points
# few_last_7_days_dates = [
#     datetime(2025, 12, 8),
#     datetime(2025, 11, 2),
#     datetime(2025, 12, 4),
# ]
#
# few_last_7_days_moods = [1,2,3]
#
# graph = MoodVisualisation()
# graph.last_seven_days(few_last_7_days_dates,few_last_7_days_moods)