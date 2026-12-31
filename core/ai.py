import json, os, urllib.request
from datetime import date

class AIError(Exception):
    pass

def offline_plan(tasks):
    if not tasks:
        return "You have no pending tasks. Add one in Task Management first."
    rank = {"High": 0, "Medium": 1, "Low": 2}
    ordered = sorted(tasks, key=lambda t: (t["deadline"] or "9999", rank[t["priority"]]))
    lines = [f'{i}. {t["task_name"]} ({t["subject"]}), {t["priority"]} priority, due {t["deadline"] or "not set"}'
             for i, t in enumerate(ordered[:5], 1)]
    return "Basic plan (no AI key set). Work in this order:\n" + "\n".join(lines)

def reply(question, tasks, profile):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        return offline_plan(tasks)
    context = json.dumps({"today": date.today().isoformat(), "profile": profile, "pending_tasks": tasks})
    payload = {
        "model": "claude-haiku-5-5",
        "max_tokens": 1000,
        "system": "You are a study assistant for a student. Answer briefly in plain text, using their data: " + context,
        "messages": [{"role": "user", "content": question or "What should I work on first?"}],
    }
    request = urllib.request.Request("https://api.anthropic.com/v1/messages", json.dumps(payload).encode(),
        {"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=60) as r:
            data = json.load(r)
        return "".join(b.get("text", "") for b in data["content"] if b["type"] == "text")
    except (OSError, ValueError, KeyError):
        raise AIError("The AI service did not respond. Check your API key, credit and internet connection.")
