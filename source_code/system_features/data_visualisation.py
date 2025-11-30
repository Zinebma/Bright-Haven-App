# Importing libraries necessary for graphing, figure customisation, and colour randomisation
import matplotlib.pyplot as plt
import seaborn as sns
import random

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
