"""AI Assistant and My Profile pages."""
import threading, tkinter as tk
from tkinter import messagebox
from core import ai, store

def recolor(widget, c):
    kind = widget.winfo_class()
    if kind in ("Frame", "Label"):
        widget.configure(bg=c["background"])
    if kind == "Label":
        widget.configure(fg=c["text"])
    if kind in ("Entry", "Text"):
        widget.configure(bg=c["entry"], fg=c["text"], insertbackground=c["text"])
    if kind == "Button":
        widget.configure(bg=c["accent"], fg="white")
    for child in widget.winfo_children():
        recolor(child, c)

def base(parent, title, colors):
    page = tk.Frame(parent)
    tk.Label(page, text=title, font=("Arial", 20, "bold")).pack(pady=15)
    page.update_theme = lambda c: recolor(page, c)
    return page

def create_ai_page(parent, colors):
    page = base(parent, "AI ASSISTANT", colors)
    tk.Label(page, text="Your question").pack()
    question = tk.Entry(page, width=60)
    question.pack(pady=5)
    button = tk.Button(page, text="Ask")
    button.pack(pady=5)
    answer = tk.Text(page, wrap="word", height=18, width=70, state="disabled")
    answer.pack(padx=20, pady=10, fill="both", expand=True)

    def show(text):
        answer.configure(state="normal")
        answer.delete("1.0", "end")
        answer.insert("end", text)
        answer.configure(state="disabled")

    def ask():
        args = (question.get()[:1000], store.pending(), store.get_profile())
        result = []

        def work():  # runs off the UI thread so the window stays responsive
            try:
                result.append(ai.reply(*args))
            except Exception as e:
                result.append(str(e))

        def poll():
            if not result:
                return page.after(100, poll)
            show(result[0])
            button.configure(state="normal")

        button.configure(state="disabled")
        show("Thinking...")
        threading.Thread(target=work, daemon=True).start()
        poll()

    button.configure(command=ask)
    page.update_theme(colors)
    return page

def create_profile_page(parent, colors):
    page = base(parent, "MY PROFILE", colors)
    entries = {}
    labels = ("Name", "Course / Class", "College / School", "Study hours per day")
    saved = store.get_profile()
    for key, label in zip(store.FIELDS, labels):
        tk.Label(page, text=label).pack()
        entries[key] = tk.Entry(page, width=35)
        entries[key].insert(0, saved.get(key, ""))
        entries[key].pack(pady=5)

    def save():
        try:
            store.save_profile({k: e.get() for k, e in entries.items()})
            messagebox.showinfo("Success", "Profile saved.")
        except store.TaskError as e:
            messagebox.showerror(e.title, str(e))

    tk.Button(page, text="Save Profile", command=save).pack(pady=10)
    page.update_theme(colors)
    return page
