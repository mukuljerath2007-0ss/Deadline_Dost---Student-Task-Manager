import tkinter as tk
from tkinter import ttk, messagebox


def create_main_window():

    # Main root window
    root = tk.Tk()

    # Window's title
    root.title("DEADLINE DOST - Student Task Manager")
    root.geometry("1000x650")
    root.minsize(800, 500)

    # Background settings
    root.configure(bg="#F4F6F9")

    # Application heading (Title of application)
    heading = tk.Label(
        root, 
        text="DEADLINE DOST",
        font=("Arial", 24, "bold"),
        bg="#F4F6F9",
        fg="#2563EB"
    )
    heading.pack(pady=25)

    # Subheading of application
    subtitle = tk.Label(
        root,
        text="Manage Your Acedemic Tasks Smartly",
        font=("Arial", 12),
        bg="#F4F6F9",
        fg="#555555"
    )
    subtitle.pack()

    # Task name label
    task_label = tk.Label(
        root, 
        text="Enter Task Name:",
        font=("Arial", 11),
        bg="#F4F6F9"
    )
    task_label.pack(pady=10)

    task_entry = tk.Entry(
        root,
        font=("Arial", 12),
        width=35
    )
    task_entry.pack(pady=5)

    # Subject label
    subject_label = tk.Label(
        root,
        text="Enter Subject:",
        font=("Arial", 11),
        bg="#F4F6F9"
    )
    subject_label.pack(pady=10)

    subject_entry = tk.Entry(
        root,
        font=("Arial", 12),
        width=35,
    )
    subject_entry.pack(pady=5)


    def add_task():
        task_name = task_entry.get()
        subject = subject_entry.get()

        if not task_name or not subject:
            messagebox.showwarning(
                "Missing Information",
                "Please enter both task name and subject."
            )

        else:
            print("Task Name:", task_name)
            print("Subject:", subject)

    # Add task Button
    add_task_button = tk.Button(
        root,
        text="+ Add Task",
        command=add_task,
        bg="#F4F6F9"
    )
    add_task_button.pack(pady=5)

    return root