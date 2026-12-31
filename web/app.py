from flask import Flask, jsonify, render_template, request
from core import ai, store
from core.theme import THEMES

def create_app():
    app = Flask(__name__)
    store.init()

    def data():
        d = request.get_json(silent=True)
        d = d if isinstance(d, dict) else {}
        return {k: str(v or "") for k, v in d.items()}

    def done(action, *args, code=200):
        action(*args)
        return jsonify(ok=True), code

    @app.errorhandler(store.TaskError)
    def task_error(e):
        return jsonify(error=str(e), title=e.title), e.code

    @app.get("/")
    def index():
        return render_template("index.html", themes=THEMES)

    @app.get("/api/tasks")
    def tasks():
        return jsonify(store.list_tasks())

    @app.post("/api/tasks")
    def add():
        d = data()
        return done(store.add_task, d.get("task_name", ""), d.get("subject", ""), d.get("priority") or "Medium", code=201)

    @app.put("/api/tasks/<task_id>")
    def edit(task_id):
        d = data()
        return done(store.update_task, task_id, d.get("task_name", ""), d.get("subject", ""), d.get("priority") or "Medium")

    @app.patch("/api/tasks/<task_id>")
    def status(task_id):
        return done(store.set_status, task_id, data().get("status"))

    @app.delete("/api/tasks/<task_id>")
    def delete(task_id):
        return done(store.delete_task, task_id)

    @app.post("/api/deadlines")
    def deadline():
        d = data()
        return done(store.set_deadline, d.get("task_name", ""), d.get("subject", ""), d.get("deadline", ""))

    @app.get("/api/profile")
    def profile():
        return jsonify(store.get_profile())

    @app.post("/api/profile")
    def save_profile():
        return done(store.save_profile, data())

    @app.post("/api/ai")
    def assistant():
        try:
            return jsonify(answer=ai.reply(data().get("question", "")[:1000], store.pending(), store.get_profile()))
        except ai.AIError as e:
            return jsonify(error=str(e), title="AI Assistant"), 502

    return app
