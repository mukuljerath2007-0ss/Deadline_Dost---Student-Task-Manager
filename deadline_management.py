import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

def create_deadline_page(parent):

    deadline_frame = tk.Frame(
        parent,
        bg="#F1F5F9"
    )
    tasks = []
    reminders = []

    # Add Task
    def add_task():
        name = task_entry.get()
        deadline = date_entry.get()
        if name == "" or deadline == "":
            messagebox.showwarning("Warning", "Please enter all details")
            return
        try:
            deadline = date.fromisoformat(deadline)
        except ValueError:
            messagebox.showerror("Error", "Enter date as YYYY-MM-DD")
            return
        tasks.append([name, deadline])
        messagebox.showinfo("Success", "Task Added Successfully")
        task_entry.delete(0, tk.END)
        date_entry.delete(0, tk.END)
        display_tasks()


    # Calculate Days Remaining
    def days_remaining(deadline):
        return (deadline - date.today()).days


    # Display All Tasks
    def display_tasks():
        task_list.delete(0, tk.END)

        for task in tasks:
            days = days_remaining(task[1])
            task_list.insert(tk.END, task[0] + " - " + str(days) + " days left")


    # Upcoming Deadlines
    def upcoming_deadlines():
        task_list.delete(0, tk.END)

        for task in tasks:
            days = days_remaining(task[1])
            if 0 < days <= 7:
                task_list.insert(tk.END, task[0] + " - Upcoming")


    # Overdue Tasks
    def overdue_tasks():
        task_list.delete(0, tk.END)

        for task in tasks:
            if days_remaining(task[1]) < 0:
                task_list.insert(tk.END, task[0] + " - Overdue")


    # Tasks Due Today
    def due_today():
        task_list.delete(0, tk.END)

        for task in tasks:
            if days_remaining(task[1]) == 0:
                task_list.insert(tk.END, task[0] + " - Due Today")


    # Add and Display Reminders
    def show_reminders():
        reminders.clear()

        for task in tasks:
            days = days_remaining(task[1])
            if 0 <= days <= 7:
                reminders.append(task[0])

        task_list.delete(0, tk.END)

        for reminder in reminders:
            task_list.insert(tk.END, "Reminder: " + reminder)


    # Deadline Alert
    def deadline_alert():
        for task in tasks:
            days = days_remaining(task[1])
            if 0 <= days <= 3:
                messagebox.showwarning(
                    "Deadline Alert",
                    task[0] + " deadline is approaching!"
                )


    # Heading
    tk.Label(deadline_frame, text="DEADLINE MANAGEMENT",
        font=("Arial", 20, "bold"),
        bg="lightblue").pack(pady=15)

    # Task Name
    tk.Label(deadline_frame, text="Enter Task Name",
        bg="lightblue").pack()
    
    task_entry = tk.Entry(deadline_frame, width=35)
    task_entry.pack(pady=5)

    # Deadline Date
    tk.Label(deadline_frame, text="Enter Deadline (YYYY-MM-DD)",
        bg="lightblue").pack()

    date_entry = tk.Entry(deadline_frame, width=35)
    date_entry.pack(pady=5)

    # Add Button
    tk.Button(deadline_frame, text="Add Task",
        command=add_task,
        bg="green", fg="white").pack(pady=10)

    # Task List
    tk.Label(deadline_frame, text="Task List",
        font=("Arial", 14, "bold"),
        bg="lightblue").pack(pady=5)

    task_list = tk.Listbox(deadline_frame, width=55, height=12)
    task_list.pack(pady=10)

    # Buttons
    tk.Button(deadline_frame, text="Show All Tasks",
        command=display_tasks).pack(pady=3)

    tk.Button(deadline_frame, text="Upcoming Deadlines",
        command=upcoming_deadlines).pack(pady=3)

    tk.Button(deadline_frame, text="Overdue Tasks",
        command=overdue_tasks).pack(pady=3)

    tk.Button(deadline_frame, text="Tasks Due Today",
        command=due_today).pack(pady=3)

    tk.Button(deadline_frame, text="Show Reminders",
        command=show_reminders).pack(pady=3)

    tk.Button(deadline_frame, text="Deadline Alert",
        command=deadline_alert,
        bg="orange").pack(pady=5)

    return deadline_frame