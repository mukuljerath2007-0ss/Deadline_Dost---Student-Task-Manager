import tkinter as tk
from tkinter import ttk, messagebox
from task_data import tasks
from data_management import load_tasks, run
from core import store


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


    priority_label = tk.Label(form_frame, text="Priority:", font=("Arial", 11, "bold"))
    priority_label.pack(pady=5)
    priority_box = ttk.Combobox(form_frame, values=store.PRIORITIES, state="readonly")
    priority_box.set("Medium")
    priority_box.pack()
    editing = []   # id of the task being edited
    shown = []     # ids in the same order as the list

    def add_task():
        values = (task_entry.get(), subject_entry.get(), priority_box.get())
        action = (store.update_task, editing[0]) if editing else (store.add_task,)
        if run(*action, *values):
            editing.clear()
            add_task_button.configure(text="+ Add Task")
            task_entry.delete(0, tk.END)
            subject_entry.delete(0, tk.END)
            priority_box.set("Medium")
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


    search_entry = tk.Entry(tasks_frame, font=("Arial", 11), width=50)
    search_entry.pack(before=task_listbox)

    def selected_id():
        picked = task_listbox.curselection()
        if not picked:
            messagebox.showwarning("No Selection", "Please select a task first.")
            return None
        return shown[picked[0]]

    def delete_task():
        task_id = selected_id()
        if task_id:
            run(store.delete_task, task_id)
            display_tasks()

    def edit_task():
        task_id = selected_id()
        task = next((t for t in tasks if t["id"] == task_id), None)
        if task:
            editing[:] = [task_id]
            for entry, key in ((task_entry, "task_name"), (subject_entry, "subject")):
                entry.delete(0, tk.END)
                entry.insert(0, task[key])
            priority_box.set(task["priority"])
            add_task_button.configure(text="Save Changes")
            canvas.yview_moveto(0)

    ttk.Button(tasks_frame, text="Edit Selected Task", command=edit_task,
               style="Primary.TButton").pack(pady=5)
    ttk.Button(tasks_frame, text="Delete Selected Task", command=delete_task,
               style="Danger.TButton").pack(pady=10)

    def display_tasks():
        query = search_entry.get().strip().lower()
        task_listbox.delete(0, tk.END)
        shown.clear()
        for task in tasks:
            if query in f"{task['task_name']} {task['subject']}".lower():
                shown.append(task["id"])
                task_listbox.insert(tk.END, f"{task['task_name']} - {task['subject']} [{task['priority']}]")

    search_entry.bind("<KeyRelease>", lambda event: display_tasks())

    def show_all_tasks():
        load_tasks()
        search_entry.delete(0, tk.END)
        display_tasks()

    ttk.Button(tasks_frame, text="Show All Tasks", command=show_all_tasks).pack(pady=5)
    page_container.refresh = display_tasks
    display_tasks()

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

        priority_label.configure(bg=new_colors["surface"], fg=new_colors["text"])

        # Update input fields
        for entry in [task_entry, subject_entry, search_entry]:
            entry.configure(insertbackground=new_colors["text"])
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
