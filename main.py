import tkinter as tk
from tkinter import ttk
from task_management import create_task_page
from deadline_management import create_deadline_page

# Main application window
root = tk.Tk()

root.title("DEADLINE DOST - Student Task Manager")
root.geometry("1100x700")
root.minsize(900, 600)

# Main background
root.configure(bg="#F1F5F9")

# Application heading
root_label = tk.Label(
    root,
    text="DEADLINE DOST",
    font=("Arial", 24, "bold"),
    bg="#1E293B",
    fg="white",
    pady=20
)

root_label.pack(fill="x")

# Main layout
main_frame = tk.Frame(root, bg="#F1F5F9")
main_frame.pack(fill="both", expand=True)

# Sidebar
sidebar = tk.Frame(
    main_frame,
    bg="#1E293B",
    width=230
)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

# Content area
content_area = tk.Frame(
    main_frame,
    bg="#F1F5F9"
)
content_area.pack(side="right", fill="both", expand=True)

# Store application pages
pages = {}


# Create pages
for page_name in [
    "Dashboard",
    "Task Management",
    "Deadline Management",
    "Data & Status"
]:
    page = tk.Frame(content_area, bg="#F1F5F9")
    pages[page_name] = page

task_page = create_task_page(pages["Task Management"])
task_page.pack(fill="both",expand=True)

deadline_page = create_deadline_page(pages["Deadline Management"])
deadline_page.pack(fill="both", expand=True)


# Function to switch pages
def show_page(page_name):

    for page in pages.values():
        page.pack_forget()

    pages[page_name].pack(fill="both", expand=True)

# Sidebar heading
tk.Label(
    sidebar,
    text="MAIN MENU",
    font=("Arial", 11, "bold"),
    bg="#1E293B",
    fg="#94A3B8"
).pack(pady=25)

# Navigation buttons
menu_items = [
    "Dashboard",
    "Task Management",
    "Deadline Management",
    "Data & Status",
]

for item in menu_items:
    tk.Button(
        sidebar,
        text=item,
        command=lambda name=item: show_page(name),
        font=("Arial", 11),
        bg="#334155",
        fg="white",
        activebackground="#2563EB",
        activeforeground="white",
        relief="flat",
        anchor="w",
        padx=15,
        pady=12
    ).pack(fill="x", padx=12, pady=5)


show_page("Dashboard")
root.mainloop()
