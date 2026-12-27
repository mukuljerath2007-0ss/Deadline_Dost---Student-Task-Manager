import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
import uuid
from datetime import date

from task_data import tasks

FILE = os.path.join(
    os.path.dirname(__file__),
    "academic_tasks.csv"
)

# Create CSV File
def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "ID", "Task", "Subject", "Deadline", "Status"
            ])

# Load Tasks
def load_tasks():
    create_file()
    loaded_tasks = []

    with open(FILE, "r", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            deadline_value = row.get("Deadline", "")

            try:
                deadline = (
                    date.fromisoformat(deadline_value)
                    if deadline_value else None
                )
            except ValueError:
                deadline = None

            loaded_tasks.append({
                "id": row.get("ID") or str(uuid.uuid4()),
                "task_name": row.get("Task", ""),
                "subject": row.get("Subject", ""),
                "deadline": deadline,
                "status": row.get("Status") or "Pending"
            })
    tasks.clear()
    tasks.extend(loaded_tasks)

# Save Task
def save_tasks():
    create_file()

    with open(FILE, "w", newline="") as f:
        fieldnames = [
            "ID", "Task", "Subject", "Deadline", "Status"
        ]

        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for task in tasks:
            writer.writerow({
                "ID": task["id"],
                "Task": task["task_name"],
                "Subject": task["subject"],
                "Deadline": (
                    task["deadline"].isoformat()
                    if task["deadline"] else ""
                ),
                "Status": task["status"]
            })


# Display Tasks
def display_tasks(table, status="All"):
    for item in table.get_children():
        table.delete(item)

    for task in tasks:
        if status == "All" or task["status"] == status:
            deadline = task["deadline"]

            table.insert(
                "",
                "end",
                values=(
                    task["id"],
                    task["task_name"],
                    task["subject"],
                    deadline.isoformat() if deadline else "Not assigned",
                    task["status"]
                )
            )
# Update Status
def update_status(table, status):
    selected = table.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select a task")
        return

    task_id = str(table.item(selected[0])["values"][0])

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = status
            break

    save_tasks()
    display_tasks(table)

    messagebox.showinfo("Success", "Status Updated")


def create_data_status_page(parent, theme_colors):

    # Main page container
    page = tk.Frame(
        parent,
        bg=theme_colors["background"]
    )

    # Heading
    heading = tk.Label(
        page,
        text="DATA AND STATUS MANAGEMENT",
        font=("Arial", 20, "bold"),
        bg=theme_colors["background"],
        fg=theme_colors["text"]
    )
    heading.pack(pady=15)

    # Description
    description = tk.Label(
        page,
        text="Manage your saved tasks and completion status",
        bg=theme_colors["background"],
        fg=theme_colors["text"]
    )
    description.pack(pady=5)

    # Task Table
    table_frame = tk.Frame(
        page,
        bg=theme_colors["background"]
    )
    table_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=15
    )

    table = ttk.Treeview(
        table_frame,
        columns=("ID", "Task", "Subject", "Deadline", "Status"),
        show="headings"
    )

    for column, heading_text in [
        ("ID", "Task ID"),
        ("Task", "Task Name"),
        ("Subject", "Subject"),
        ("Deadline", "Deadline"),
        ("Status", "Status")
    ]:
        table.heading(column, text=heading_text)

    table.pack(fill="both", expand=True)

    # Buttons
    button_frame = tk.Frame(
        page,
        bg=theme_colors["background"]
    )
    button_frame.pack(pady=10)

    buttons = []

    def create_button(text, command):
        button = tk.Button(
            button_frame,
            text=text,
            command=command
        )
        button.pack(side="left", padx=5)
        buttons.append(button)

    create_button(
        "Load Tasks",
        lambda: (load_tasks(), display_tasks(table))
    )

    create_button(
        "Save Tasks",
        save_tasks
    )

    create_button(
        "Pending Tasks",
        lambda: display_tasks(table, "Pending")
    )

    create_button(
        "Completed Tasks",
        lambda: display_tasks(table, "Completed")
    )

    create_button(
        "Mark Completed",
        lambda: update_status(table, "Completed")
    )

    create_button(
        "Mark Pending",
        lambda: update_status(table, "Pending")
    )

    # Initialize and display shared tasks
    create_file()
    display_tasks(table)

    # Theme Update Function
    def update_theme(new_colors):

        page.configure(
            bg=new_colors["background"]
        )

        heading.configure(
            bg=new_colors["background"],
            fg=new_colors["text"]
        )

        description.configure(
            bg=new_colors["background"],
            fg=new_colors["text"]
        )

        table_frame.configure(
            bg=new_colors["background"]
        )

        button_frame.configure(
            bg=new_colors["background"]
        )

        style = ttk.Style()

        style.configure(
            "Data.Treeview",
            background=new_colors["entry"],
            foreground=new_colors["text"],
            fieldbackground=new_colors["entry"]
        )

        style.configure(
            "Data.Treeview.Heading",
            background=new_colors["sidebar"],
            foreground="#FFFFFF"
        )

        style.map(
            "Data.Treeview",
            background=[("selected", new_colors["accent"])],
            foreground=[("selected", "#FFFFFF")]
        )

        table.configure(style="Data.Treeview")

        for button in buttons:
            button.configure(
                bg=new_colors["accent"],
                fg="#FFFFFF",
                activebackground=new_colors["button"],
                activeforeground="#FFFFFF"
            )

    page.update_theme = update_theme

    update_theme(theme_colors)

    return page
