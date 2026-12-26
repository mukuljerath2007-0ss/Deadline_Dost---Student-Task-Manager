
import tkinter as tk
from tkinter import ttk

from task_management import create_task_page
from deadline_management import create_deadline_page
from theme import THEMES


# Theme settings
current_theme = "light"
theme_colors = THEMES[current_theme]


# Main application window
root = tk.Tk()
root.title("DEADLINE DOST - Student Task Manager")
root.geometry("1100x700")
root.minsize(900, 600)

root.configure(bg=theme_colors["background"])


# Application heading
root_label = tk.Label(
    root,
    text="DEADLINE DOST",
    font=("Arial", 24, "bold"),
    bg=theme_colors["sidebar"],
    fg="white",
    pady=20
)
root_label.pack(fill="x")


# Main layout
main_frame = tk.Frame(
    root,
    bg=theme_colors["background"]
)
main_frame.pack(fill="both", expand=True)


# Sidebar
sidebar = tk.Frame(
    main_frame,
    bg=theme_colors["sidebar"],
    width=230
)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)


# Content area
content_area = tk.Frame(
    main_frame,
    bg=theme_colors["background"]
)
content_area.pack(side="right", fill="both", expand=True)


# Store application pages
pages = {}

menu_items = [
    "Dashboard",
    "Task Management",
    "Deadline Management",
    "Data & Status"
]


# Create pages
for page_name in menu_items:
    page = tk.Frame(
        content_area,
        bg=theme_colors["background"]
    )
    pages[page_name] = page


# Load Task Management page
task_page = create_task_page(
    pages["Task Management"],
    theme_colors
)
task_page.pack(fill="both", expand=True)


# Load Deadline Management page
deadline_page = create_deadline_page(
    pages["Deadline Management"],
    theme_colors
    )
deadline_page.pack(fill="both", expand=True)


# Function to switch pages
def show_page(page_name):

    for page in pages.values():
        page.pack_forget()

    pages[page_name].pack(fill="both", expand=True)


# Sidebar heading
menu_heading = tk.Label(
    sidebar,
    text="MAIN MENU",
    font=("Arial", 11, "bold"),
    bg=theme_colors["sidebar"],
    fg="#94A3B8"
)
menu_heading.pack(pady=25)


# Store navigation buttons
sidebar_buttons = []


# Navigation buttons
for item in menu_items:

    button = tk.Button(
        sidebar,
        text=item,
        command=lambda name=item: show_page(name),
        font=("Arial", 11),
        bg=theme_colors["button"],
        fg="white",
        activebackground=theme_colors["accent"],
        activeforeground="white",
        relief="flat",
        anchor="w",
        padx=15,
        pady=12
    )

    button.pack(fill="x", padx=12, pady=5)

    sidebar_buttons.append(button)


# Theme toggle button
theme_button = tk.Button(
    sidebar,
    text="Switch to Dark Mode",
    command=lambda: toggle_theme(),
    font=("Arial", 10, "bold"),
    bg=theme_colors["accent"],
    fg="white",
    activebackground=theme_colors["button"],
    activeforeground="white",
    relief="flat",
    pady=10
)
theme_button.pack(side="bottom", fill="x", padx=12, pady=20)


# Function to switch between Light and Dark themes
def toggle_theme():

    global current_theme, theme_colors

    # Change the selected theme
    if current_theme == "light":
        current_theme = "dark"
    else:
        current_theme = "light"

    # Load selected theme colours
    theme_colors = THEMES[current_theme]

    # Update main application
    root.configure(bg=theme_colors["background"])
    root_label.configure(bg=theme_colors["sidebar"])

    main_frame.configure(bg=theme_colors["background"])
    sidebar.configure(bg=theme_colors["sidebar"])
    content_area.configure(bg=theme_colors["background"])

    # Update page backgrounds
    for page in pages.values():
        page.configure(bg=theme_colors["background"])
        task_page.update_theme(theme_colors)
        deadline_page.update_theme(theme_colors)

    # Update sidebar heading
    menu_heading.configure(bg=theme_colors["sidebar"])

    # Update navigation buttons
    for button in sidebar_buttons:
        button.configure(
            bg=theme_colors["button"],
            fg="white",
            activebackground=theme_colors["accent"],
            activeforeground="white"
        )

    # Update theme button
    theme_button.configure(
        text=(
            "Switch to Dark Mode"
            if current_theme == "light"
            else "Switch to Light Mode"
        ),
        bg=theme_colors["accent"]
    )


# Open Dashboard initially
show_page("Dashboard")


# Run application
root.mainloop()
