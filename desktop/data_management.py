import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from task_data import tasks
from core import store

def load_tasks():
    rows = store.list_tasks()
    for row in rows:
        row["deadline"] = date.fromisoformat(row["deadline"]) if row["deadline"] else None
    tasks[:] = rows

# Run a change, show any error, then reload
def run(action, *args):
    try:
        action(*args)
        return True
    except store.TaskError as e:
        messagebox.showerror(e.title, str(e))
        return False
    finally:
        load_tasks()

def save_tasks():
    messagebox.showinfo("Saved", "All changes are already saved to the database.")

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

    if not run(store.set_status, task_id, status):
        return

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
    display_tasks(table)
    page.refresh = lambda: display_tasks(table)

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
