import tkinter as tk
import tkinter as tk
from tkinter import ttk, messagebox
import json, os

SETTINGS_FILE = "settings.json"

# Default multipliers if no file exists
default_multipliers = {
    "Singles (S)": 3.0,
    "Doubles (2B)": 5.0,
    "Triples (TB)": 8.0,
    "Home Runs (HR)": 10.0,
    "Runs (R)": 2.0,
    "Runs Batted In (RBI)": 2.0,
    "Walks (BB)": 2.0,
    "Hit By Pitch (K)": 2.0,
    "Stolen Bases (SB)": 5.0

}

# Load settings from file
def load_multipliers():
    if os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE, "r") as f:
            return json.load(f)
    return default_multipliers.copy()

# Save settings to file
def save_multipliers(multipliers):
    with open(SETTINGS_FILE, "w") as f:
        json.dump(multipliers, f, indent=4)

class PointsCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Points Calculator")

        # Load multipliers
        self.multipliers = load_multipliers()

        # Window size + center on screen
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

        # Notebook (tabs)
        notebook = ttk.Notebook(root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Calculator tab
        calc_frame = ttk.Frame(notebook)
        notebook.add(calc_frame, text="Calculator")

        # Configure grid for centering
        calc_frame.columnconfigure(0, weight=1)
        calc_frame.columnconfigure(1, weight=1)

        self.entries = {}
        for i, (stat, mult) in enumerate(self.multipliers.items()):
            ttk.Label(calc_frame, text=f"{stat}:", anchor="e").grid(
                row=i, column=0, padx=10, pady=5, sticky="e"
            )
            entry = ttk.Entry(calc_frame, width=30, justify="center")
            entry.grid(row=i, column=1, padx=10, pady=5, sticky="w")
            self.entries[stat] = entry

        calc_button = ttk.Button(calc_frame, text="Calculate Total Points", command=self.calculate_total)
        calc_button.grid(row=len(self.multipliers), column=0, columnspan=2, pady=15)

        self.result_label = ttk.Label(calc_frame, text="Total: 0", font=("Segoe UI", 12, "bold"))
        self.result_label.grid(row=len(self.multipliers)+1, column=0, columnspan=2, pady=5)

        self.breakdown_label = ttk.Label(calc_frame, text="", justify="center", font=("Segoe UI", 9))
        self.breakdown_label.grid(row=len(self.multipliers)+2, column=0, columnspan=2, pady=5)

        # Settings tab
        settings_frame = ttk.Frame(notebook)
        notebook.add(settings_frame, text="Settings")

        settings_frame.columnconfigure(0, weight=1)
        settings_frame.columnconfigure(1, weight=1)

        ttk.Label(settings_frame, text="Adjust Multipliers:", font=("Segoe UI", 10, "bold")).grid(
            row=0, column=0, columnspan=2, pady=10
        )

        self.multiplier_entries = {}
        for i, (stat, mult) in enumerate(self.multipliers.items()):
            ttk.Label(settings_frame, text=f"{stat}:", anchor="e").grid(
                row=i+1, column=0, padx=10, pady=5, sticky="e"
            )
            entry = ttk.Entry(settings_frame, width=15, justify="center")
            entry.insert(0, str(mult))
            entry.grid(row=i+1, column=1, padx=10, pady=5, sticky="w")
            self.multiplier_entries[stat] = entry

        save_button = ttk.Button(settings_frame, text="Save Multipliers", command=self.update_multipliers)
        save_button.grid(row=len(self.multipliers)+2, column=0, columnspan=2, pady=15)

    def center_window(self, width, height):
        """Centers the window on the screen with given size."""
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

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
                # Expand window if breakdown visible
                self.center_window(450, self.expanded_height)
            else:
                self.breakdown_label.config(text="")
                # Reset to default compact height
                self.center_window(450, self.default_height)

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")

    def update_multipliers(self):
        try:
            for stat, entry in self.multiplier_entries.items():
                self.multipliers[stat] = float(entry.get())
            save_multipliers(self.multipliers)
            messagebox.showinfo("Success", "Multipliers updated and saved!")

            # Refresh labels in calculator tab
            for i, (stat, mult) in enumerate(self.multipliers.items()):
                calc_label = self.root.nametowidget(f"!notebook.!frame.!label{i}")
                calc_label.config(text=f"{stat} (x{mult}):")

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for multipliers")

if __name__ == "__main__":
    root = tk.Tk()
    app = PointsCalculatorApp(root)
    root.mainloop()