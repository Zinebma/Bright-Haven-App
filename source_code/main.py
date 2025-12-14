import tkinter as tk
import requests
import json
import os
from tkinter import messagebox
from datetime import datetime
from source_code.system_features.data_analysis import run_data_analysis
from source_code.system_features.data_visualisation import MoodVisualisation
from source_code.features.activity_recommender import ActivityRecommender
from source_code.features.diary_main import DiaryApp


class WellnessUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.current_user_id = None  # No user logged in initially
        self.recommender = ActivityRecommender()
        self.title("Mind Haven")
        self.geometry("1500x1000")
        self.configure(bg="#f0f4f8")

        self.motivation_file = "favourite_quotes.txt"
        self.diary_app = DiaryApp()
        self.selected_log_id = None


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
                UserAlreadyExistsError,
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
                result_label.config(text=f"Login successful! User ID: {user_id}", fg="green")

                # Refresh diary if open
                if hasattr(self, "diary_listbox") and self.diary_listbox:
                    self.load_entries()
            except UserNotFoundError:
                result_label.config(text="Username not found.", fg="red")
            except InvalidPasswordError:
                result_label.config(text="Invalid password.", fg="red")
            except DatabaseConnectionError as e:
                result_label.config(text=f"Database error: {e}", fg="red")

        tk.Button(self.content, text="Login", command=gui_login, **self.button_style).pack(pady=10)

    # ------------------- Diary -------------------
    def open_diary_log(self):
        for widget in self.content.winfo_children():
            widget.destroy()

        tk.Label(
            self.content, text="Diary Log",
            font=("Helvetica", 20, "bold"),
            bg=self.theme["content_bg"], fg=self.theme["text_fg"], pady=10
        ).pack()

        container = tk.Frame(self.content, bg=self.theme["content_bg"])
        container.pack(fill="both", expand=True)

        list_frame = tk.Frame(container, bg=self.theme["content_bg"])
        list_frame.pack(side="left", fill="y", padx=10)

        tk.Label(
            list_frame, text="Your Entries",
            font=("Helvetica", 14, "bold"),
            bg=self.theme["content_bg"], fg=self.theme["text_fg"]
        ).pack()



        self.diary_listbox = tk.Listbox(list_frame, width=45, height=20)
        self.diary_listbox.pack(pady=5)

        tk.Label(
            list_frame,
            text=f"Logged in as User ID: {self.current_user_id}" if self.current_user_id is not None else "Not logged in",
            font=("Helvetica", 12, "italic"),
            bg=self.theme["content_bg"], fg=self.theme["text_fg"]
        ).pack(pady=(0, 10))

        form_frame = tk.Frame(container, bg=self.theme["content_bg"])
        form_frame.pack(side="right", fill="both", expand=True, padx=10)

        self.title_var = tk.StringVar()
        self.selected_log_id = None

        tk.Label(form_frame, text="Title", bg=self.theme["content_bg"], fg=self.theme["text_fg"]).pack()
        tk.Entry(form_frame, textvariable=self.title_var).pack(fill="x")

        self.mood_var = tk.StringVar()

        tk.Label(form_frame, text="Mood Rating (1–10)", bg=self.theme["content_bg"], fg=self.theme["text_fg"]).pack()
        tk.Entry(form_frame, textvariable=self.mood_var).pack(fill="x")

        tk.Label(form_frame, text="Entry", bg=self.theme["content_bg"], fg=self.theme["text_fg"]).pack()
        self.entry_text = tk.Text(form_frame, height=10)
        self.entry_text.pack(fill="both", expand=True)

        self.result_label = tk.Label(form_frame, text="", bg=self.theme["content_bg"], fg="green")
        self.result_label.pack(pady=5)

        btn_frame = tk.Frame(form_frame, bg=self.theme["content_bg"])
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Add", command=self.add_entry, **self.button_style).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Update", command=self.update_entry, **self.button_style).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Delete", command=self.delete_entry, **self.button_style).pack(side="left", padx=5)

        self.diary_listbox.bind("<<ListboxSelect>>", self.select_entry)
        self.load_entries()

    def load_entries(self):
        if not hasattr(self, "diary_listbox") or not self.diary_listbox.winfo_exists():
            return

        self.diary_listbox.delete(0, tk.END)

        if self.current_user_id is None:
            self.diary_listbox.insert(tk.END, "Please log in to view entries.")
            return

        res = self.diary_app.view_all_diary_logs()
        if not res.get("success"):
            self.diary_listbox.insert(tk.END, res.get("error", "Failed to load entries"))
            return

        data = res.get("data", [])

        normalized = []
        for item in data:
            if isinstance(item, dict):
                nid = item.get("id")
                nuid = item.get("user_id")
                ntitle = item.get("title")
                nentry = item.get("entry")
                ndate = item.get("date")
                if nid is not None and nuid is not None:
                    normalized.append({"id": nid, "user_id": nuid, "title": ntitle, "entry": nentry, "date": ndate})
            elif isinstance(item, (list, tuple)) and len(item) >= 5:
                normalized.append(
                    {"id": item[0], "user_id": item[1], "title": item[2], "entry": item[3], "date": item[4]}
                )

        user_logs = [log for log in normalized if str(log["user_id"]) == str(self.current_user_id)]

        if not user_logs:
            self.diary_listbox.insert(tk.END, "No entries yet.")
            self._last_logs = normalized
            return

        def sort_key(log):
            return (str(log.get("date") or ""), int(log.get("id") or 0))

        user_logs.sort(key=sort_key)

        for log in user_logs:
            display_date = log.get("date") or ""
            display_title = log.get("title") or ""
            self.diary_listbox.insert(tk.END, f"{log['id']} | {display_date} | {display_title}")

        self._last_logs = normalized

    def select_entry(self, event=None):
        selection = self.diary_listbox.curselection()
        if not selection:
            return
        index = selection[0]
        entry_text_str = self.diary_listbox.get(index)
        try:
            self.selected_log_id = int(entry_text_str.split("|")[0].strip())
        except Exception:
            self.selected_log_id = None
            return

        logs = getattr(self, "_last_logs", None)
        if not logs:
            res = self.diary_app.view_all_diary_logs()
            if not res.get("success"):
                self.result_label.config(text=res.get("error", "Failed to load entry"), fg="red")
                return
            logs = res.get("data", [])

        found = None
        for item in logs:
            if isinstance(item, dict):
                if str(item.get("id")) == str(self.selected_log_id):
                    found = {"date": item.get("date"), "title": item.get("title"), "entry": item.get("entry")}
                    break
            elif isinstance(item, (list, tuple)) and len(item) >= 5:
                if str(item[0]) == str(self.selected_log_id):
                    found = {"date": item[4], "title": item[2], "entry": item[3]}
                    break

        if found:
            self.title_var.set(found["title"] or "")
            self.entry_text.delete("1.0", tk.END)
            self.entry_text.insert(tk.END, found["entry"] or "")

    def add_entry(self):
        if self.current_user_id is None:
            messagebox.showerror("Login Required", "You must be logged in to add entries.")
            return

        entry_date = datetime.today().date()
        title = self.title_var.get().strip()
        entry = self.entry_text.get("1.0", tk.END).strip()

        # --- Validate mood first ---
        try:
            mood_rating = int(self.mood_var.get())
            if not (1 <= mood_rating <= 10):
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Mood", "Please enter a valid mood rating (1–10).")
            return  # Stop if mood is invalid

        # --- Add diary entry ---
        res = self.diary_app.add_diary_log(self.current_user_id, str(entry_date), title, entry)
        if not res.get("success"):
            self.result_label.config(text=res.get("error", "Failed to add entry"), fg="red")
            return

        self.result_label.config(text="Entry added successfully!", fg="green")
        self.load_entries()

        # --- Save mood ---
        try:
            from source_code.system_features.data_analysis import create_mood_log
            from source_code.core_services.diary_utils import BrightHavenDB

            db = BrightHavenDB()
            log = create_mood_log(mood_rating, user_id=self.current_user_id)

            query = "INSERT INTO mood_logs (timestamp, mood_rating, keywords, user_id) VALUES (%s, %s, %s, %s)"
            params = (log["timestamp"], log["rating"], log["keywords"], log["user_id"])
            db.db_query(query, params)
            print("DEBUG: Mood log saved", params)
        except Exception as e:
            messagebox.showerror("Mood Log Error", f"Could not save mood: {e}")

    def update_entry(self):
        if self.current_user_id is None:
            messagebox.showerror("Login Required", "You must be logged in to update entries.")
            return

        if not self.selected_log_id:
            messagebox.showerror("Error", "Select an entry to update.")
            return

        # --- Validate mood first ---
        try:
            mood_rating = int(self.mood_var.get())
            if not (1 <= mood_rating <= 10):
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Mood", "Please enter a valid mood rating (1–10).")
            return  # Stop if mood is invalid

        update_title = self.title_var.get().strip()
        update_text = self.entry_text.get("1.0", tk.END).strip()

        # --- Update diary entry ---
        res = self.diary_app.update_diary_log(
            self.selected_log_id,
            update_title=update_title if update_title else None,
            update_entry=update_text if update_text else None
        )

        if res.get("success"):
            self.result_label.config(text="Entry updated successfully!", fg="green")
            self.load_entries()
        else:
            self.result_label.config(text=res.get("error", "Failed to update entry"), fg="red")
            return

        # --- Update mood ---
        try:
            from source_code.system_features.data_analysis import create_mood_log
            from source_code.core_services.diary_utils import BrightHavenDB

            db = BrightHavenDB()
            log = create_mood_log(mood_rating, user_id=self.current_user_id)

            query = "INSERT INTO mood_logs (timestamp, mood_rating, keywords, user_id) VALUES (%s, %s, %s, %s)"
            params = (log["timestamp"], log["rating"], log["keywords"], log["user_id"])
            db.db_query(query, params)
            print("DEBUG: Mood log updated", params)
        except Exception as e:
            messagebox.showerror("Mood Log Error", f"Could not save mood: {e}")

    def delete_entry(self):
        if self.current_user_id is None:
            messagebox.showerror("Login Required", "You must be logged in to delete entries.")
            return

        if not self.selected_log_id:
            messagebox.showerror("Error", "No entry selected to delete.")
            return

        res = self.diary_app.delete_diary_log(self.selected_log_id)

        if res.get("success"):
            self.result_label.config(text="Entry deleted successfully!", fg="green")
            self.load_entries()
            self.title_var.set("")
            self.entry_text.delete("1.0", tk.END)
            self.selected_log_id = None
        else:
            self.result_label.config(text=res.get("error", "Failed to delete entry"), fg="red")

    # ------------------- Mood Tracker -------------------

    def open_mood_tracker(self):
        theme = self.theme
        for widget in self.content.winfo_children():
            widget.destroy()

        results = run_data_analysis(self.current_user_id)
        graph_dates = results.get("graph_dates", [])
        graph_averages = results.get("graph_averages", [])

        # Convert strings to datetime.date objects
        clean_dates, clean_moods = [], []
        for d, m in zip(graph_dates, graph_averages):
            try:
                if isinstance(d, str):
                    d = datetime.strptime(d, "%Y-%m-%d").date()
                clean_dates.append(d)
                clean_moods.append(float(m))
            except Exception as e:
                print("Skipping bad row:", d, m, e)

        if not clean_dates or not clean_moods:
            tk.Label(self.content, text="No mood data available.", font=("Helvetica", 14),
                     bg=theme["content_bg"], fg=theme["text_fg"]).pack(expand=True)
            return

        tk.Label(self.content, text="Mood Tracker", font=("Helvetica", 20, "bold"),
                 bg=theme["content_bg"], fg=theme["text_fg"], pady=10).pack()

        # --- Add timeframe selector ---
        timeframe_var = tk.StringVar(value="30 Days")
        options = ["7 Days", "30 Days", "12 Months"]
        tk.Label(self.content, text="Select timeframe:", font=("Helvetica", 14),
                 bg=theme["content_bg"], fg=theme["text_fg"]).pack(pady=5)
        tk.OptionMenu(self.content, timeframe_var, *options).pack(pady=5)

        visualiser = MoodVisualisation()

        def plot_selected():
            try:
                if timeframe_var.get() == "7 Days":
                    visualiser.last_seven_days(clean_dates, clean_moods)
                elif timeframe_var.get() == "30 Days":
                    visualiser.last_thirty_days(clean_dates, clean_moods)
                elif timeframe_var.get() == "12 Months":
                    visualiser.plot_monthly_average(clean_dates, clean_moods)
            except ValueError as e:
                tk.Label(self.content, text=f"Mood data exists but could not be plotted: {e}",
                         font=("Helvetica", 14), bg=theme["content_bg"], fg=theme["text_fg"]).pack(expand=True)

        tk.Button(self.content, text="Plot", command=plot_selected, **self.button_style).pack(pady=10)

    def run_data_analysis(user_id):
        try:
            query = """
                SELECT log_date, AVG(mood_score) as avg_mood
                FROM bh_diary
                WHERE user_id = %s
                GROUP BY log_date
                ORDER BY log_date DESC
                LIMIT 30
            """
            rows = db.get_all_logs(query, (user_id,))
        except mysql.connector.errors.ProgrammingError:
            return {"graph_dates": [], "graph_averages": []}

        graph_dates = []
        graph_averages = []

        for row in rows:
            # Convert SQL date string to datetime.date
            if isinstance(row[0], str):
                d = datetime.strptime(row[0], "%Y-%m-%d").date()
            else:
                d = row[0]
            graph_dates.append(d)

            # Convert mood to float
            graph_averages.append(float(row[1]))

        return {"graph_dates": graph_dates[::-1], "graph_averages": graph_averages[::-1]}

    # ------------------- Activity Recommender -------------------
    def open_activity_recommender(self):
        theme = self.theme
        for widget in self.content.winfo_children():
            widget.destroy()

        tk.Label(
            self.content, text="Activity Recommender", font=("Helvetica", 20, "bold"),
            bg=theme["content_bg"], fg=theme["text_fg"], pady=10
        ).pack()

        fav_var = tk.BooleanVar()
        tk.Checkbutton(
            self.content, text="Mark as favourite", variable=fav_var,
            bg=theme["content_bg"], fg=theme["text_fg"]
        ).pack(pady=5)

        result_label = tk.Label(
            self.content, text="", font=("Helvetica", 14),
            bg=theme["content_bg"], fg=theme["text_fg"], wraplength=700, justify="left"
        )
        result_label.pack(pady=10)

        save_btn = tk.Button(
            self.content, text="Save Activity", state="disabled", **self.button_style
        )
        save_btn.pack(pady=5)

        # --- Function to get activity ---
        def get_activity():
            if not self.current_user_id:
                result_label.config(text="Please log in to get activity suggestions.")
                return

            try:
                from source_code.core_services.diary_utils import BrightHavenDB


                db = BrightHavenDB()
                query = """
                    SELECT mood_rating, timestamp
                    FROM mood_logs
                    WHERE user_id = %s
                    ORDER BY timestamp DESC
                    LIMIT 1
                """
                rows = db.get_all_logs(query, (self.current_user_id,))
                if not rows:
                    result_label.config(text="No mood logs found. Log your mood first!")
                    return

                latest_mood = rows[0][0]
                if not (1 <= latest_mood <= 10):
                    result_label.config(text="Latest mood log is invalid.")
                    return

                # Suggest activity
                activity = self.recommender.suggest_for_mood(latest_mood)
                result_label.config(
                    text=f"Your latest mood: {latest_mood}\nSuggested: {activity['activity']} ({activity['type']})"
                )

                # Save activity
                def save_activity():
                    self.recommender.save_activity(
                        user_id=self.current_user_id,
                        activity=activity,
                        favourite=fav_var.get()
                    )
                    result_label.config(text=f"Saved: {activity['activity']}")
                    save_btn.config(state="disabled")

                save_btn.config(state="normal", command=save_activity)

            except Exception as e:
                result_label.config(text=f"Error fetching mood: {e}")

        # --- Add buttons ---
        tk.Button(
            self.content, text="Get Activity", command=get_activity, **self.button_style
        ).pack(pady=5)

        def view_saved():
            saved = self.recommender.view_saved(self.current_user_id)
            text = "\n".join([f"- {a.get('activity', 'Unspecified activity')} "
                              f"({a.get('type') or a.get('activity_type', 'unknown')})"
                              for a in saved]) or "No saved activities yet."
            result_label.config(text=text)

        tk.Button(
            self.content, text="View Saved Activities", command=view_saved, **self.button_style
        ).pack(pady=5)

    # ------------------- Motivation Feature -------------------
    def open_motivation_feature(self):
        theme = self.theme
        for widget in self.content.winfo_children():
            widget.destroy()

        tk.Label(
            self.content, text="💡 Motivation Feature 💡", font=("Helvetica", 20, "bold"),
            bg=theme["content_bg"], fg=theme["text_fg"], pady=10
        ).pack()

        quote_label = tk.Label(
            self.content, text="", font=("Helvetica", 14),
            bg=theme["content_bg"], fg=theme["text_fg"],
            wraplength=700, justify="center"
        )
        quote_label.pack(pady=20)

        result_label = tk.Label(
            self.content, text="", font=("Helvetica", 12),
            bg=theme["content_bg"], fg="green"
        )
        result_label.pack(pady=5)

        # Ensure motivation_file exists
        if not hasattr(self, "motivation_file"):
            self.motivation_file = "saved_quotes.json"
        if not os.path.exists(self.motivation_file):
            with open(self.motivation_file, "w") as f:
                json.dump({}, f)

        def get_quote():
            try:
                response = requests.get("https://www.affirmations.dev")
                data = response.json()
                quote = data.get("affirmation", "Stay positive!")
                quote_label.config(text=quote)
            except Exception as e:
                quote_label.config(text=f"Error fetching quote: {e}")

        def save_quote():
            if self.current_user_id is None:
                result_label.config(text="Login required to save quotes!", fg="red")
                return

            quote = quote_label.cget("text")
            if not quote:
                result_label.config(text="No quote to save!", fg="red")
                return

            # Safely load existing JSON
            try:
                with open(self.motivation_file, "r") as f:
                    all_quotes = json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                all_quotes = {}

            user_id_str = str(self.current_user_id)
            if user_id_str not in all_quotes:
                all_quotes[user_id_str] = []

            if quote in all_quotes[user_id_str]:
                result_label.config(text="Quote already saved!", fg="orange")
                return

            all_quotes[user_id_str].append(quote)

            with open(self.motivation_file, "w") as f:
                json.dump(all_quotes, f, indent=2)

            result_label.config(text="Quote saved!", fg="green")

        def view_favourites():
            if self.current_user_id is None:
                quote_label.config(text="Login required to view saved quotes!", fg="red")
                return

            try:
                with open(self.motivation_file, "r") as f:
                    all_quotes = json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                all_quotes = {}

            user_id_str = str(self.current_user_id)
            user_quotes = all_quotes.get(user_id_str, [])

            if not user_quotes:
                quote_label.config(text="No saved quotes yet.", fg="blue")
            else:
                quote_label.config(text="\n\n".join(user_quotes), fg="black")

        tk.Button(
            self.content, text="Get Motivational Quote", command=get_quote, **self.button_style
        ).pack(pady=5)
        tk.Button(
            self.content, text="Save Quote", command=save_quote, **self.button_style
        ).pack(pady=5)
        tk.Button(
            self.content, text="View Saved Quotes", command=view_favourites, **self.button_style
        ).pack(pady=5)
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
