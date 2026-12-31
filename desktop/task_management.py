import tkinter as tk
from tkinter import ttk, messagebox
from task_data import tasks
import uuid
from data_management import save_tasks,load_tasks


def create_task_page(parent, theme_colors):

   # Main page container
    page_container = tk.Frame(parent, bg="#F1F5F9")

    # Canvas for scrolling
    canvas = tk.Canvas(
        page_container,
        bg="#F1F5F9",
        highlightthickness=0
    )

    # Vertical scrollbar
    scrollbar = ttk.Scrollbar(
        page_container,
        orient="vertical",
        command=canvas.yview
    )

    canvas.configure(yscrollcommand=scrollbar.set)

    # Frame inside canvas
    scrollable_frame = tk.Frame(
        canvas,
        bg="#F1F5F9"
    )

    # Update scrollable area
    scrollable_frame.bind(
        "<Configure>",
        lambda event: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    canvas_window = canvas.create_window(
        (0, 0),
        window=scrollable_frame,
        anchor="nw"
    )

    # Keep inner frame width equal to canvas width
    canvas.bind(
        "<Configure>",
        lambda event: canvas.itemconfigure(
            canvas_window,
            width=event.width
        )
    )

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    
    
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Primary.TButton",
        background="#2563EB",
        foreground="#FFFFFF",
        font=("Arial", 11, "bold"),
        padding=(15,8)
    )



    style.map(
        "Primary.TButton",
        background=[("active", "#1D4ED8")]
    )

    style.configure(
        "Danger.TButton",
        background="#DC2626",
        foreground="#FFFFFF",
        font=("Arial", 10, "bold"),
        padding=(12,8)
    )

    style.map(
        "Danger.TButton",
        background=[("active", "#B91C1C")]
    )

    # Adding Form Frame to App
    header_frame = tk.Frame(
        scrollable_frame,
        bg="#1E293B",
        height=100
    )

    form_frame = tk.Frame(
        scrollable_frame,
        bg="#FFFFFF",
        padx=30,
        pady=20
    )
    form_frame.pack(pady=25)

    tasks_frame = tk.Frame(
        scrollable_frame,
        bg="#FFFFFF",
        padx=20,
        pady=15
    )
    tasks_frame.pack(pady=20)

    tasks_title = tk.Label(
        tasks_frame,
        text="Your Tasks",
        font=("Arial", 16, "bold"),
        bg="#FFFFFF",
        fg="#1E293B"
    )

    tasks_title.pack(pady=10)

    # Application heading (Title of application)
    form_title = tk.Label(
        form_frame,
        text="Create New Task",
        font=("Arial", 16, "bold"),
        bg="#FFFFFF",
        fg="#1E293B"
    )
    form_title.pack(pady=10)

    # Task name label
    task_label = tk.Label(
        form_frame, 
        text="Enter Task Name:",
        font=("Arial", 11, "bold"),
        bg="#FFFFFF",
        fg="#334155"
    )
    task_label.pack(pady=10)

    task_entry = tk.Entry(
        form_frame,
        font=("Arial", 12),
        width=35,
        bg="#F8FAFC",
        fg="#1E293B",
        relief="flat",
        bd=0,
        highlightthickness=1,
        highlightbackground="#CBD5E1",
        highlightcolor="#2563EB"
    )
    task_entry.pack(pady=5)

    # Subject label
    subject_label = tk.Label(
        form_frame,
        text="Enter Subject:",
        font=("Arial", 11, "bold"),
        bg="#FFFFFF",
        fg="#334155"
    )
    subject_label.pack(pady=10)

    subject_entry = tk.Entry(
        form_frame,
        font=("Arial", 12),
        width=35,bg="#F8FAFC",
        fg="#1E293B",
        relief="flat",
        bd=0,
        highlightthickness=1,
        highlightbackground="#CBD5E1",
        highlightcolor="#2563EB"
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
                "id": str(uuid.uuid4()),
                "task_name": task_name,
                "subject": subject,
                "deadline": None,
                "status": "Pending"
            })
            save_tasks()
            task_entry.delete(0, tk.END)
            subject_entry.delete(0, tk.END)
            print(tasks)
            display_tasks()


    # Add task Button
    add_task_button = ttk.Button(
        form_frame,
        text="+ Add Task",
        command=add_task,
        style="Primary.TButton"
    )
    add_task_button.pack(pady=5)

    # Taskbox
    task_listbox = tk.Listbox(
        tasks_frame,
        font=("Arial", 11),
        width=50,
        height=8,
        bg="#F8FAFC",
        fg="#1E293B",
        selectbackground="#2563EB",
        selectforeground="#FFFFFF",
        relief="flat",
        bd=0,
        highlightthickness=1,
        highlightbackground="#CBD5E1"
    )
    task_listbox.pack(pady=15)


    def delete_task():
        selected_option = task_listbox.curselection()

        if selected_option:
            tasks.pop(selected_option[0])

            save_tasks()

            display_tasks()
        else:
            messagebox.showwarning(
                "No Selection",
                "Please select a task to delete."
            )

    delete_task_button = ttk.Button(
        tasks_frame,
        text="Delete Selected Task",
        command=delete_task,
        style="Danger.TButton"
    )
    delete_task_button.pack(pady=10)

    def display_tasks():
        task_listbox.delete(0, tk.END)

        for task in tasks:
            task_listbox.insert(
                tk.END,
                f"{task['task_name']} - {task['subject']}"
            )

    def show_all_tasks():
        load_tasks()
        display_tasks()

    show_button = ttk.Button(
        tasks_frame,
        text="Show All Tasks",
        command=show_all_tasks
    )
    show_button.pack(pady=5)

    def update_theme(new_colors):

        # Update main scrolling area
        page_container.configure(bg=new_colors["background"])
        canvas.configure(bg=new_colors["background"])
        scrollable_frame.configure(bg=new_colors["background"])

        # Update form and task containers
        form_frame.configure(bg=new_colors["surface"])
        tasks_frame.configure(bg=new_colors["surface"])

        # Update headings
        form_title.configure(
            bg=new_colors["surface"],
            fg=new_colors["text"]
        )

        tasks_title.configure(
            bg=new_colors["surface"],
            fg=new_colors["text"]
        )

        # Update labels
        task_label.configure(
            bg=new_colors["surface"],
            fg=new_colors["text"]
        )

        subject_label.configure(
            bg=new_colors["surface"],
            fg=new_colors["text"]
        )

        # Update input fields
        for entry in [task_entry, subject_entry]:
            entry.configure(
                bg=new_colors["entry"],
                fg=new_colors["text"],
                highlightbackground=new_colors["muted"],
                highlightcolor=new_colors["accent"]
            )

        # Update task list
        task_listbox.configure(
            bg=new_colors["entry"],
            fg=new_colors["text"],
            selectbackground=new_colors["accent"],
            highlightbackground=new_colors["muted"]
        )

        # Update button styles
        style.configure(
            "Primary.TButton",
            background=new_colors["accent"],
            foreground="#FFFFFF"
        )

        style.configure(
            "Danger.TButton",
            background=new_colors["danger"],
            foreground="#FFFFFF"
        )

    # Make the update function accessible from main.py
    page_container.update_theme = update_theme

    # Apply the initial theme
    update_theme(theme_colors)


    return page_container
