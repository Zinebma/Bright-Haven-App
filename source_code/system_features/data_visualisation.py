# Importing libraries necessary for graphing, figure customisation, and colour randomisation
from matplotlib import pyplot as plt, dates as mdates

import seaborn as sns
import random
from datetime import datetime

sns.set_style('whitegrid')
sns.set_context('notebook')
plt.rcParams['font.family'] = 'Comic Sans MS'
plt.rcParams['axes.titleweight'] = 'bold'
plt.rcParams['axes.labelweight'] = 'bold'



# Creating a class that will include methods to create all graph styles
class MoodVisualisation:

    # Here, I am setting pairs of colours, with the first in the pair being a darker shade of same colour
    # The first in the pair will be the line colour for line graphs
    # The second in the pair will be the fill between colour for line graphs
    colour_pairs = [("#FF6B9A", "#FFC1CC"), ("#FF8C69", "#FFD8B1"), ("#B085FF", "#E3C9FF"), ("#6CE3B0", "#C9FFE5"),
        ("#4DB3FF", "#B3E5FF"),("#A88CFF", "#D6C9FF")]

    # Constructor of the class - setting the bar graph colour to a standard pink
    def __init__(self, fig_size=(10,5), bar_colour="#FF6B9A"):
        self.fig_size = fig_size
        self.bar_colour = bar_colour

    # Creating a method for graphing/visualising the last 7 days of entries
    def last_seven_days(self, data):

        # Creating empty lists for dates (X) and mood_values (Y)
        dates = []
        mood_values = []

        # Using a for loop to add all data to the correct list
        for row in data:
            dates.append(row[0])
            mood_values.append(row[1])

        # This randomises the colouring pair for the graph each time the method is run
        line_colour, fill_colour = random.choice(self.colour_pairs)

        plt.figure(figsize=self.fig_size)
        plt.plot(dates, mood_values, marker='*', markersize=15,linestyle='--', color=line_colour)
        plt.title("Last 7 Days")
        plt.xlabel("Date", labelpad=20)
        plt.ylabel("Mood Rating")
        # This creates the shaded colour below the line in the randomised colour
        plt.fill_between(dates, mood_values,  color=fill_colour, alpha=0.3)
        plt.xticks(rotation=45, fontsize=10, fontweight='bold')
        plt.yticks(range(1, 11, 1), fontsize=12, fontweight='bold')
        plt.tight_layout()
        plt.show()

        def last_seven_days(self, data):

            # Creating empty lists for dates (X) and mood_values (Y)
            dates = []
            mood_values = []

            # Using a for loop to add all data to the correct list
            for row in data:
                dates.append(row[0])
                mood_values.append(row[1])

            # This randomises the colouring pair for the graph each time the method is run
            line_colour, fill_colour = random.choice(self.colour_pairs)

            plt.figure(figsize=self.fig_size)
            plt.plot(dates, mood_values, marker='*', markersize=15, linestyle='--', color=line_colour)
            plt.title("Last 7 Days")
            plt.xlabel("Date", labelpad=20)
            plt.ylabel("Mood Rating")
            # This creates the shaded colour below the line in the randomised colour
            plt.fill_between(dates, mood_values, color=fill_colour, alpha=0.3)
            plt.xticks(rotation=45, fontsize=10, fontweight='bold')
            plt.yticks(range(1, 11, 1), fontsize=12, fontweight='bold')
            plt.tight_layout()
            plt.show()

    def last_thirty_days(self, data):

        # Creating empty lists for dates (X) and mood_values (Y)
        dates = []
        mood_values = []

        # Using a for loop to add all data to the correct list
        for row in data:
            dates.append(row[0])
            mood_values.append(row[1])

        # This randomises the colouring pair for the graph each time the method is run
        line_colour, fill_colour = random.choice(self.colour_pairs)

        plt.figure(figsize=self.fig_size)
        plt.plot(dates, mood_values, marker='d', markersize=8,linestyle='--', color=line_colour)
        plt.title("Last 30 Days")
        plt.xlabel("Date", labelpad=20)
        plt.ylabel("Mood Rating")
        plt.gca().xaxis.set_major_locator(mdates.DayLocator(interval=3))
        plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        # This creates the shaded colour below the line in the randomised colour
        plt.fill_between(dates, mood_values,  color=fill_colour, alpha=0.3)
        plt.xticks(rotation=45, fontsize=10, fontweight='bold')
        plt.yticks(range(1, 11, 1), fontsize=12, fontweight='bold')
        plt.tight_layout()
        plt.show()

graph = MoodVisualisation()
graph.last_thirty_days([
    (datetime(2025, 1, 1), 6.4),
    (datetime(2025, 1, 2), 6.2),
    (datetime(2025, 1, 3), 6.8),
    (datetime(2025, 1, 4), 7.1),
    (datetime(2025, 1, 5), 6.9),
    (datetime(2025, 1, 6), 6.5),
    (datetime(2025, 1, 7), 6.7),
    (datetime(2025, 1, 8), 6.4),
    (datetime(2025, 1, 9), 6.3),
    (datetime(2025, 1, 10), 6.9),
    (datetime(2025, 1, 11), 7.0),
    (datetime(2025, 1, 12), 6.8),
    (datetime(2025, 1, 13), 6.6),
    (datetime(2025, 1, 14), 6.7),
    (datetime(2025, 1, 15), 6.9),
    (datetime(2025, 1, 16), 7.1),
    (datetime(2025, 1, 17), 6.8),
    (datetime(2025, 1, 18), 6.5),
    (datetime(2025, 1, 19), 6.4),
    (datetime(2025, 1, 20), 6.6),
    (datetime(2025, 1, 21), 6.7),
    (datetime(2025, 1, 22), 6.9),
    (datetime(2025, 1, 23), 7.0),
    (datetime(2025, 1, 24), 7.2),
    (datetime(2025, 1, 25), 7.1),
    (datetime(2025, 1, 26), 6.9),
    (datetime(2025, 1, 27), 6.6),
    (datetime(2025, 1, 28), 6.5),
    (datetime(2025, 1, 29), 6.7),
    (datetime(2025, 1, 30), 6.8)
])