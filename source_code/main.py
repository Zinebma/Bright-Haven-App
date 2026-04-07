import tkinter as tk
import tkinter.ttk as ttk
import requests
import json
import os
from email.utils import parsedate_to_datetime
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
        self.title("Bright Haven")
        self.geometry("1500x1000")
        self.configure(bg="#f0f4f8")

        self.motivation_file = "favourite_quotes.txt"
        self.diary_app = DiaryApp()
        self.selected_log_id = None

        # ------------------- Themes -------------------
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
            "Mint Fresh": {"sidebar_bg": "#3D7068", "button_bg": "#A3D9A5", "content_bg": "#F6FFF8",
                           "text_fg": "#2E4A3F", "active_bg": "#7bbf85", "active_fg": "white"},
        }
        self.current_theme = "Mystic Orchid"
        self.theme = self.themes[self.current_theme]

        # ------------------- TTK Style -------------------
        self.style = ttk.Style(self)
        self.style.theme_use("clam")  # Required to allow custom colors

        # ------------------- Sidebar -------------------
        self.sidebar = tk.Frame(self, bg=self.theme["sidebar_bg"], width=200)
        self.sidebar.pack(side="left", fill="y")

        # Content frame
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
        self.theme_menu["menu"].config(bg="white", fg=self.theme["text_fg"])
        self.theme_menu.pack(pady=5)

        # Show welcome
        self.show_welcome()

    # ------------------- Theme Change -------------------
    def change_theme(self, selected_theme):
        self.current_theme = selected_theme
        self.theme = self.themes[selected_theme]

        # Sidebar + labels
        self.sidebar.config(bg=self.theme["sidebar_bg"])
        self.title_label.config(bg=self.theme["sidebar_bg"])
        self.theme_label.config(bg=self.theme["sidebar_bg"])

        # Sidebar buttons
        for btn in self.feature_buttons:
            btn.config(
                bg=self.theme["button_bg"],
                fg="white",
                activebackground=self.theme["active_bg"],
                activeforeground=self.theme["active_fg"]
            )

        # Content area
        self.content.config(bg=self.theme["content_bg"])

        # OptionMenu colors
        self.theme_menu.config(
            bg=self.theme["button_bg"],
            fg="white",
            activebackground=self.theme["active_bg"]
        )
        self.theme_menu["menu"].config(bg="white", fg=self.theme["text_fg"])

        # TTK widgets (Treeview)
        self.style.configure(
            "Treeview",
            background=self.theme["content_bg"],
            fieldbackground=self.theme["content_bg"],
            foreground=self.theme["text_fg"],
            rowheight=28
        )
        self.style.configure(
            "Treeview.Heading",
            background=self.theme["button_bg"],
            foreground="white",
            font=("Helvetica", 11, "bold")
        )
        self.style.map(
            "Treeview",
            background=[("selected", self.theme["active_bg"])],
            foreground=[("selected", "white")]
        )

        # Redraw current page safely
        self.show_welcome()

    # ------------------- Placeholder -------------------
    def show_welcome(self):
        for widget in self.content.winfo_children():
            widget.destroy()
        tk.Label(self.content, text="Welcome to Bright Haven", font=("Helvetica", 28, "bold"),
                 bg=self.theme["content_bg"], fg=self.theme["text_fg"], pady=40).pack()
        tk.Label(self.content, text="Your space for calm, reflection, and wellness.", font=("Helvetica", 16),
                 bg=self.theme["content_bg"], fg=self.theme["text_fg"], pady=20).pack()
        tk.Label(self.content, text="Use the menu on the left to explore features like diary logging, "
                                    "mood tracking, and more.", font=("Helvetica", 14),
                 bg=self.theme["content_bg"], fg=self.theme["text_fg"], wraplength=600, justify="center", pady=10).pack()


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

            username = username_var.get().strip()
            password = password_var.get().strip()

            # Validate input
            if not username or not password:
                result_label.config(text="Username and password cannot be empty!", fg="red")
                return

            try:
                register_user(username, password)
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

        # Left frame: list of entries
        list_frame = tk.Frame(container, bg=self.theme["content_bg"])
        list_frame.pack(side="left", fill="y", padx=10)

        tk.Label(list_frame, text="Your Entries",
                 font=("Helvetica", 14, "bold"),
                 bg=self.theme["content_bg"], fg=self.theme["text_fg"]).pack()

        self.diary_listbox = tk.Listbox(list_frame, width=45, height=20)
        self.diary_listbox.pack(pady=5)

        tk.Label(list_frame,
                 text=f"Logged in as User ID: {self.current_user_id}" if self.current_user_id else "Not logged in",
                 font=("Helvetica", 12, "italic"),
                 bg=self.theme["content_bg"], fg=self.theme["text_fg"]).pack(pady=(0, 10))

        # Right frame: entry form
        form_frame = tk.Frame(container, bg=self.theme["content_bg"])
        form_frame.pack(side="right", fill="both", expand=True, padx=10)

        self.title_var = tk.StringVar()
        self.mood_var = tk.StringVar()
        self.selected_log_id = None

        tk.Label(form_frame, text="Title", bg=self.theme["content_bg"], fg=self.theme["text_fg"]).pack()
        tk.Entry(form_frame, textvariable=self.title_var).pack(fill="x")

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

        # Load entries for the current user
        self.load_entries()

    def load_entries(self):
        if not hasattr(self, "diary_listbox") or not self.diary_listbox.winfo_exists():
            return

        self.diary_listbox.delete(0, tk.END)

        if not self.current_user_id:
            self.diary_listbox.insert(tk.END, "Please log in to view entries.")
            return

        # Always fetch fresh logs
        res = self.diary_app.view_all_diary_logs()
        if not res.get("success"):
            self.diary_listbox.insert(tk.END, res.get("error", "Failed to load entries"))
            return

        data = res.get("data", [])
        normalized = []
        for item in data:
            if isinstance(item, dict):
                normalized.append({
                    "id": item.get("id"),
                    "user_id": item.get("user_id"),
                    "title": item.get("title") or "",
                    "entry": item.get("entry") or "",
                    "date": item.get("date") or "",
                    "mood": item.get("mood") or ""
                })
            elif isinstance(item, (list, tuple)) and len(item) >= 6:
                normalized.append({
                    "id": item[0],
                    "user_id": item[1],
                    "title": item[2] or "",
                    "entry": item[3] or "",
                    "date": item[4] or "",
                    "mood": item[5]
                })

        user_logs = [log for log in normalized if str(log["user_id"]) == str(self.current_user_id)]
        if not user_logs:
            self.diary_listbox.insert(tk.END, "No entries yet.")
            self._last_logs = normalized
            return

        # Sort logs by date descending
        def parse_date_safe(date_str):
            try:
                return parsedate_to_datetime(date_str)
            except Exception:
                try:
                    return datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
                except Exception:
                    return datetime.min

        user_logs.sort(key=lambda log: (parse_date_safe(log.get("date")), int(log.get("id") or 0)), reverse=True)

        for log in user_logs:
            self.diary_listbox.insert(tk.END, f"{log['id']} | {log['date']} | {log['title']}")

        # Always refresh _last_logs
        self._last_logs = normalized

    def select_entry(self, event=None):
        selection = self.diary_listbox.curselection()
        if not selection:
            return
        index = selection[0]
        entry_str = self.diary_listbox.get(index)
        try:
            self.selected_log_id = int(entry_str.split("|")[0].strip())
        except Exception:
            self.selected_log_id = None
            return

        logs = getattr(self, "_last_logs", [])
        found = None
        for item in logs:
            if isinstance(item, dict) and str(item.get("id")) == str(self.selected_log_id):
                found = item
                break
            elif isinstance(item, (list, tuple)) and len(item) >= 5 and str(item[0]) == str(self.selected_log_id):
                found = {
                    "id": item[0], "user_id": item[1],
                    "title": item[2], "entry": item[3], "date": item[4]
                }
                break

        if found:
            self.title_var.set(found.get("title", ""))
            self.entry_text.delete("1.0", tk.END)
            self.mood_var.set(found.get("mood", ""))
            self.entry_text.insert(tk.END, found.get("entry", ""))

    def add_entry(self):
        if not self.current_user_id:
            messagebox.showerror("Login Required", "You must be logged in to add entries.")
            return

        title = self.title_var.get().strip()
        entry = self.entry_text.get("1.0", tk.END).strip()
        try:
            mood_rating = int(self.mood_var.get())
            if not (1 <= mood_rating <= 10):
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Mood", "Mood must be 1–10")
            return

        date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        from source_code.features.diary_main import KeywordTrigger

        # Check for keyword triggers in title + entry
        kt = KeywordTrigger()
        combined_text = f"{title} {entry}"
        alerts = kt.keyword_triggers(combined_text)

        if alerts:
            messagebox.showwarning("Keyword Alerts", "\n".join(alerts))

        res = self.diary_app.add_diary_log(
            user_id=self.current_user_id,
            date=date_str,
            title=title,
            entry=entry,
            mood=mood_rating
        )

        if res.get("success"):
            self.result_label.config(text="Entry added successfully!", fg="green")
            self.title_var.set("")
            self.entry_text.delete("1.0", tk.END)
            self.mood_var.set("")  # ← HERE
            self.selected_log_id = None
            self.load_entries()
        else:
            self.result_label.config(text=res.get("error", "Failed to add entry"), fg="red")

    def update_entry(self):
        if not self.current_user_id or not self.selected_log_id:
            messagebox.showerror("Error", "Login and select an entry first.")
            return

        title = self.title_var.get().strip()
        entry = self.entry_text.get("1.0", tk.END).strip()
        try:
            mood_rating = int(self.mood_var.get())
            if not (1 <= mood_rating <= 10):
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Mood", "Mood must be 1–10")
            return

        res = self.diary_app.update_diary_log(
            log_id=self.selected_log_id,
            update_title=title or None,
            update_entry=entry or None,
            update_mood=mood_rating
        )
        if res.get("alerts"):
            messagebox.showwarning("Keyword Alerts", "\n".join(res.get("alerts", [])))

        if res.get("success"):
            self.result_label.config(text="Entry updated successfully!", fg="green")
            self.title_var.set("")
            self.entry_text.delete("1.0", tk.END)
            self.mood_var.set("")  # ← HERE
            self.selected_log_id = None
            self.load_entries()
        else:
            self.result_label.config(text=res.get("error", "Failed to update entry"), fg="red")

    def delete_entry(self):
        if not self.current_user_id or not self.selected_log_id:
            messagebox.showerror("Error", "Login and select an entry first.")
            return

        res = self.diary_app.delete_diary_log(self.selected_log_id)
        if res.get("success"):
            self.result_label.config(text="Entry deleted successfully!", fg="green")
            self.title_var.set("")
            self.entry_text.delete("1.0", tk.END)
            self.selected_log_id = None
            self.load_entries()
        else:
            self.result_label.config(text=res.get("error", "Failed to delete entry"), fg="red")
    # ------------------- Mood Tracker -------------------
    def open_mood_tracker(self):
        import tkinter.ttk as ttk
        theme = self.theme
        for widget in self.content.winfo_children():
            widget.destroy()

        results = run_data_analysis(self.current_user_id)
        graph_dates = results.get("graph_dates", [])
        graph_averages = results.get("graph_averages", [])
        monthly_dates = results.get("monthly_dates", [])
        monthly_averages = results.get("monthly_averages", [])
        history_logs = results.get("history", [])

        # --- Mood Tracker Header ---
        tk.Label(
            self.content, text="Mood Tracker", font=("Helvetica", 20, "bold"),
            bg=theme["content_bg"], fg=theme["text_fg"], pady=10
        ).pack()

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
                    visualiser.last_seven_days(graph_dates, graph_averages)
                elif timeframe_var.get() == "30 Days":
                    visualiser.last_thirty_days(graph_dates, graph_averages)
                elif timeframe_var.get() == "12 Months":
                    visualiser.plot_monthly_average(monthly_dates, monthly_averages)
            except ValueError as e:
                tk.Label(self.content, text=f"Mood data exists but could not be plotted: {e}",
                         font=("Helvetica", 14), bg=theme["content_bg"], fg=theme["text_fg"]).pack(expand=True)

        tk.Button(self.content, text="Plot", command=plot_selected, **self.button_style).pack(pady=10)

        # --- Mood History Header ---
        tk.Label(
            self.content, text="Mood History", font=("Helvetica", 16, "bold"),
            bg=theme["content_bg"], fg=theme["text_fg"], pady=10
        ).pack()

        # --- History Table Frame ---
        history_frame = tk.Frame(self.content, bg=theme["content_bg"])
        history_frame.pack(fill="both", expand=True, padx=10, pady=5)

        columns = ("timestamp", "mood", "keywords")
        tree = ttk.Treeview(history_frame, columns=columns, show="headings", height=10)
        tree.heading("timestamp", text="Time")
        tree.heading("mood", text="Mood")
        tree.heading("keywords", text="Keywords")
        tree.pack(side="left", fill="both", expand=True)

        # Scrollbar
        scrollbar = ttk.Scrollbar(history_frame, orient="vertical", command=tree.yview)
        tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        # --- Color-coding moods ---
        def mood_color(rating):
            if rating <= 3:
                return "red"
            elif rating <= 6:
                return "orange"
            else:
                return "green"

        tree.tag_configure("red", foreground="red")
        tree.tag_configure("orange", foreground="orange")
        tree.tag_configure("green", foreground="green")

        # --- Fill history table ---
        for log in history_logs:
            ts = log["timestamp"].strftime("%Y-%m-%d %H:%M")
            rating = log["rating"]
            keywords = log.get("keywords") or ""
            color_tag = mood_color(rating)
            tree.insert("", tk.END, values=(ts, rating, keywords), tags=(color_tag,))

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

            quote = quote_label.cget("text").strip()

            # Prevent saving multiple quotes or info messages
            if not quote:
                result_label.config(text="No quote to save!", fg="red")
                return
            if "\n\n" in quote:
                result_label.config(text="Cannot save while viewing saved quotes.", fg="red")
                return
            bad_prefixes = [
                "Login required",
                "No saved quotes yet.",
                "Error fetching quote:",
            ]
            if any(quote.startswith(p) for p in bad_prefixes):
                result_label.config(text="This text is not a quote to save.", fg="red")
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

            # Avoid duplicates
            if quote in all_quotes[user_id_str]:
                result_label.config(text="Quote already saved!", fg="orange")
                return

            # Save new quote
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

        # Sidebar + labels
        self.sidebar.config(bg=self.theme["sidebar_bg"])
        self.title_label.config(bg=self.theme["sidebar_bg"])
        self.theme_label.config(bg=self.theme["sidebar_bg"])

        # Sidebar buttons
        for btn in self.feature_buttons:
            btn.config(
                bg=self.theme["button_bg"],
                fg="white",
                activebackground=self.theme["active_bg"],
                activeforeground=self.theme["active_fg"]
            )

        # Content area
        self.content.config(bg=self.theme["content_bg"])

        # OptionMenu button
        self.theme_menu.config(
            bg=self.theme["button_bg"],
            fg="white",
            activebackground=self.theme["active_bg"],
            highlightbackground=self.theme["sidebar_bg"],
            highlightthickness=0
        )

        # OptionMenu menu items
        self.theme_menu["menu"].config(bg="white", fg=self.theme["text_fg"])

        # TTK widgets (Treeview)
        self.style.configure(
            "Treeview",
            background=self.theme["content_bg"],
            fieldbackground=self.theme["content_bg"],
            foreground=self.theme["text_fg"],
            rowheight=28
        )
        self.style.configure(
            "Treeview.Heading",
            background=self.theme["button_bg"],
            foreground="white",
            font=("Helvetica", 11, "bold")
        )
        self.style.map(
            "Treeview",
            background=[("selected", self.theme["active_bg"])],
            foreground=[("selected", "white")]
        )

        # Redraw current page safely
        self.show_welcome()


if __name__ == "__main__":
    app = WellnessUI()
    app.mainloop()