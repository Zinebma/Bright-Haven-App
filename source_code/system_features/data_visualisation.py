# Importing libraries necessary for graphing, figure customisation, and colour randomisation
import matplotlib.pyplot as plt
import seaborn as sns
import random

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
