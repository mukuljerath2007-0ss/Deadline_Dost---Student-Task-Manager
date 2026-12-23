import tkinter as tk
from tkinter import ttk, messagebox


def create_main_window():

    # Main root window
    root = tk.Tk()
    tasks = []
    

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
        text="Manage Your Academic Tasks Smartly",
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
        task_name = task_entry.get().strip()
        subject = subject_entry.get().strip()

        if not task_name or not subject:
            messagebox.showwarning(
                "Missing Information",
                "Please enter both task name and subject."
            )

        else:
            tasks.append({
                "task_name": task_name,
                "subject": subject
            })
            task_entry.delete(0, tk.END)
            subject_entry.delete(0, tk.END)
            print(tasks)
            display_tasks()


    # Add task Button
    add_task_button = tk.Button(
        root,
        text="+ Add Task",
        command=add_task,
        bg="#F4F6F9"
    )
    add_task_button.pack(pady=5)

    # Taskbox
    task_listbox = tk.Listbox(
        root,
        font=("Arial", 11),
        width=50,
        height=10
    )
    task_listbox.pack(pady=15)


    def delete_task():
        selected_option = task_listbox.curselection()

        if selected_option:
            tasks.pop(selected_option[0])

        display_tasks()

    delete_task_button = tk.Button(
        root,
        text="Delete Selected Task",
        command=delete_task,
        bg="#F4F6F9"
    )
    delete_task_button.pack(pady=5)

    def display_tasks():
        task_listbox.delete(0, tk.END)

        for task in tasks:
            task_listbox.insert(
                tk.END,
                f"{task['task_name']} - {task['subject']}"
            )
    return root
