import tkinter as tk

class WellnessUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Mind Haven")
        self.geometry("1000x800")
        self.configure(bg="#f0f4f8")

        # Add themes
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
            "Serenity Glow": {
                "sidebar_bg": "#F4C2C2",   # gentle rose
                "button_bg": "#FFD1DC",    # pastel pink
                "content_bg": "#FFF9F7",   # warm off‑white
                "text_fg": "#7A3E48",      # muted plum
                "active_bg": "#e6a9b8",    # deeper rose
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

        self.feature_buttons = []
        for text, feature in features:
            action = (lambda f=feature: self.show_placeholder(f)) if feature != "Close App" else self.quit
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

        # Update sidebar and title
        self.sidebar.config(bg=theme["sidebar_bg"])
        self.title_label.config(bg=theme["sidebar_bg"], fg="white")
        self.theme_label.config(bg=theme["sidebar_bg"], fg="white")

        # Update buttons (including active colors)
        for btn in self.feature_buttons:
            btn.config(
                bg=theme["button_bg"],
                fg="white",
                activebackground=theme["active_bg"],
                activeforeground=theme["active_fg"]
            )

        # Update content
        self.content.config(bg=theme["content_bg"])

        # Rebuild OptionMenu to apply new theme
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