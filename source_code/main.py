import tkinter as tk
# import the elements
from source_code.system_features.data_analysis import run_data_analysis
from source_code.system_features.data_visualisation import MoodVisualisation
from source_code.features.activity_recommender import ActivityRecommender

class WellnessUI(tk.Tk):
    def __init__(self):
        super().__init__()

        self.current_user_id = None  # Will be set by login logic
        # For quick local testing (no login yet):
        self.current_user_id = 1

        self.recommender = ActivityRecommender()
        self.title("Mind Haven")
        self.geometry("1000x800")
        self.configure(bg="#f0f4f8")


        # THEMES
        self.themes = {
            "Mystic Orchid": {
                "sidebar_bg": "#5e3a63",   # deep orchid purple
                "button_bg": "#b388c9",    # soft lavender mauve
                "content_bg": "white",     # clean white
                "text_fg": "#5e3a63",      # matching orchid tone
                "active_bg": "#7a4a7a",    # darker mauve
                "active_fg": "white"
            },
            "Golden Horizon": {
                "sidebar_bg": "#E07A5F",   # muted terracotta
                "button_bg": "#F2CC8F",    # soft golden beige
                "content_bg": "#FFF8F0",   # warm off‑white
                "text_fg": "#6D3B2E",      # earthy brown
                "active_bg": "#d89b5c",    # deeper golden tone
                "active_fg": "white"
            },
            "Sea Breeze": {
                "sidebar_bg": "#2E5A88",   # deep ocean blue
                "button_bg": "#76B5C5",    # aqua teal
                "content_bg": "#F0F9FF",   # pale sky blue
                "text_fg": "#1C3D5A",      # navy
                "active_bg": "#3a6a99",    # darker blue
                "active_fg": "white"
            },
            # i have adjusted these colours to be more readable
            "Serenity Glow": {
                "sidebar_bg": "#E6A9B8",   # deeper rose for contrast with white text
                "button_bg": "#F7C6D0",    # balanced pastel pink
                "content_bg": "#FFF5F7",   # slightly warmer off‑white
                "text_fg": "#5A2E36",      # darker plum for strong text contrast
                "active_bg": "#D98BA5",    # deeper rose for active state
                "active_fg": "white"
            },
            "Tranquility": {
                "sidebar_bg": "#2C6975",   # deep teal
                "button_bg": "#68B0AB",    # seafoam green
                "content_bg": "#EAF6F6",   # pale aqua
                "text_fg": "#144552",      # dark teal
                "active_bg": "#3a7d85",    # darker teal
                "active_fg": "white"
            },
            "Midnight Calm": {
                "sidebar_bg": "#2D3142",   # deep indigo‑grey
                "button_bg": "#4F5D75",    # slate blue
                "content_bg": "#EAE8FF",   # pale lavender
                "text_fg": "#1B1B2F",      # near‑black navy
                "active_bg": "#3a4055",    # darker slate
                "active_fg": "white"
            },
            "Mint Fresh": {
                "sidebar_bg": "#3D7068",   # forest mint
                "button_bg": "#A3D9A5",    # fresh mint green
                "content_bg": "#F6FFF8",   # white with green tint
                "text_fg": "#2E4A3F",      # dark green
                "active_bg": "#7bbf85",    # deeper mint
                "active_fg": "white"
            }
        }

        self.current_theme = "Mystic Orchid"  # Default theme

        # Sidebar frame
        self.sidebar = tk.Frame(self, bg=self.themes[self.current_theme]["sidebar_bg"], width=200)
        self.sidebar.pack(side="left", fill="y")

        # Main content frame
        self.content = tk.Frame(self, bg=self.themes[self.current_theme]["content_bg"])
        self.content.pack(side="right", expand=True, fill="both")

        # Sidebar title
        self.title_label = tk.Label(
            self.sidebar,
            text="✨ Bright Haven ✨",
            font=("Helvetica", 16, "bold"),
            bg=self.themes[self.current_theme]["sidebar_bg"],
            fg="white",
            pady=20
        )
        self.title_label.pack()

        # Button style
        theme = self.themes[self.current_theme]
        self.button_style = {
            "font": ("Helvetica", 12, "bold"),
            "bg": theme["button_bg"],
            "fg": "white",
            "activebackground": theme["active_bg"],
            "activeforeground": theme["active_fg"],
            "relief": "flat",
            "width": 20,
            "height": 2
        }

        # Features
        features = [
            ("User Login 🔑", "User Login"),
            ("Diary Log 📖 ", "Diary Log"),
            ("Mood Tracker 📊 ", "Mood Tracker"),
            ("Activity Recommender 🎲 ", "Activity Recommender"),
            ("Motivation Feature 💡 ", "Motivation Feature"),
            ("Close App ❌ ", "Close App")
        ]

        # Buttons with Mood Tracker wired to analysis + visualisation
        self.feature_buttons = []
        for text, feature in features:
            if feature == "Mood Tracker":
                action = self.open_mood_tracker
            elif feature == "Activity Recommender":
                action = self.open_activity_recommender  # NEW
            elif feature == "Close App":
                action = self.quit
            else:
                action = (lambda f=feature: self.show_placeholder(f))
            btn = tk.Button(self.sidebar, text=text, command=action, **self.button_style)
            btn.pack(pady=5)
            self.feature_buttons.append(btn)

        # Theme selector label
        self.theme_label = tk.Label(
            self.sidebar,
            text="Theme:",
            font=("Helvetica", 12, "bold"),
            bg=theme["sidebar_bg"],
            fg="white"
        )
        self.theme_label.pack(pady=(20, 5))

        # Theme dropdown
        self.theme_var = tk.StringVar(value=self.current_theme)
        self.theme_menu = tk.OptionMenu(self.sidebar, self.theme_var, *self.themes.keys(), command=self.change_theme)
        self.theme_menu.config(
            font=("Helvetica", 12),
            bg=theme["button_bg"],
            fg="white",
            activebackground=theme["sidebar_bg"]
        )
        self.theme_menu["menu"].config(bg="white")
        self.theme_menu.pack(pady=5)

        # Default welcome screen
        self.show_welcome()

    def open_mood_tracker(self):
        theme = self.themes[self.current_theme]

        # 1. Check we have a logged-in user
        if self.current_user_id is None:
            for widget in self.content.winfo_children():
                widget.destroy()
            tk.Label(
                self.content,
                text="Please log in to see your mood graphs.",
                font=("Helvetica", 16),
                bg=theme["content_bg"],
                fg=theme["text_fg"]
            ).pack(expand=True)
            return

        # Clear content area
        for widget in self.content.winfo_children():
            widget.destroy()

        # Call run_data_analysis(user_id)
        results = run_data_analysis(self.current_user_id)
        graph_dates = results.get("graph_dates", [])
        graph_averages = results.get("graph_averages", [])

        # 2. Handle empty data safely
        if not graph_dates or not graph_averages:
            tk.Label(
                self.content,
                text="No mood data available yet. Please add some diary/mood logs.",
                font=("Helvetica", 14),
                bg=theme["content_bg"],
                fg=theme["text_fg"]
            ).pack(expand=True)
            return

        # 3. Show headers
        tk.Label(
            self.content,
            text="Mood Tracker",
            font=("Helvetica", 20, "bold"),
            bg=theme["content_bg"],
            fg=theme["text_fg"],
            pady=10
        ).pack()

        tk.Label(
            self.content,
            text="Visualising your recent mood trends.",
            font=("Helvetica", 14),
            bg=theme["content_bg"],
            fg=theme["text_fg"],
            pady=5
        ).pack()

        # 4. Visualise safely with try-except
        visualiser = MoodVisualisation()
        try:
            visualiser.last_thirty_days(graph_dates, graph_averages)
        except ValueError:
            tk.Label(
                self.content,
                text="Mood data exists but could not be plotted.",
                font=("Helvetica", 14),
                bg=theme["content_bg"],
                fg=theme["text_fg"]
            ).pack(expand=True)

    def open_activity_recommender(self):
        theme = self.themes[self.current_theme]
        for widget in self.content.winfo_children():
            widget.destroy()

        tk.Label(
            self.content,
            text="Activity Recommender",
            font=("Helvetica", 20, "bold"),
            bg=theme["content_bg"],
            fg=theme["text_fg"],
            pady=10
        ).pack()

        # Mood rating entry
        tk.Label(
            self.content,
            text="Enter your mood rating (1–10):",
            font=("Helvetica", 14),
            bg=theme["content_bg"],
            fg=theme["text_fg"]
        ).pack(pady=5)

        mood_var = tk.StringVar()
        tk.Entry(self.content, textvariable=mood_var).pack(pady=5)

        # Favourite checkbox
        fav_var = tk.BooleanVar()
        tk.Checkbutton(
            self.content,
            text="Mark as favourite",
            variable=fav_var,
            bg=theme["content_bg"],
            fg=theme["text_fg"]
        ).pack(pady=5)

        result_label = tk.Label(
            self.content,
            text="",
            font=("Helvetica", 14),
            bg=theme["content_bg"],
            fg=theme["text_fg"]
        )
        result_label.pack(pady=10)

        # Create the Save button
        save_btn = tk.Button(
            self.content,
            text="Save Activity",
            state="disabled",
            **self.button_style
        )
        save_btn.pack(pady=5)

        def get_activity():
            try:
                rating = int(mood_var.get())
                activity = self.recommender.suggest_for_mood(rating)
                result_label.config(
                    text=f"Suggested: {activity['activity']} ({activity['type']})"
                )
                if rating < 1 or rating > 10:
                    result_label.config(text="Please enter a number between 1 and 10.")
                    return  # stop further execution

                # Enable the save button and set its command
                def save_activity():
                    self.recommender.save_activity(
                        user_id=self.current_user_id,
                        activity=activity,
                        favourite=fav_var.get()
                    )
                    result_label.config(text=f"Saved: {activity['activity']}")
                    save_btn.config(state="disabled")  # optional: disable after saving

                save_btn.config(state="normal", command=save_activity)

            except ValueError:
                result_label.config(text="Please enter a valid number between 1 and 10.")


        tk.Button(
            self.content,
            text="Get Activity",
            command=get_activity,
            **self.button_style
        ).pack(pady=5)

        def view_saved():
            saved = self.recommender.view_saved(self.current_user_id)
            text = "\n".join(
                [
                    f"- {a.get('activity', 'Unspecified activity')} "
                    f"({a.get('type') or a.get('activity_type', 'unknown')})"
                    for a in saved
                ]
            ) or "No saved activities yet."
            result_label.config(text=text)

        tk.Button(
            self.content,
            text="View Saved Activities",
            command=view_saved,
            **self.button_style
        ).pack(pady=5)

    def show_welcome(self):
        for widget in self.content.winfo_children():
            widget.destroy()

        theme = self.themes[self.current_theme]

        tk.Label(
            self.content,
            text="Welcome to Bright Haven",
            font=("Helvetica", 28, "bold"),
            bg=theme["content_bg"],
            fg=theme["text_fg"],
            pady=40
        ).pack()

        tk.Label(
            self.content,
            text="Your space for calm, reflection, and wellness.",
            font=("Helvetica", 16),
            bg=theme["content_bg"],
            fg=theme["text_fg"],
            pady=20
        ).pack()

        tk.Label(
            self.content,
            text="Use the menu on the left to explore features like diary logging, mood tracking, and more.",
            font=("Helvetica", 14),
            bg=theme["content_bg"],
            fg=theme["text_fg"],
            wraplength=600,
            justify="center",
            pady=10
        ).pack()

    def show_placeholder(self, feature_name):
        for widget in self.content.winfo_children():
            widget.destroy()
        tk.Label(
            self.content,
            text=f"{feature_name} feature will be added here.",
            font=("Helvetica", 16),
            bg=self.themes[self.current_theme]["content_bg"],
            fg=self.themes[self.current_theme]["text_fg"]
        ).pack(expand=True)

    def change_theme(self, selected_theme):
        self.current_theme = selected_theme
        theme = self.themes[selected_theme]


        self.sidebar.config(bg=theme["sidebar_bg"])
        self.title_label.config(bg=theme["sidebar_bg"], fg="white")
        self.theme_label.config(bg=theme["sidebar_bg"], fg="white")


        for btn in self.feature_buttons:
            btn.config(
                bg=theme["button_bg"],
                fg="white",
                activebackground=theme["active_bg"],
                activeforeground=theme["active_fg"]
            )


        self.content.config(bg=theme["content_bg"])


        self.theme_menu.destroy()
        self.theme_menu = tk.OptionMenu(self.sidebar, self.theme_var, *self.themes.keys(), command=self.change_theme)
        self.theme_menu.config(
            font=("Helvetica", 12),
            bg=theme["button_bg"],
            fg="white",
            activebackground=theme["sidebar_bg"]
        )
        self.theme_menu["menu"].config(bg="white")
        self.theme_menu.pack(pady=5)

        # Refresh welcome page
        self.show_welcome()


if __name__ == "__main__":
    app = WellnessUI()
    app.mainloop()