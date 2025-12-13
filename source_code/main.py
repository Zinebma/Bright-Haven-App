import tkinter as tk
import requests
from source_code.system_features.data_analysis import run_data_analysis
from source_code.system_features.data_visualisation import MoodVisualisation
from source_code.features.activity_recommender import ActivityRecommender
from source_code.features.diary_main import DiaryApp


class WellnessUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.current_user_id = 1  # temporary test user
        self.recommender = ActivityRecommender()
        self.title("Mind Haven")
        self.geometry("1000x800")
        self.configure(bg="#f0f4f8")

        self.motivation_file = "favourite_quotes.txt"
        self.diary_app = DiaryApp()
        # Themes
        self.themes = {
            "Mystic Orchid": {"sidebar_bg": "#5e3a63", "button_bg": "#b388c9", "content_bg": "white",
                              "text_fg": "#5e3a63", "active_bg": "#7a4a7a", "active_fg": "white"},
            "Golden Horizon": {"sidebar_bg": "#E07A5F", "button_bg": "#F2CC8F", "content_bg": "#FFF8F0",
                               "text_fg": "#6D3B2E", "active_bg": "#d89b5c", "active_fg": "white"},
            "Sea Breeze": {"sidebar_bg": "#2E5A88", "button_bg": "#76B5C5", "content_bg": "#F0F9FF",
                           "text_fg": "#1C3D5A", "active_bg": "#3a6a99", "active_fg": "white"},
            "Serenity Glow": {"sidebar_bg": "#E6A9B8", "button_bg": "#F7C6D0", "content_bg": "#FFF5F7",
                              "text_fg": "#5A2E36", "active_bg": "#D98BA5", "active_fg": "white"},
            "Tranquility": {"sidebar_bg": "#2C6975", "button_bg": "#68B0AB", "content_bg": "#EAF6F6",
                            "text_fg": "#144552", "active_bg": "#3a7d85", "active_fg": "white"},
            "Midnight Calm": {"sidebar_bg": "#2D3142", "button_bg": "#4F5D75", "content_bg": "#EAE8FF",
                              "text_fg": "#1B1B2F", "active_bg": "#3a4055", "active_fg": "white"},
            "Mint Fresh": {"sidebar_bg": "#3D7068", "button_bg": "#A3D9A5", "content_bg": "#F6FFF8",
                           "text_fg": "#2E4A3F", "active_bg": "#7bbf85", "active_fg": "white"},
        }

        self.current_theme = "Mystic Orchid"
        self.theme = self.themes[self.current_theme]

        # Sidebar
        self.sidebar = tk.Frame(self, bg=self.theme["sidebar_bg"], width=200)
        self.sidebar.pack(side="left", fill="y")

        # Content
        self.content = tk.Frame(self, bg=self.theme["content_bg"])
        self.content.pack(side="right", expand=True, fill="both")

        # Sidebar title
        self.title_label = tk.Label(self.sidebar, text="✨ Bright Haven ✨", font=("Helvetica", 16, "bold"),
                                    bg=self.theme["sidebar_bg"], fg="white", pady=20)
        self.title_label.pack()

        # Button style
        self.button_style = {"font": ("Helvetica", 12, "bold"), "bg": self.theme["button_bg"], "fg": "white",
                             "activebackground": self.theme["active_bg"], "activeforeground": self.theme["active_fg"],
                             "relief": "flat", "width": 20, "height": 2}

        # Sidebar buttons
        self.feature_buttons = []
        features = [
            ("Register New User 📝", "Register"),
            ("User Login 🔑", "User Login"),
            ("Diary Log 📖", "Diary Log"),
            ("Mood Tracker 📊", "Mood Tracker"),
            ("Activity Recommender 🎲", "Activity Recommender"),
            ("Motivation Feature 💡", "Motivation Feature"),
            ("Close App ❌", "Close App")
        ]

        for text, feature in features:
            if feature == "User Login":
                action = self.open_login
            elif feature == "Register":
                action = self.open_register
            elif feature == "Diary Log":
                action = self.open_diary_log
            elif feature == "Mood Tracker":
                action = self.open_mood_tracker
            elif feature == "Activity Recommender":
                action = self.open_activity_recommender
            elif feature == "Motivation Feature":
                action = self.open_motivation_feature
            elif feature == "Close App":
                action = self.quit
            else:
                action = lambda f=feature: self.show_placeholder(f)

            btn = tk.Button(self.sidebar, text=text, command=action, **self.button_style)
            btn.pack(pady=5)
            self.feature_buttons.append(btn)

        # Theme dropdown
        self.theme_var = tk.StringVar(value=self.current_theme)
        self.theme_label = tk.Label(self.sidebar, text="Theme:", font=("Helvetica", 12, "bold"),
                                    bg=self.theme["sidebar_bg"], fg="white")
        self.theme_label.pack(pady=(20, 5))
        self.theme_menu = tk.OptionMenu(self.sidebar, self.theme_var, *self.themes.keys(), command=self.change_theme)
        self.theme_menu.config(font=("Helvetica", 12), bg=self.theme["button_bg"], fg="white",
                               activebackground=self.theme["sidebar_bg"])
        self.theme_menu["menu"].config(bg="white")
        self.theme_menu.pack(pady=5)

        # Show welcome
        self.show_welcome()

    # ------------------- Registration -------------------
    def open_register(self):
        theme = self.theme
        for widget in self.content.winfo_children():
            widget.destroy()

        tk.Label(self.content, text="Register New User", font=("Helvetica", 20, "bold"),
                 bg=theme["content_bg"], fg=theme["text_fg"], pady=10).pack()

        username_var = tk.StringVar()
        password_var = tk.StringVar()
        result_label = tk.Label(self.content, text="", font=("Helvetica", 12),
                                bg=theme["content_bg"], fg="red")
        result_label.pack(pady=5)

        tk.Label(self.content, text="Username:", bg=theme["content_bg"], fg=theme["text_fg"]).pack()
        tk.Entry(self.content, textvariable=username_var).pack(pady=5)

        tk.Label(self.content, text="Password:", bg=theme["content_bg"], fg=theme["text_fg"]).pack()
        tk.Entry(self.content, textvariable=password_var, show="*").pack(pady=5)

        def gui_register():
            from config.db_utils import (
                register_user,
                login_user,
                UserAlreadyExistsError,
                UserNotFoundError,
                InvalidPasswordError,
                DatabaseConnectionError,
            )
            try:
                register_user(username_var.get(), password_var.get())
                result_label.config(text="User registered successfully!", fg="green")
            except UserAlreadyExistsError:
                result_label.config(text="Username already exists. Try another.", fg="red")
            except DatabaseConnectionError as e:
                result_label.config(text=f"Database error: {e}", fg="red")

        tk.Button(self.content, text="Register", command=gui_register, **self.button_style).pack(pady=10)

    # ------------------- Login -------------------
    def open_login(self):
        theme = self.theme
        for widget in self.content.winfo_children():
            widget.destroy()

        tk.Label(self.content, text="User Login", font=("Helvetica", 20, "bold"),
                 bg=theme["content_bg"], fg=theme["text_fg"], pady=10).pack()

        username_var = tk.StringVar()
        password_var = tk.StringVar()
        result_label = tk.Label(self.content, text="", font=("Helvetica", 12),
                                bg=theme["content_bg"], fg="red")
        result_label.pack(pady=5)

        tk.Label(self.content, text="Username:", bg=theme["content_bg"], fg=theme["text_fg"]).pack()
        tk.Entry(self.content, textvariable=username_var).pack(pady=5)

        tk.Label(self.content, text="Password:", bg=theme["content_bg"], fg=theme["text_fg"]).pack()
        tk.Entry(self.content, textvariable=password_var, show="*").pack(pady=5)

        def gui_login():
            from config.db_utils import login_user, UserNotFoundError, InvalidPasswordError, DatabaseConnectionError
            try:
                user_id = login_user(username_var.get(), password_var.get())
                self.current_user_id = user_id
                result_label.config(text="Login successful", fg="green")
            except UserNotFoundError:
                result_label.config(text="Username not found.", fg="red")
            except InvalidPasswordError:
                result_label.config(text="Invalid password.", fg="red")
            except DatabaseConnectionError as e:
                result_label.config(text=f"Database error: {e}", fg="red")

        tk.Button(self.content, text="Login", command=gui_login, **self.button_style).pack(pady=10)

    # ------------------- Diary -------------------
    def open_diary_log(self):
        theme = self.theme
        for widget in self.content.winfo_children():
            widget.destroy()

        tk.Label(self.content, text="Diary Log", font=("Helvetica", 20, "bold"),
                 bg=theme["content_bg"], fg=theme["text_fg"], pady=10).pack()

        logs = self.diary_app.view_all_diary_logs()
        if isinstance(logs, dict) and "error" in logs:
            tk.Label(self.content, text=f"Failed to load diary: {logs['error']}", bg=theme["content_bg"],
                     fg="red").pack()
            return

        for log in logs:
            text = f"{log.get('log_date', '')} - {log.get('log_title', '')}\n{log.get('log_text', '')}"
            tk.Label(self.content, text=text, font=("Helvetica", 12), bg=theme["content_bg"],
                     fg=theme["text_fg"], justify="left", anchor="w", wraplength=700, pady=5).pack(fill="x")

        # Add new entry section
        tk.Label(self.content, text="Add New Entry", font=("Helvetica", 16, "bold"), bg=theme["content_bg"]).pack(
            pady=10)
        date_var = tk.StringVar()
        title_var = tk.StringVar()
        entry_var = tk.StringVar()
        tk.Entry(self.content, textvariable=date_var, width=30).pack(pady=2)
        tk.Entry(self.content, textvariable=title_var, width=30).pack(pady=2)
        tk.Entry(self.content, textvariable=entry_var, width=50).pack(pady=2)
        result_label = tk.Label(self.content, text="", bg=theme["content_bg"], fg=theme["text_fg"])
        result_label.pack(pady=5)

        def submit_entry():
            date = date_var.get()
            title = title_var.get()
            entry = entry_var.get()
            result = self.diary_app.add_diary_entry(date, title, entry)

            if "error" in result:
                result_label.config(text=f"Error: {result['error']}")
            else:
                result_label.config(text=result["message"])
                if result["alerts"]:
                    alert_text = "\n".join(result["alerts"])
                    tk.Label(self.content, text=f"Support alerts:\n{alert_text}", bg=theme["content_bg"],
                             fg="red", wraplength=700).pack(pady=5)

        tk.Button(self.content, text="Submit Entry", command=submit_entry, **self.button_style).pack(pady=5)

    # ------------------- Mood Tracker -------------------
    def open_mood_tracker(self):
        theme = self.theme
        for widget in self.content.winfo_children():
            widget.destroy()

        results = run_data_analysis(self.current_user_id)
        graph_dates = results.get("graph_dates", [])
        graph_averages = results.get("graph_averages", [])

        if not graph_dates or not graph_averages:
            tk.Label(self.content, text="No mood data available.", font=("Helvetica", 14),
                     bg=theme["content_bg"], fg=theme["text_fg"]).pack(expand=True)
            return

        tk.Label(self.content, text="Mood Tracker", font=("Helvetica", 20, "bold"),
                 bg=theme["content_bg"], fg=theme["text_fg"], pady=10).pack()
        visualiser = MoodVisualisation()
        try:
            visualiser.last_thirty_days(graph_dates, graph_averages)
        except ValueError:
            tk.Label(self.content, text="Mood data exists but could not be plotted.", font=("Helvetica", 14),
                     bg=theme["content_bg"], fg=theme["text_fg"]).pack(expand=True)

    # ------------------- Activity Recommender -------------------
    def open_activity_recommender(self):
        theme = self.theme
        for widget in self.content.winfo_children():
            widget.destroy()

        tk.Label(self.content, text="Activity Recommender", font=("Helvetica", 20, "bold"),
                 bg=theme["content_bg"], fg=theme["text_fg"], pady=10).pack()

        tk.Label(self.content, text="Enter your mood rating (1–10):", font=("Helvetica", 14),
                 bg=theme["content_bg"], fg=theme["text_fg"]).pack(pady=5)
        mood_var = tk.StringVar()
        tk.Entry(self.content, textvariable=mood_var).pack(pady=5)

        fav_var = tk.BooleanVar()
        tk.Checkbutton(self.content, text="Mark as favourite", variable=fav_var,
                       bg=theme["content_bg"], fg=theme["text_fg"]).pack(pady=5)

        result_label = tk.Label(self.content, text="", font=("Helvetica", 14),
                                bg=theme["content_bg"], fg=theme["text_fg"])
        result_label.pack(pady=10)

        save_btn = tk.Button(self.content, text="Save Activity", state="disabled", **self.button_style)
        save_btn.pack(pady=5)

        def get_activity():
            try:
                rating = int(mood_var.get())
                if rating < 1 or rating > 10:
                    result_label.config(text="Please enter a number between 1 and 10.")
                    return
                activity = self.recommender.suggest_for_mood(rating)
                result_label.config(text=f"Suggested: {activity['activity']} ({activity['type']})")

                def save_activity():
                    self.recommender.save_activity(user_id=self.current_user_id,
                                                   activity=activity,
                                                   favourite=fav_var.get())
                    result_label.config(text=f"Saved: {activity['activity']}")
                    save_btn.config(state="disabled")

                save_btn.config(state="normal", command=save_activity)

            except ValueError:
                result_label.config(text="Please enter a valid number between 1 and 10.")

        tk.Button(self.content, text="Get Activity", command=get_activity, **self.button_style).pack(pady=5)

        def view_saved():
            saved = self.recommender.view_saved(self.current_user_id)
            text = "\n".join([f"- {a.get('activity', 'Unspecified activity')} "
                              f"({a.get('type') or a.get('activity_type', 'unknown')})"
                              for a in saved]) or "No saved activities yet."
            result_label.config(text=text)

        tk.Button(self.content, text="View Saved Activities", command=view_saved, **self.button_style).pack(pady=5)

    # ------------------- Motivation Feature -------------------
    def open_motivation_feature(self):
        theme = self.theme
        for widget in self.content.winfo_children():
            widget.destroy()

        tk.Label(self.content, text="💡 Motivation Feature 💡", font=("Helvetica", 20, "bold"),
                 bg=theme["content_bg"], fg=theme["text_fg"], pady=10).pack()

        quote_label = tk.Label(self.content, text="", font=("Helvetica", 14),
                               bg=theme["content_bg"], fg=theme["text_fg"], wraplength=700, justify="center")
        quote_label.pack(pady=20)

        result_label = tk.Label(self.content, text="", font=("Helvetica", 12),
                                bg=theme["content_bg"], fg="green")
        result_label.pack(pady=5)

        def get_quote():
            try:
                response = requests.get("https://www.affirmations.dev")
                data = response.json()
                quote = data.get("affirmation", "Stay positive!")
                quote_label.config(text=quote)
            except Exception as e:
                quote_label.config(text=f"Error fetching quote: {e}")

        def save_quote():
            quote = quote_label.cget("text")
            if not quote:
                result_label.config(text="No quote to save!")
                return
            with open(self.motivation_file, "a") as f:
                f.write(quote + "\n")
            result_label.config(text="Quote saved!")

        def view_favourites():
            try:
                with open(self.motivation_file, "r") as f:
                    lines = f.readlines()
                if not lines:
                    quote_label.config(text="No saved quotes yet.")
                else:
                    quote_label.config(text="\n".join([q.strip() for q in lines]))
            except FileNotFoundError:
                quote_label.config(text="No saved quotes yet.")

        tk.Button(self.content, text="Get Motivational Quote", command=get_quote, **self.button_style).pack(pady=5)
        tk.Button(self.content, text="Save Quote", command=save_quote, **self.button_style).pack(pady=5)
        tk.Button(self.content, text="View Saved Quotes", command=view_favourites, **self.button_style).pack(pady=5)

    # ------------------- UI -------------------
    def show_welcome(self):
        for widget in self.content.winfo_children():
            widget.destroy()
        theme = self.theme

        tk.Label(self.content, text="Welcome to Bright Haven", font=("Helvetica", 28, "bold"),
                 bg=theme["content_bg"], fg=theme["text_fg"], pady=40).pack()
        tk.Label(self.content, text="Your space for calm, reflection, and wellness.", font=("Helvetica", 16),
                 bg=theme["content_bg"], fg=theme["text_fg"], pady=20).pack()
        tk.Label(self.content, text="Use the menu on the left to explore features like diary logging, "
                                    "mood tracking, and more.", font=("Helvetica", 14),
                 bg=theme["content_bg"], fg=theme["text_fg"], wraplength=600, justify="center", pady=10).pack()

        # Disclaimer
        disclaimer_text = (
            "⚠️ Disclaimer:\n"
            "This app is for entertainment and wellness tracking purposes only. "
            "It is not a substitute for professional medical advice, diagnosis, or treatment. "
            "If you are experiencing mental health difficulties, please seek help from a qualified healthcare professional."
        )
        tk.Label(self.content, text=disclaimer_text, font=("Helvetica", 10), bg=theme["content_bg"],
                 fg="red", wraplength=600, justify="center").pack(pady=20)

    def show_placeholder(self, feature_name):
        for widget in self.content.winfo_children():
            widget.destroy()
        tk.Label(self.content, text=f"{feature_name} feature will be added here.", font=("Helvetica", 16),
                 bg=self.theme["content_bg"], fg=self.theme["text_fg"]).pack(expand=True)

    def change_theme(self, selected_theme):
        self.current_theme = selected_theme
        self.theme = self.themes[selected_theme]
        self.sidebar.config(bg=self.theme["sidebar_bg"])
        self.title_label.config(bg=self.theme["sidebar_bg"])
        self.theme_label.config(bg=self.theme["sidebar_bg"])
        for btn in self.feature_buttons:
            btn.config(bg=self.theme["button_bg"], activebackground=self.theme["active_bg"])
        self.content.config(bg=self.theme["content_bg"])
        self.show_welcome()


if __name__ == "__main__":
    app = WellnessUI()
    app.mainloop()
