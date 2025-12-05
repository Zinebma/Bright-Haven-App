# Importing libraries necessary for graphing, figure customisation, and colour randomisation
from matplotlib import pyplot as plt, dates as mdates, colors as mcolors, ticker as mticker

import seaborn as sns
import random
from datetime import datetime, timedelta

# Using the seaborn package here to set some global styles: grid style, general sizing, font, and font weight
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.family'] = 'Comic Sans MS'
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'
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
        # running the validation method or the inputs
        self.plotting_validation(dates, mood_values)

        # This randomises the colouring pair for the graph each time the method is run
        line_colour, fill_colour = random.choice(self.colour_pairs)

        # checking all dates provided to method are within the last 7 days and raising an error if there are none
        seven_days_ago = datetime.today() - timedelta(days=7)
        correct_dates = [(d, m) for d, m in zip(dates, mood_values) if d >= seven_days_ago]

        if not correct_dates:
            raise ValueError("No data available in the last 7 days.")

        # this splits the pairing back into 2 lists ready for plotting
        dates_to_plot, mood_to_plot = zip(*correct_dates)


        # Setting the figure size
        plt.figure(figsize=self.fig_size)
        # Plotting the dates on the X axis, and mood values on the Y axis
        # Setting a star marker type and size, a dashed line style, and setting the line colour from above
        plt.plot(dates_to_plot, mood_to_plot, marker='*', markersize=15,linestyle='--', color=line_colour)
        # Setting the title and making the size larger
        ax = plt.gca()
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%d/%m/%Y'))
        ax.xaxis.set_major_locator(mdates.DayLocator())

        ax.spines['left'].set_linewidth(1.5)  # only this plot
        ax.spines['bottom'].set_linewidth(1.5)  # only this plot
        ax.spines['left'].set_color('black')
        ax.spines['bottom'].set_color('black')
        ax.yaxis.set_ticks_position('left')  # only this plot
        ax.xaxis.set_ticks_position('bottom')  # only this plot

        plt.title("Last 7 Days", fontsize=20)
        # Adding axes labels - using labelpad to move the axes labels further away from the grid lines
        plt.xlabel("Date", labelpad=20)
        plt.ylabel("Mood Rating")
        # This creates the shaded colour below the line in the randomised colour and setting a transparency with alpha
        plt.fill_between(dates_to_plot, mood_to_plot,  color=fill_colour, alpha=0.3)
        # Setting a range to ensure each mood value (1-10) is represented on the graph + styling
        plt.yticks(range(1, 11, 1), fontsize=12, fontweight='bold')
        # Using tight layout to confidently ensure that all spacing on graph is readable
        plt.tight_layout()
        # This shows the graph to the user
        plt.show()

    def last_thirty_days(self, dates, mood_values):
        self.plotting_validation(dates, mood_values)
        # This randomises the colouring pair for the graph each time the method is run
        line_colour, fill_colour = random.choice(self.colour_pairs)
        thirty_days_ago = datetime.today() - timedelta(days=30)
        correct_dates = [(d, m) for d, m in zip(dates, mood_values) if d >= thirty_days_ago]

        if not correct_dates:
            raise ValueError("No data available in the last 30 days.")

        dates_to_plot, mood_to_plot = zip(*correct_dates)


        # Setting the figure size
        plt.figure(figsize=self.fig_size)
        # Setting a diamond marker with a smaller size for visibility with more time points
        # Setting line style and colour as previously
        plt.plot(dates_to_plot, mood_to_plot, marker='d', markersize=8,linestyle='--', color=line_colour)
        # Setting plot title and labels, using pad to bring the title up and away from the grid
        plt.title("Last 30 Days", fontsize=20, pad=20)
        plt.xlabel("Date", labelpad=20)
        plt.ylabel("Mood Rating")
        ax = plt.gca()
        if len(dates_to_plot) == 1:
            ax.set_xticks(dates_to_plot)
        else:
            ax.xaxis.set_major_locator(mticker.MaxNLocator(nbins=10))  # limits to ~10 ticks
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%d-%m-%Y'))

        # Rotate and style the labels
        for tick in ax.get_xticklabels():
            tick.set_rotation(45)
            tick.set_fontsize(10)
            tick.set_fontweight('bold')

        # This creates the shaded colour below the line in the randomised colour
        plt.fill_between(dates_to_plot, mood_to_plot,  color=fill_colour, alpha=0.3)
        plt.yticks(range(1, 11, 1), fontsize=12, fontweight='bold')
        plt.tight_layout()
        plt.show()

    def plot_monthly_average(self, dates, mood_values):
        self.plotting_validation(dates, mood_values)
        light_colour, base_colour = random.choice(self.bar_colour_pairs)
        months = [date.strftime("%B") for date in dates]
        colour_heat_map = mcolors.LinearSegmentedColormap.from_list("muted_shade", [light_colour, base_colour])
        colours = [colour_heat_map(mood / 10) for mood in mood_values]
        plt.figure(figsize=self.fig_size)
        bars = plt.bar(months, mood_values, color=colours)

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
graph.last_seven_days([
            datetime(2025, 12, 5),
            datetime(2025, 2, 1),
            datetime(2025, 3, 1),
            datetime(2025, 12, 3),
            datetime(2025, 5, 1),
            datetime(2025, 11, 20),
            datetime(2025, 10, 2),
            datetime(2025, 8, 1),
            datetime(2025, 9, 1),
            datetime(2025, 10, 1)
        ], [1,2,3,4,5,6,7,8,9,10])

