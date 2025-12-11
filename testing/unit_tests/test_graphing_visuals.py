from datetime import date
from system_features.data_visualisation import MoodVisualisation

# This file is being used to test the visuals of graphs plotted
# It is created with the intention of at least some correct data being used, to view the graphs and how the styling looks

# Testing the monthly graph with a larger set of dates than necessary
# monthly_dates = [
#     date(2025, 12, 4),
#     date(2025, 11, 30),
#     date(2025, 8, 1),
#     date(2025, 7, 1),
#     date(2025, 6, 1),
#     date(2025, 5, 1),
#     date(2025, 4, 1),
#     date(2025, 3, 1),
#     date(2025, 2, 1),
#     date(2025, 1, 1),
#     date(2024, 1, 1),
#     date(2024, 2, 1),
#     date(2024, 3, 1),
#     date(2024, 4, 1),
#     date(2024, 5, 1),
#     date(2024, 6, 1),
#     date(2024, 7, 1),
#     date(2024, 8, 1),
#     date(2023, 1, 1),
#     date(2023, 1, 1),
#     date(2023, 2, 1),
#     date(2023, 3, 1),
#     date(2023, 4, 1),
#     date(2023, 5, 1),
#     date(2023, 6, 1),
#     date(2023, 7, 1),
#     date(2023, 8, 1)
# ]
#
# monthly_moods =  [1,2,3,4,5,6,7,8,9,10,1,2,3,4,5,6,8,9,1,1,1,1,1,1,1,1,1]
#
# graph = MoodVisualisation()
# graph.plot_monthly_average(monthly_dates, monthly_moods)
#
# # Testing last seven days method with more dates than needed - successfully plotted only the last 7 days
# last_7_dates = [
#     date(2025, 11, 29),
#     date(2025, 11, 30),
#     date(2025, 12, 1),
#     date(2025, 12, 2),
#     date(2025, 12, 3),
#     date(2025, 12, 4),
#     date(2025, 12, 5),
#     date(2025, 12, 6),
#     date(2025, 12, 7),
#     date(2025,12,8)
# ]
#
# last_7_moods = [1,2,3,4,5,6,7,8,9,10]
#
# graph = MoodVisualisation()
# graph.last_seven_days(last_7_dates, last_7_moods)
#
# # Testing last thirty days method with more dates than needed - successfully plotted only the last 30 days
# last_30_dates = [
#     date(2025,12,8),
#     date(2025,12,7),
#     date(2025,12,6),
#     date(2025,12,5),
#     date(2025,12,4),
#     date(2025,12,3),
#     date(2025,12,2),
#     date(2025,12,1),
#     date(2025,11,30),
#     date(2025,11,29),
#     date(2025,11,28),
#     date(2025,11,27),
#     date(2025,11,26),
#     date(2025,11,25),
#     date(2025,11,24),
#     date(2025,11,23),
#     date(2025,11,22),
#     date(2025,11,21),
#     date(2025,11,20),
#     date(2025,11,19),
#     date(2025,11,18),
#     date(2025,11,17),
#     date(2025,11,16),
#     date(2025,11,15),
#     date(2025,11,14),
#     date(2025,11,13),
#     date(2025,11,12),
#     date(2025,11,11),
#     date(2025,11,10),
#     date(2025,11,9),
#     date(2025,11,8),
#     date(2025,11,7),
#     date(2025,11,6),
#     date(2025,11,5),
#     date(2025,11,4),
#     date(2025,11,3),
#     date(2025,11,2),
#     date(2025,11,1)
# ]
#
# last_30_moods = [1,2,3,4,5,6,7,8,9,10,1,2,3,4,5,6,7,8,9,10,1,2,3,4,5,6,7,8,9,10,1,2,3,4,5,6,7,8]
#
# graph = MoodVisualisation()
# graph.last_thirty_days(last_30_dates, last_30_moods)


#
# # Testing what the 30 days graph looks like with only a few data points
# few_last_30_days_dates = [
#     date(2025, 11, 21),
#     date(2025, 12, 2),
#     date(2025, 12, 7),
# ]
#
# few_last_30_days_moods = [1,2,3]
#
# graph = MoodVisualisation()
# graph.last_thirty_days(few_last_30_days_dates,few_last_30_days_moods)

# Testing what the 7 days graph looks like with only a few data points
# few_last_7_days_dates = [
#     date(2025, 12, 8),
#     date(2025, 12, 2),
#     date(2025, 12, 4),
# ]
#
# few_last_7_days_moods = [1,2,3]
#
# graph = MoodVisualisation()
# graph.last_seven_days(few_last_7_days_dates,few_last_7_days_moods)