# Importing matplotlib library for graphing - require dates for formatting and colors for setting colours
from matplotlib import pyplot as plt, dates as mdates, colors as mcolors

# Importing random and datetime (both Python native) for colour randomisation and date manipulation
import random
from datetime import datetime, timedelta

# Using matplotlib to set some global styles: grid style, general sizing, font, and font weight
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

    # Creating colour pairs for bar graphs - one colour is the base, and the other a lighter shade, and a gradient
    # will be created between the two.
    bar_colour_pairs = [
    ("#C2185B", "#FFC1CC"),
    ("#FF5722", "#FFD8B1"),
    ("#6A1B9A", "#E3C9FF"),
    ("#009688", "#C9FFE5"),
    ("#0277BD", "#B3E5FF"),
    ("#7B1FA2", "#D6C9FF")
]

    # Constructor of the class - setting consistent figure sizing
    def __init__(self, fig_size=(10,5)):
        self.fig_size = fig_size

    # Creating a method for graphing/visualising the last 7 days of entries
    def last_seven_days(self, dates, mood_values):
        # running the validation method on the inputs
        self.plotting_validation(dates, mood_values)

        # This randomises the colouring pair for the graph each time the method is run
        line_colour, fill_colour = random.choice(self.colour_pairs)

        # Using datetime to calculate seven days ago
        seven_days_ago = datetime.today() - timedelta(days=7)
        # 'Keeping' dates that are within that last seven days and sorting them
        # Zip is pairing the dates and moods together for this step
        correct_dates = [(d, m) for d, m in zip(dates, mood_values) if d >= seven_days_ago]
        correct_dates.sort(key=lambda x: x[0])
        # Raising an error if there are no dates within the last seven days
        if not correct_dates:
            raise ValueError("Sorry - no data available in the last 7 days.")

        # Splits the pairing back into 2 lists (dates and mood values) ready for plotting
        dates_to_plot, mood_to_plot = zip(*correct_dates)


        # Setting the figure size
        plt.figure(figsize=self.fig_size)
        # Plotting the dates on the X axis, and mood values on the Y axis
        # Setting a star marker type and size, a dashed line style, and setting the line colour from above
        plt.plot(dates_to_plot, mood_to_plot, marker='*', markersize=15,linestyle='--', color=line_colour)

        # Using matplotlib dates to format the date into a readable string
        ax = plt.gca()
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%d/%m/%Y'))
        # Using ticks along the x-axis where there are data points to plot
        plt.xticks(dates_to_plot)

        # Using 'spines' to set clear axes lines for the x and y
        ax.spines['left'].set_linewidth(1.5)
        ax.spines['bottom'].set_linewidth(1.5)
        # Setting the colour specifically otherwise axes colour is overwritten by the global styling
        ax.spines['left'].set_color('black')
        ax.spines['bottom'].set_color('black')
        # Adding tick lines on both axes for readability
        ax.tick_params(axis='both', which='major', length=7, width=1.5)

        # Setting the title and its font size
        plt.title("Last 7 Days", fontsize=20, pad=20)
        # Adding axes labels - using labelpad to move the axes labels further away from the grid lines
        plt.xlabel("Date", fontsize=15, labelpad=20)
        plt.ylabel("Average Mood Rating", fontsize=15,labelpad=20)
        # This creates the shaded colour below the line in the randomised colour and setting a transparency with alpha
        plt.fill_between(dates_to_plot, mood_to_plot,  color=fill_colour, alpha=0.3)
        # Setting a specific range to ensure each mood value (1-10) is represented on the graph + styling
        plt.yticks(range(1, 11, 1), fontsize=12, fontweight='bold')
        # Using tight layout to confidently ensure that all spacing on graph is readable
        plt.tight_layout()
        # This shows the graph to the user
        plt.show()

    def last_thirty_days(self, dates, mood_values):
        # Running validation on the inputs provided
        self.plotting_validation(dates, mood_values)
        # This randomises the colouring pair for the graph each time the method is run
        line_colour, fill_colour = random.choice(self.colour_pairs)
        # Using the same method as before to ensure all dates in the dates_to_plot list are within the last 30 days
        # and sorting them, raising a value if there are none in that time frame
        thirty_days_ago = datetime.today() - timedelta(days=30)
        correct_dates = [(d, m) for d, m in zip(dates, mood_values) if d >= thirty_days_ago]
        correct_dates.sort(key=lambda x: x[0])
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
        # Setting axes labels and styling
        plt.xlabel("Date", fontsize=15, labelpad=20)
        plt.ylabel("Average Mood Rating", fontsize=15, labelpad=20)
        ax = plt.gca()

        # Date formatting and setting ticks and tick lines
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%d/%m/%Y'))
        plt.xticks(dates_to_plot, rotation=45)
        ax.tick_params(axis='both', which='major', length=7, width=1.5)
        # Using 'spines' to set clear axes lines for the x and y
        ax.spines['left'].set_linewidth(1.5)
        ax.spines['bottom'].set_linewidth(1.5)
        # Setting the colour specifically otherwise axes colour is overwritten by the global styling
        ax.spines['left'].set_color('black')
        ax.spines['bottom'].set_color('black')

        # This creates the shaded colour below the line in the randomised colour
        plt.fill_between(dates_to_plot, mood_to_plot,  color=fill_colour, alpha=0.3)
        # Ensuring good styling - y labels increment in 1s, good spacing - and showing the plot
        plt.yticks(range(1, 11, 1), fontsize=12, fontweight='bold')
        plt.tight_layout()
        plt.show()

    def plot_monthly_average(self, dates, mood_values):
        # Validating inputs
        self.plotting_validation(dates, mood_values)

        # This is only 'keeping' dates within the last year
        one_year_ago = datetime.today() - timedelta(days=365)
        correct_dates = [(d, m) for d, m in zip(dates, mood_values) if d >= one_year_ago]
        correct_dates.sort(key=lambda x: x[0])
        if not correct_dates:
            raise ValueError("No data available in the last year.")

        dates_to_plot, mood_to_plot = zip(*correct_dates)

        # Cataloguing month/year combinations that have been seen
        months_seen = set(date.strftime("%Y-%m") for date in dates_to_plot)

        # If the months seen length doesn't match the plotting dates length, there must be a duplicate combination
        # Raises an error of duplicate months - these cannot be plotted
        if len(months_seen) != len(dates_to_plot):
            raise ValueError("Sorry - duplicate entries were detected.")

        # Formatting the dates nicely for this particular graph
        month_year = [date.strftime("%b %Y") for date in dates_to_plot]

        # Randomising the colour pairs and creating a gradient/heat map
        light_colour, base_colour = random.choice(self.bar_colour_pairs)
        colour_heat_map = mcolors.LinearSegmentedColormap.from_list("muted_shade", [light_colour, base_colour])
        colours = [colour_heat_map(mood / 10) for mood in mood_to_plot]

        # Plotting the graph
        plt.figure(figsize=self.fig_size)
        bars = plt.bar(month_year, mood_to_plot, color=colours)

        ax = plt.gca()
        # Using 'spines' to set clear axes lines for the x and y
        ax.spines['left'].set_linewidth(1.5)
        ax.spines['bottom'].set_linewidth(1.5)
        # Setting the colour specifically otherwise axes colour is overwritten by the global styling
        ax.spines['left'].set_color('black')
        ax.spines['bottom'].set_color('black')

        # Sorting styling for ticks, labels, bar labels, and titles
        ax.tick_params(axis='both', which='major', length=7, width=1.5)
        plt.title("Last 12 Months", fontsize=20, pad=20)
        plt.xlabel("Month", fontsize=20, labelpad=15)
        plt.ylabel("Average Mood Rating", fontsize=20, labelpad=15)
        plt.bar_label(bars, labels=[f"{v:.1f}" for v in mood_to_plot], padding=3, fontsize=10, weight='bold')
        plt.yticks(range(1,11,1))
        plt.show()

    def plotting_validation(self, dates, mood_values):
        # If there is no data passed in either input, raise an error
        if not dates or not mood_values:
            raise ValueError("Sorry - no data is available for plotting.")

        # If the there are more dates or moods entered than the other, raise an error
        if len(dates) != len(mood_values):
            raise ValueError("Sorry - number of dates and number of mood values do not match.")

        # All dates must be passed in as datetime, not strings, so a type error is raised if any are not
        for date in dates:
            if not isinstance(date, datetime):
                raise TypeError("Sorry - all dates must be datetime objects.")

        # Calculating today's date and if any dates provided are ahead of this, an error is raised
        today = datetime.today()
        if any(date > today for date in dates):
            raise ValueError("Dates cannot be in the future.")

        # Checking that all mood inputs are either integers or floats
        for mood in mood_values:
            if not isinstance(mood, (int, float)):
                raise ValueError(f"All mood values must numeric.")
        # Checking the mood inputs are within the correct range
            if not (1 <= mood <= 10):
                raise ValueError("Mood value out of range (1–10).")
