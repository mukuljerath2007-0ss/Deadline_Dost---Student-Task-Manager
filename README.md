# DEADLINE DOST – Student Task Manager

A student task manager with a Tkinter desktop app and a Flask website that share one SQLite database.

## Features
Add, edit, delete and search tasks with priority; deadlines, reminders and alerts; pending and completed status; dashboard; light and dark themes; student profile; AI study assistant.

## Run
| App | Commands |
|---|---|
| Desktop | `python main.py` |
| Website | `pip install -r requirements.txt` then `python run_web.py`, open http://127.0.0.1:5000 |

## Structure
- `core/` shared storage, task rules, themes and AI
- `desktop/` Tkinter app
- `web/` Flask app, templates and static files
- `tests/` automated tests

## Data
Tasks are stored in `data/tasks.db`. An existing `academic_tasks.csv` in the project folder is imported once. Both apps share data when run from the same folder on the same computer.

## AI
Set the `ANTHROPIC_API_KEY` environment variable for AI answers (paid; your question, profile and pending tasks are sent to Anthropic). Without it you get a basic ordered plan.

## Tests
`python -m unittest discover tests`

Developed as a collaborative student project for Craftathon. Created for educational purposes.
