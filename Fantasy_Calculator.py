import tkinter as tk
from tkinter import ttk, messagebox
import json, os

SETTINGS_FILE = "settings.json"

# Define default presets
default_presets = {
    "MLB (Hitting)": {
        "Singles (S)": 3.0,
        "Doubles (2B)": 5.0,
        "Triples (3B)": 8.0,
        "Home Runs (HR)": 10.0,
        "Runs (R)": 2.0,
        "Runs Batted In (RBI)": 2.0,
        "Walks (BB)": 2.0,
        "Hit By Pitch (HBP)": 2.0,
        "Stolen Bases (SB)": 5.0
    },
    "MLB (Pitching)": {
        "Innings Pitched (S)": 2.25,
        "Strikeout (2B)": 2.0,
        "Win (3B)": 4.0,
        "Earned Runs Allowed (HR)": -2.0,
        "Hit Against (R)": -0.6,
        "Walk Against": -0.6,
        "Hit Batsman": -0.6,
        "Complete Game": 2.5,
        "Complete Game Shutout": 2.5,
        "No Hitter": 5.0
    },
    "NBA (BasketBall)": {
        "Three Point Goals": 3,
        "Two Points Goals": 2,
        "Free Throws": 1.0,
        "Rebounds": 1.2,
        "Assists": 1.5,
        "Steals": 3.0,
        "Blocked Shots": 3.0,
        "Turnovers": -1.0
    }
}

# Load settings from file
def load_settings():
    if os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE, "r") as f:
            return json.load(f)
    return {"last_preset": "MLB (Hitting)", "presets": default_presets.copy()}

# Save settings to file
def save_settings(settings):
    with open(SETTINGS_FILE, "w") as f:
        json.dump(settings, f, indent=4)

class PointsCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Points Calculator")

        # Load settings (with presets)
        self.settings = load_settings()
        self.presets = self.settings["presets"]
        self.current_preset = self.settings.get("last_preset", "MLB (Hitting)")
        self.multipliers = self.presets[self.current_preset]

        # Window size + center
        self.default_height = 500
        self.expanded_height = 650
        win_width = 600
        self.center_window(win_width, self.default_height)

        # Style
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton", padding=6, font=("Segoe UI", 10, "bold"))
        style.configure("TLabel", font=("Segoe UI", 12))
        style.configure("TEntry", padding=5)

        # Notebook
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Tabs
        self.calc_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.calc_frame, text="Calculator")

        self.settings_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.settings_frame, text="Settings")

        self.build_calculator_ui()
        self.build_settings_ui()

    def build_calculator_ui(self):
        for widget in self.calc_frame.winfo_children():
            widget.destroy()

        self.calc_frame.columnconfigure(0, weight=1)
        self.calc_frame.columnconfigure(1, weight=1)

        ttk.Label(self.calc_frame, text=f"Preset: {self.current_preset}", font=("Segoe UI", 12, "bold")).grid(
            row=0, column=0, columnspan=2, pady=10
        )

        self.entries = {}
        for i, (stat, mult) in enumerate(self.multipliers.items()):
            ttk.Label(self.calc_frame, text=f"{stat}:", anchor="e").grid(
                row=i+1, column=0, padx=10, pady=5, sticky="e"
            )
            entry = ttk.Entry(self.calc_frame, width=30, justify="center")
            entry.grid(row=i+1, column=1, padx=10, pady=5, sticky="w")
            self.entries[stat] = entry

        calc_button = ttk.Button(self.calc_frame, text="Calculate Total Points", command=self.calculate_total)
        calc_button.grid(row=len(self.multipliers)+2, column=0, columnspan=2, pady=15)

        self.result_label = ttk.Label(self.calc_frame, text="Total: 0", font=("Segoe UI", 12, "bold"))
        self.result_label.grid(row=len(self.multipliers)+3, column=0, columnspan=2, pady=5)

        self.breakdown_label = ttk.Label(self.calc_frame, text="", justify="center", font=("Segoe UI", 9))
        self.breakdown_label.grid(row=len(self.multipliers)+4, column=0, columnspan=2, pady=5)

    def build_settings_ui(self):
        for widget in self.settings_frame.winfo_children():
            widget.destroy()

        self.settings_frame.columnconfigure(0, weight=1)
        self.settings_frame.columnconfigure(1, weight=1)

        ttk.Label(self.settings_frame, text="Select Preset:", font=("Segoe UI", 10, "bold")).grid(
            row=0, column=0, padx=10, pady=10, sticky="e"
        )

        self.preset_selector = ttk.Combobox(self.settings_frame, values=list(self.presets.keys()), state="readonly")
        self.preset_selector.set(self.current_preset)
        self.preset_selector.grid(row=0, column=1, padx=10, pady=10, sticky="w")
        self.preset_selector.bind("<<ComboboxSelected>>", self.change_preset)

        ttk.Label(self.settings_frame, text="Adjust Multipliers:", font=("Segoe UI", 10, "bold")).grid(
            row=1, column=0, columnspan=2, pady=10
        )

        self.multiplier_entries = {}
        for i, (stat, mult) in enumerate(self.multipliers.items()):
            ttk.Label(self.settings_frame, text=f"{stat}:", anchor="e").grid(
                row=i+2, column=0, padx=10, pady=5, sticky="e"
            )
            entry = ttk.Entry(self.settings_frame, width=15, justify="center")
            entry.insert(0, str(mult))
            entry.grid(row=i+2, column=1, padx=10, pady=5, sticky="w")
            self.multiplier_entries[stat] = entry

        save_button = ttk.Button(self.settings_frame, text="Save Multipliers", command=self.update_multipliers)
        save_button.grid(row=len(self.multipliers)+3, column=0, columnspan=2, pady=15)

    def change_preset(self, event=None):
        self.current_preset = self.preset_selector.get()
        self.multipliers = self.presets[self.current_preset]
        self.settings["last_preset"] = self.current_preset
        save_settings(self.settings)

        self.build_calculator_ui()
        self.build_settings_ui()

    def calculate_total(self):
        try:
            total = 0
            breakdown = []
            for stat, mult in self.multipliers.items():
                value = self.entries[stat].get()
                if value.strip():
                    result = float(value) * mult
                    breakdown.append(f"{stat}: {value} × {mult} = {result}")
                    total += result

            self.result_label.config(text=f"Total Fantasy Points: {total}")

            if breakdown:
                self.breakdown_label.config(text="\n".join(breakdown))
                self.center_window(600, self.expanded_height)
            else:
                self.breakdown_label.config(text="")
                self.center_window(600, self.default_height)

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")

    def update_multipliers(self):
        try:
            for stat, entry in self.multiplier_entries.items():
                self.multipliers[stat] = float(entry.get())
            self.presets[self.current_preset] = self.multipliers
            self.settings["presets"] = self.presets
            save_settings(self.settings)
            messagebox.showinfo("Success", f"Multipliers for {self.current_preset} updated and saved!")

            self.build_calculator_ui()

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for multipliers")

    def center_window(self, width, height):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PointsCalculatorApp(root)
    root.mainloop()
