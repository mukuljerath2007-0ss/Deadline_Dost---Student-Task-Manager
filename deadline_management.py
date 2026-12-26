
import tkinter as tk
from tkinter import messagebox
from datetime import date


def create_deadline_page(parent, theme_colors):

    # Main page container
    deadline_frame = tk.Frame(
        parent,
        bg=theme_colors["background"]
    )

    tasks = []
    reminders = []

    # Add Task
    def add_task():
        name = task_entry.get().strip()
        deadline = date_entry.get().strip()

        if name == "" or deadline == "":
            messagebox.showwarning(
                "Warning",
                "Please enter all details"
            )
            return

        try:
            deadline = date.fromisoformat(deadline)

        except ValueError:
            messagebox.showerror(
                "Error",
                "Enter date as YYYY-MM-DD"
            )
            return

        tasks.append([name, deadline])

        messagebox.showinfo(
            "Success",
            "Task Added Successfully"
        )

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

            task_list.insert(
                tk.END,
                task[0] + " - " + str(days) + " days left"
            )


    # Upcoming Deadlines
    def upcoming_deadlines():
        task_list.delete(0, tk.END)

        for task in tasks:
            days = days_remaining(task[1])

            if 0 < days <= 7:
                task_list.insert(
                    tk.END,
                    task[0] + " - Upcoming"
                )


    # Overdue Tasks
    def overdue_tasks():
        task_list.delete(0, tk.END)

        for task in tasks:
            if days_remaining(task[1]) < 0:
                task_list.insert(
                    tk.END,
                    task[0] + " - Overdue"
                )


    # Tasks Due Today
    def due_today():
        task_list.delete(0, tk.END)

        for task in tasks:
            if days_remaining(task[1]) == 0:
                task_list.insert(
                    tk.END,
                    task[0] + " - Due Today"
                )


    # Add and Display Reminders
    def show_reminders():
        reminders.clear()

        for task in tasks:
            days = days_remaining(task[1])

            if 0 <= days <= 7:
                reminders.append(task[0])

        task_list.delete(0, tk.END)

        for reminder in reminders:
            task_list.insert(
                tk.END,
                "Reminder: " + reminder
            )


    # Deadline Alert
    def deadline_alert():
        for task in tasks:
            days = days_remaining(task[1])

            if 0 <= days <= 3:
                messagebox.showwarning(
                    "Deadline Alert",
                    task[0] + " deadline is approaching!"
                )


    # ---------------------------------
    # HEADING
    # ---------------------------------

    heading_label = tk.Label(
        deadline_frame,
        text="DEADLINE MANAGEMENT",
        font=("Arial", 20, "bold"),
        bg=theme_colors["background"],
        fg=theme_colors["text"]
    )
    heading_label.pack(pady=15)


    # ---------------------------------
    # TASK NAME
    # ---------------------------------

    task_name_label = tk.Label(
        deadline_frame,
        text="Enter Task Name",
        bg=theme_colors["background"],
        fg=theme_colors["text"]
    )
    task_name_label.pack()

    task_entry = tk.Entry(
        deadline_frame,
        width=35,
        bg=theme_colors["entry"],
        fg=theme_colors["text"],
        insertbackground=theme_colors["text"]
    )
    task_entry.pack(pady=5)


    # ---------------------------------
    # DEADLINE DATE
    # ---------------------------------

    deadline_date_label = tk.Label(
        deadline_frame,
        text="Enter Deadline (YYYY-MM-DD)",
        bg=theme_colors["background"],
        fg=theme_colors["text"]
    )
    deadline_date_label.pack()

    date_entry = tk.Entry(
        deadline_frame,
        width=35,
        bg=theme_colors["entry"],
        fg=theme_colors["text"],
        insertbackground=theme_colors["text"]
    )
    date_entry.pack(pady=5)


    # ---------------------------------
    # ADD TASK BUTTON
    # ---------------------------------

    add_button = tk.Button(
        deadline_frame,
        text="Add Task",
        command=add_task,
        bg=theme_colors["accent"],
        fg="white",
        activebackground=theme_colors["button"],
        activeforeground="white"
    )
    add_button.pack(pady=10)


    # ---------------------------------
    # TASK LIST
    # ---------------------------------

    task_list_label = tk.Label(
        deadline_frame,
        text="Task List",
        font=("Arial", 14, "bold"),
        bg=theme_colors["background"],
        fg=theme_colors["text"]
    )
    task_list_label.pack(pady=5)

    task_list = tk.Listbox(
        deadline_frame,
        width=55,
        height=12,
        bg=theme_colors["entry"],
        fg=theme_colors["text"],
        selectbackground=theme_colors["accent"],
        selectforeground="#FFFFFF"
    )
    task_list.pack(pady=10)


    # ---------------------------------
    # DEADLINE MANAGEMENT BUTTONS
    # ---------------------------------

    show_all_button = tk.Button(
        deadline_frame,
        text="Show All Tasks",
        command=display_tasks,
        bg=theme_colors["accent"],
        fg="white"
    )
    show_all_button.pack(pady=3)

    upcoming_button = tk.Button(
        deadline_frame,
        text="Upcoming Deadlines",
        command=upcoming_deadlines,
        bg=theme_colors["accent"],
        fg="white"
    )
    upcoming_button.pack(pady=3)

    overdue_button = tk.Button(
        deadline_frame,
        text="Overdue Tasks",
        command=overdue_tasks,
        bg=theme_colors["accent"],
        fg="white"
    )
    overdue_button.pack(pady=3)

    due_today_button = tk.Button(
        deadline_frame,
        text="Tasks Due Today",
        command=due_today,
        bg=theme_colors["accent"],
        fg="white"
    )
    due_today_button.pack(pady=3)

    reminders_button = tk.Button(
        deadline_frame,
        text="Show Reminders",
        command=show_reminders,
        bg=theme_colors["accent"],
        fg="white"
    )
    reminders_button.pack(pady=3)

    alert_button = tk.Button(
        deadline_frame,
        text="Deadline Alert",
        command=deadline_alert,
        bg=theme_colors["danger"],
        fg="white"
    )
    alert_button.pack(pady=5)


    # ---------------------------------
    # UPDATE THEME FUNCTION
    # ---------------------------------

    def update_theme(new_colors):

        # Main page
        deadline_frame.configure(
            bg=new_colors["background"]
        )

        # Heading and labels
        for label in [
            heading_label,
            task_name_label,
            deadline_date_label,
            task_list_label
        ]:
            label.configure(
                bg=new_colors["background"],
                fg=new_colors["text"]
            )

        # Input fields
        for entry in [task_entry, date_entry]:
            entry.configure(
                bg=new_colors["entry"],
                fg=new_colors["text"],
                insertbackground=new_colors["text"]
            )

        # Task list
        task_list.configure(
            bg=new_colors["entry"],
            fg=new_colors["text"],
            selectbackground=new_colors["accent"],
            selectforeground="#FFFFFF"
        )

        # Regular buttons
        for button in [
            add_button,
            show_all_button,
            upcoming_button,
            overdue_button,
            due_today_button,
            reminders_button
        ]:
            button.configure(
                bg=new_colors["accent"],
                fg="#FFFFFF",
                activebackground=new_colors["button"],
                activeforeground="#FFFFFF"
            )

        # Deadline alert button
        alert_button.configure(
            bg=new_colors["danger"],
            fg="#FFFFFF",
            activebackground=new_colors["button"],
            activeforeground="#FFFFFF"
        )


    # Attach theme function to page
    deadline_frame.update_theme = update_theme

    # Apply initial theme
    update_theme(theme_colors)

    return deadline_frame
