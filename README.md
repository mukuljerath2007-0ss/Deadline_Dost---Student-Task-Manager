# DEADLINE DOST – Student Task Manager

A student task manager with a Tkinter desktop application and a Flask website that share one SQLite database.

## Features

- Add, edit, delete and search tasks with priority.
- Deadline management, reminders and alerts.
- Pending and completed task status.
- Student dashboard.
- Light and dark themes.
- Student profile management.
- AI-powered study assistant using Google Gemini API.

## Run

| App | Commands |
|---|---|
| Desktop | `python main.py` |
| Website | `pip install -r requirements.txt` then `python run_web.py` |

Open the website at: http://127.0.0.1:5000

## Project Structure

- `core/` – Shared storage, task rules, themes and AI integration.
- `desktop/` – Tkinter desktop application.
- `web/` – Flask application, templates and static files.
- `tests/` – Automated tests.

## Data

Tasks are stored in `data/tasks.db`.

An existing `academic_tasks.csv` file in the project folder is imported once.

Both applications share the same database when run from the same project folder on the same computer.

## AI Study Assistant – Google Gemini

DEADLINE DOST uses the Google Gemini API to provide AI-powered study assistance.

### API Configuration

1. Create an API key through [Google AI Studio](https://aistudio.google.com/).
2. Set the `GEMINI_API_KEY` environment variable with your API key.

**Windows PowerShell:**

```powershell
$env:GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

3. Run the desktop application or website from the same terminal session.

Without a configured API key, the application may provide a basic ordered study plan instead of AI-generated answers.

**Security:** Never hardcode your API key in Python files or upload it to GitHub. Keep API keys private and use environment variables or a properly excluded `.env` file.

*Note: The environment variable name must match the one used in your actual AI integration code.*

## Tests

Run the automated tests using:

```bash
python -m unittest discover tests
```

## Technology Stack

- Python
- Tkinter
- Flask
- SQLite
- Google Gemini API
- HTML, CSS and JavaScript

## Project Information

Developed as a collaborative student project for Craftathon.

Created for educational purposes.