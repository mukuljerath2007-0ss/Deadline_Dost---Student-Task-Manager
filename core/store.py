"""SQLite storage and task rules shared by the desktop app and the website."""
import csv, re, sqlite3, uuid
from contextlib import closing
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "tasks.db"
CSV = ROOT / "academic_tasks.csv"
PRIORITIES = ("High", "Medium", "Low")
FIELDS = ("name", "course", "college", "hours")

class TaskError(Exception):
    def __init__(self, message, title="Error", code=400):
        super().__init__(message)
        self.title, self.code = title, code

def query(sql, args=()):
    with closing(sqlite3.connect(DB, timeout=10)) as con, con:
        con.row_factory = sqlite3.Row
        cur = con.execute(sql, args)
        return [dict(r) for r in cur.fetchall()], cur.rowcount

def init():
    DB.parent.mkdir(parents=True, exist_ok=True)
    query("""CREATE TABLE IF NOT EXISTS tasks(id TEXT PRIMARY KEY, task_name TEXT NOT NULL,
        subject TEXT NOT NULL, deadline TEXT, status TEXT NOT NULL DEFAULT 'Pending',
        priority TEXT NOT NULL DEFAULT 'Medium')""")
    query("CREATE TABLE IF NOT EXISTS profile(key TEXT PRIMARY KEY, value TEXT)")
    # Import the old CSV once; the CSV itself is left untouched
    if query("PRAGMA user_version")[0][0]["user_version"] == 0 and CSV.exists():
        with open(CSV, newline="") as f:
            for r in csv.DictReader(f):
                try:
                    deadline = date.fromisoformat(r.get("Deadline") or "").isoformat()
                except ValueError:
                    deadline = None
                query("INSERT OR IGNORE INTO tasks(id,task_name,subject,deadline,status) VALUES(?,?,?,?,?)",
                      (r.get("ID") or str(uuid.uuid4()), r.get("Task") or "", r.get("Subject") or "",
                       deadline, "Completed" if r.get("Status") == "Completed" else "Pending"))
        query("PRAGMA user_version=1")

def days_left(task):
    return (date.fromisoformat(str(task["deadline"])) - date.today()).days if task["deadline"] else None

def list_tasks():
    rows = query("SELECT * FROM tasks ORDER BY rowid")[0]
    for t in rows:
        t["days"] = days_left(t)
    return rows

def pending():
    return [t for t in list_tasks() if t["status"] == "Pending"]

def select(kind):
    low, high = {"upcoming": (1, 7), "overdue": (-10**6, -1), "today": (0, 0),
                 "reminders": (0, 7), "alert": (0, 3)}[kind]
    return [t for t in pending() if t["days"] is not None and low <= t["days"] <= high]

def _check(name, subject, priority):
    name, subject = name.strip(), subject.strip()
    if not name or not subject:
        raise TaskError("Please enter both task name and subject.", "Missing Information")
    if priority not in PRIORITIES:
        raise TaskError("Invalid priority.")
    return name, subject, priority

def _changed(sql, args):
    if not query(sql, args)[1]:
        raise TaskError("Task not found.", code=404)

def add_task(name, subject, priority="Medium"):
    query("INSERT INTO tasks(id,task_name,subject,priority) VALUES(?,?,?,?)",
          (str(uuid.uuid4()), *_check(name, subject, priority)))

def update_task(task_id, name, subject, priority):
    _changed("UPDATE tasks SET task_name=?, subject=?, priority=? WHERE id=?",
             (*_check(name, subject, priority), task_id))

def set_deadline(name, subject, deadline):
    name, subject, deadline = name.strip(), subject.strip(), deadline.strip()
    if not name or not subject or not deadline:
        raise TaskError("Please enter task name, subject and deadline.", "Warning")
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", deadline):
            raise ValueError
        date.fromisoformat(deadline)
    except ValueError:
        raise TaskError("Enter date as YYYY-MM-DD")
    found = [t for t in list_tasks() if t["task_name"].casefold() == name.casefold()
             and t["subject"].casefold() == subject.casefold()]
    if not found:
        raise TaskError("Please check the task name and subject.", "Task Not Found", 404)
    if len(found) > 1:
        raise TaskError("Multiple tasks have the same name and subject.", "Multiple Matches", 409)
    query("UPDATE tasks SET deadline=? WHERE id=?", (deadline, found[0]["id"]))

def set_status(task_id, status):
    if status not in ("Pending", "Completed"):
        raise TaskError("Invalid status.")
    _changed("UPDATE tasks SET status=? WHERE id=?", (status, task_id))

def delete_task(task_id):
    _changed("DELETE FROM tasks WHERE id=?", (task_id,))

def get_profile():
    return {r["key"]: r["value"] for r in query("SELECT * FROM profile")[0]}

def save_profile(values):
    values = {k: str(values.get(k) or "").strip()[:100] for k in FIELDS}
    hours = values["hours"]
    if hours and not (hours.isdecimal() and 1 <= int(hours) <= 16):
        raise TaskError("Study hours must be a whole number from 1 to 16.")
    for item in values.items():
        query("INSERT OR REPLACE INTO profile VALUES(?,?)", item)
