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
    def last_seven_days(self, dates, mood_values):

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

    def last_thirty_days(self, dates, mood_values):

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

    def plot_monthly_average(self, dates, mood_values):

        light_colour, base_colour = random.choice(self.bar_colour_pairs)
        months = [date.strftime("%B") for date in dates]
        colour_heat_map = mcolors.LinearSegmentedColormap.from_list("muted_shade", [light_colour, base_colour])
        colours = [colour_heat_map(mood / 10) for mood in mood_values]
        bars = plt.bar(months, mood_values, color=colours)
        plt.figure(figsize=self.fig_size)
        plt.title("Monthly Average Mood", fontsize=20, pad=20)
        plt.xlabel("Month", fontsize=20)
        plt.ylabel("Average Mood")
        plt.bar_label(bars, labels=[f"{v:.1f}" for v in mood_values], padding=3, fontsize=10, weight='bold')
        plt.yticks(range(1,11,1))  # mood scale from 0 to 10
        plt.show()

    def plotting_validation(self, dates, mood_values):
        if not dates or not mood_values:
            raise ValueError("Sorry - no data is available for plotting.")

        if len(dates) != len(mood_values):
            raise ValueError("Sorry - number of dates and number of mood values do not match.")
        for date in dates:
            if not isinstance(date, datetime):
                raise TypeError(f"All dates must be datetime objects.")

        for mood in mood_values:
            if not isinstance(mood, (int, float)):
                raise ValueError(f"All mood values must numeric.")

            if not (1 <= mood <= 10):
                raise ValueError("Mood value out of range (1–10).")


graph = MoodVisualisation()
try:
    graph.plotting_validation([
            datetime(2025, 1, 1),
            datetime(2025, 2, 1),
            datetime(2025, 3, 1),
            datetime(2025, 4, 1),
            datetime(2025, 5, 1),
            datetime(2025, 6, 1),
            datetime(2025, 7, 1),
            datetime(2025, 8, 1),
            datetime(2025, 9, 1),
            datetime(2025, 10, 1)
        ], [1,2,3,4,5,6,7,8,9,10])
    graph.plot_monthly_average([
            datetime(2025, 1, 1),
            datetime(2025, 2, 1),
            datetime(2025, 3, 1),
            datetime(2025, 4, 1),
            datetime(2025, 5, 1),
            datetime(2025, 6, 1),
            datetime(2025, 7, 1),
            datetime(2025, 8, 1),
            datetime(2025, 9, 1),
            datetime(2025, 10, 1)
        ], [1,2,3,4,5,6,7,8,9,10])
except ValueError as e:
    print(f"Cannot plot data: {e}")