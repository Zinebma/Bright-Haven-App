# Importing libraries necessary for graphing, figure customisation, and colour randomisation
from matplotlib import pyplot as plt, dates as mdates, colors as mcolors

import seaborn as sns
import random
from datetime import datetime

# Using the seaborn package here to set some global styles: grid style, general sizing, font, and font weight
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

    bar_colour_pairs = [
    ("#C2185B", "#FFC1CC"),
    ("#FF5722", "#FFD8B1"),
    ("#6A1B9A", "#E3C9FF"),
    ("#009688", "#C9FFE5"),
    ("#0277BD", "#B3E5FF"),
    ("#7B1FA2", "#D6C9FF")
]

    # Constructor of the class - setting the bar graph colour to a standard pink, setting a consistent figure sizing
    def __init__(self, fig_size=(10,5), bar_colour="#FF6B9A"):
        self.fig_size = fig_size
        self.bar_colour = bar_colour

    # Creating a method for graphing/visualising the last 7 days of entries
    def last_seven_days(self, data):

        # Creating empty lists for dates (X) and mood_values (Y)
        dates = []
        mood_values = []

        # Using a for loop to add all data to its respective list
        for row in data:
            dates.append(row[0])
            mood_values.append(row[1])

        # This randomises the colouring pair for the graph each time the method is run
        line_colour, fill_colour = random.choice(self.colour_pairs)

        # Setting the figure size
        plt.figure(figsize=self.fig_size)
        # Plotting the dates on the X axis, and mood values on the Y axis
        # Setting a star marker type and size, a dashed line style, and setting the line colour from above
        plt.plot(dates, mood_values, marker='*', markersize=15,linestyle='--', color=line_colour)
        # Setting the title and making the size larger
        plt.title("Last 7 Days", fontsize=20)
        # Adding axes labels - using labelpad to move the axes labels further away from the grid lines
        plt.xlabel("Date", labelpad=20)
        plt.ylabel("Mood Rating")
        # This creates the shaded colour below the line in the randomised colour and setting a transparency with alpha
        plt.fill_between(dates, mood_values,  color=fill_colour, alpha=0.3)
        # Setting a rotation to the tick labels for readability, and styling the text
        plt.xticks(rotation=45, fontsize=10, fontweight='bold')
        # Setting a range to ensure each mood value (1-10) is represented on the graph + styling
        plt.yticks(range(1, 11, 1), fontsize=12, fontweight='bold')
        # Using tight layout to confidently ensure that all spacing on graph is readable
        plt.tight_layout()
        # This shows the graph to the user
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

        # Setting the figure size
        plt.figure(figsize=self.fig_size)
        # Setting a diamond marker with a smaller size for visibility with more time points
        # Setting line style and colour as previously
        plt.plot(dates, mood_values, marker='d', markersize=8,linestyle='--', color=line_colour)
        # Setting plot title and labels, using pad to bring the title up and away from the grid
        plt.title("Last 30 Days", fontsize=20, pad=20)
        plt.xlabel("Date", labelpad=20)
        plt.ylabel("Mood Rating")

        plt.gca().xaxis.set_major_locator(mdates.DayLocator(interval=3))
        plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%d-%m-%Y'))

        # This creates the shaded colour below the line in the randomised colour
        plt.fill_between(dates, mood_values,  color=fill_colour, alpha=0.3)
        plt.xticks(rotation=45, fontsize=10, fontweight='bold')
        plt.yticks(range(1, 11, 1), fontsize=12, fontweight='bold')
        plt.tight_layout()
        plt.show()

    def plot_monthly_average(self, data):

        months = []
        mood_values = []

        for row in data:
            months.append(row[0].strftime("%b"))
            mood_values.append(row[1])

        light_colour, base_colour = random.choice(self.bar_colour_pairs)

        colour_heat_map = mcolors.LinearSegmentedColormap.from_list("muted_shade", [light_colour, base_colour])
        colours = [colour_heat_map(mood / 10) for mood in mood_values]
        bars = plt.bar(months, mood_values, color=colours)
        plt.title("Monthly Average Mood", fontsize=20, pad=20)
        plt.xlabel("Month", fontsize=20)
        plt.xlabel("Month")
        plt.ylabel("Average Mood")
        plt.bar_label(bars, labels=[f"{v:.1f}" for v in mood_values], padding=3, fontsize=10, weight='bold')
        plt.yticks(range(1,11,1))  # mood scale from 0 to 10
        plt.show()

    def plotting_validation(self, data):
        if not data:
            raise ValueError("Sorry - no data is available for plotting.")

        for row in data:
            if not isinstance(row, (list, tuple)) or len(row) != 2:
                raise ValueError(f"Invalid row format.")

            date, mood = row

            if not isinstance(date, datetime):
                raise TypeError(f"Date must be a datetime object.")

            try:
                mood = int(mood)
            except (ValueError, TypeError):
                raise ValueError(f"Mood value must be an integer.")

            if not (1 <= mood <= 10):
                raise ValueError("Mood value out of range (1–10).")


graph = MoodVisualisation()
graph.plot_monthly_average([
            (datetime(2025, 1, 1), 1.5),
            (datetime(2025, 2, 1), 3),
            (datetime(2025, 3, 1), 5.7),
            (datetime(2025, 4, 1), 10),
            (datetime(2025, 5, 1), 2.6),
            (datetime(2025, 6, 1), 7),
            (datetime(2025, 7, 1), 4),
            (datetime(2025, 8, 1), 8),
            (datetime(2025, 9, 1), 9),
            (datetime(2025, 10, 1), 10)
        ])