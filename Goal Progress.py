import tkinter as tk
import json
import os

# ===== CONFIGURE YOUR GOAL =====
goal_title = "Trade Leads"
goal_target = 20
progress_file = "goal_progress.json"  # file to store progress
# ===============================

# Load saved progress if exists
if os.path.exists(progress_file):
    try:
        with open(progress_file, "r") as f:
            data = json.load(f)
            goal_current = data.get("current", 0)
    except:
        goal_current = 0
else:
    goal_current = 0

def save_progress():
    """Save the current progress to a JSON file."""
    with open(progress_file, "w") as f:
        json.dump({"current": goal_current}, f)

def update_progress():
    """Update the progress bar and label."""
    global goal_current
    # Clamp value
    if goal_current < 0:
        goal_current = 0
    elif goal_current > goal_target:
        goal_current = goal_target
    
    progress_percent = (goal_current / goal_target) * 100
    progress_label.config(text=f"{goal_current} / {goal_target}")
    
    # Color coding: red <50%, yellow 50–80%, green >80%
    if progress_percent < 50:
        color = "#ff4d4d"
    elif progress_percent < 80:
        color = "#ffd11a"
    else:
        color = "#00b33c"
    
    canvas.delete("bar")
    canvas.create_rectangle(0, 0, 1.6*goal_current*10, 20, fill=color, tags="bar")
    
    save_progress()  # save automatically on every update

# Increment/decrement functions
def increment():
    global goal_current
    goal_current += 1
    update_progress()

def decrement():
    global goal_current
    goal_current -= 1
    update_progress()

# Create main window
root = tk.Tk()
root.title("Goal Tracker")
root.geometry("200x120")
root.resizable(False, False)
root.attributes("-topmost", True)
root.configure(bg="#1e1e1e")

# Title
title_label = tk.Label(root, text=goal_title, font=("Arial", 12, "bold"), bg="#1e1e1e", fg="white")
title_label.pack(pady=(5,0))

# Progress label
progress_label = tk.Label(root, text=f"{goal_current} / {goal_target}", font=("Arial", 10), bg="#1e1e1e", fg="white")
progress_label.pack(pady=(0,5))

# Progress bar
canvas = tk.Canvas(root, width=160, height=20, bg="#444444", highlightthickness=0)
canvas.pack(pady=(0,5))

# Buttons
button_frame = tk.Frame(root, bg="#1e1e1e")
button_frame.pack()
dec_button = tk.Button(button_frame, text="-", width=3, command=decrement)
dec_button.pack(side="left", padx=5)
inc_button = tk.Button(button_frame, text="+", width=3, command=increment)
inc_button.pack(side="left", padx=5)

# Initialize
update_progress()

root.mainloop()
