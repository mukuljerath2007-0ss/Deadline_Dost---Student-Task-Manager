
import tkinter as tk
from tkinter import ttk

from task_management import create_task_page
from deadline_management import create_deadline_page
from core import store
from core.theme import THEMES
from extras import create_ai_page, create_profile_page
from data_management import create_data_status_page, load_tasks
from datetime import date
from task_data import tasks

# Theme settings
current_theme = "light"
theme_colors = THEMES[current_theme]
store.init()
load_tasks()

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
    "Data & Status",
    "AI Assistant",
    "My Profile"
]

def create_dashboard(parent, theme_colors):

    dashboard = tk.Frame(
        parent,
        bg=theme_colors["background"]
    )

    # Dashboard heading
    heading = tk.Label(
        dashboard,
        text="Welcome to Deadline Dost",
        font=("Arial", 23, "bold"),
        bg=theme_colors["background"],
        fg=theme_colors["text"]
    )
    heading.pack(anchor="w", padx=25, pady=20)

    subtitle = tk.Label(
        dashboard,
        text="Here's your academic progress at a glance.",
        font=("Arial", 11),
        bg=theme_colors["background"],
        fg=theme_colors["text"]
    )
    subtitle.pack(anchor="w", padx=25)

    # Statistics cards
    stats_frame = tk.Frame(
        dashboard,
        bg=theme_colors["background"]
    )
    stats_frame.pack(fill="x", padx=20, pady=25)

    cards = {}          # Stores the number labels
    card_frames = {}    # Stores the actual card Frames
    card_titles = {}    # Stores the card title labels

    card_names = [
        "Total Tasks",
        "Pending Tasks",
        "Completed Tasks",
        "Overdue Tasks"
    ]

    for index, name in enumerate(card_names):

        card = tk.Frame(
            stats_frame,
            bg=theme_colors["card"],
            padx=15,
            pady=15
        )
        card.grid(
            row=0,
            column=index,
            padx=7,
            sticky="nsew"
        )

        title = tk.Label(
            card,
            text=name,
            bg=theme_colors["card"],
            fg=theme_colors["text"],
            font=("Arial", 10, "bold")
        )
        title.pack()

        value = tk.Label(
            card,
            text="0",
            bg=theme_colors["card"],
            fg=theme_colors["accent"],
            font=("Arial", 23, "bold")
        )
        value.pack(pady=8)

        card_frames[name] = card
        card_titles[name] = title
        cards[name] = value

        stats_frame.grid_columnconfigure(index, weight=1)

    progress_label = tk.Label(dashboard, bg=theme_colors["background"], fg=theme_colors["text"])
    progress_label.pack(anchor="w", padx=25)
    progress = ttk.Progressbar(dashboard, maximum=100)
    progress.pack(fill="x", padx=25)

    # Upcoming deadlines
    upcoming_heading = tk.Label(
        dashboard,
        text="Upcoming Deadlines",
        font=("Arial", 16, "bold"),
        bg=theme_colors["background"],
        fg=theme_colors["text"]
    )
    upcoming_heading.pack(anchor="w", padx=25, pady=10)

    upcoming_list = tk.Listbox(
        dashboard,
        height=7,
        bg=theme_colors["card"],
        fg=theme_colors["text"],
        font=("Arial", 11),
        selectbackground=theme_colors["accent"]
    )
    upcoming_list.pack(fill="x", padx=25, pady=5)

    # Refresh dashboard data
    def refresh_dashboard():

        total = len(tasks)

        pending = sum(
            1 for task in tasks
            if task["status"] == "Pending"
        )

        completed = sum(
            1 for task in tasks
            if task["status"] == "Completed"
        )

        overdue = sum(
            1 for task in tasks
            if task["deadline"] is not None
            and task["deadline"] < date.today()
            and task["status"] == "Pending"
        )

        cards["Total Tasks"].configure(text=str(total))
        cards["Pending Tasks"].configure(text=str(pending))
        cards["Completed Tasks"].configure(text=str(completed))
        cards["Overdue Tasks"].configure(text=str(overdue))

        percent = round(completed * 100 / total) if total else 0
        progress["value"] = percent
        progress_label.configure(text=f"Overall progress: {percent}%")
        name = store.get_profile().get("name")
        heading.configure(text=f"Welcome, {name}" if name else "Welcome to Deadline Dost")

        upcoming_list.delete(0, tk.END)

        upcoming_tasks = sorted(
            [
                task for task in tasks
                if task["deadline"] is not None
                and task["deadline"] >= date.today()
                and task["status"] == "Pending"
            ],
            key=lambda task: task["deadline"]
        )

        for task in upcoming_tasks[:5]:
            upcoming_list.insert(
                tk.END,
                f'{task["task_name"]} - {task["deadline"]}'
            )

        if not upcoming_tasks:
            upcoming_list.insert(
                tk.END,
                "No upcoming deadlines."
            )

    # Update dashboard colors when the theme changes
    def update_theme(theme_colors):

        dashboard.configure(bg=theme_colors["background"])

        heading.configure(
            bg=theme_colors["background"],
            fg=theme_colors["text"]
        )

        subtitle.configure(
            bg=theme_colors["background"],
            fg=theme_colors["text"]
        )

        progress_label.configure(bg=theme_colors["background"], fg=theme_colors["text"])
        stats_frame.configure(bg=theme_colors["background"])

        for name, card in card_frames.items():
            card.configure(bg=theme_colors["card"])

            card_titles[name].configure(
                bg=theme_colors["card"],
                fg=theme_colors["text"]
            )

            cards[name].configure(
                bg=theme_colors["card"],
                fg=theme_colors["accent"]
            )

        upcoming_heading.configure(
            bg=theme_colors["background"],
            fg=theme_colors["text"]
        )

        upcoming_list.configure(
            bg=theme_colors["card"],
            fg=theme_colors["text"],
            selectbackground=theme_colors["accent"]
        )

    # Refresh Dashboard Button
    refresh_button = tk.Button(
        dashboard,
        text="Refresh Dashboard",
        command=refresh_dashboard,
        bg=theme_colors["accent"],
        fg="white",
        activebackground=theme_colors["button"],
        activeforeground="white",
        font=("Arial", 10, "bold"),
        relief="flat",
        padx=15,
        pady=8
    )

    refresh_button.pack(anchor="e", padx=25, pady=10)
    refresh_button.configure(
        bg=theme_colors["accent"],
        fg="white",
        activebackground=theme_colors["button"],
        activeforeground="white"
    )

    dashboard.refresh_dashboard = refresh_dashboard
    dashboard.update_theme = update_theme

    refresh_dashboard()

    return dashboard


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

data_page = create_data_status_page(
    pages["Data & Status"],
    theme_colors
)
data_page.pack(fill="both", expand=True)

dashboard_page = create_dashboard(
    pages["Dashboard"],
    theme_colors
)

dashboard_page.pack(fill="both", expand=True)


ai_page = create_ai_page(pages["AI Assistant"], theme_colors)
ai_page.pack(fill="both", expand=True)
profile_page = create_profile_page(pages["My Profile"], theme_colors)
profile_page.pack(fill="both", expand=True)


# Function to switch pages
def show_page(page_name):

    for page in pages.values():
        page.pack_forget()

    pages[page_name].pack(fill="both", expand=True)

    load_tasks()   # pick up changes made on the website
    for view in (task_page, deadline_page, data_page):
        view.refresh()

    if page_name == "Dashboard":
        dashboard_page.refresh_dashboard()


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
    data_page.update_theme(theme_colors)
    dashboard_page.update_theme(theme_colors)
    ai_page.update_theme(theme_colors)
    profile_page.update_theme(theme_colors)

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
