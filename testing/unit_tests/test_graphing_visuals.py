from datetime import datetime
from system_features.data_visualisation import MoodVisualisation
dates = [
    datetime(2025, 12, 4),
    datetime(2025, 11, 30),
    datetime(2025, 8, 1),
    datetime(2025, 7, 1),
    datetime(2025, 6, 1),
    datetime(2025, 5, 1),
    datetime(2025, 4, 1),
    datetime(2025, 3, 1),
    datetime(2025, 2, 1),
    datetime(2025, 1, 1),
    datetime(2024, 1, 1),
    datetime(2024, 2, 1),
    datetime(2024, 3, 1),
    datetime(2024, 4, 1),
    datetime(2024, 5, 1),
    datetime(2024, 6, 1),
    datetime(2024, 7, 1),
    datetime(2024, 8, 1)


]

moods =  [1,2,3,4,5,6,7,8,9,10,1,2,3,4,5,6,8,9
]
graph = MoodVisualisation()
graph.plot_monthly_average(dates, moods)