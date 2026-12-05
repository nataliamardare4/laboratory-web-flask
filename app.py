from pathlib import Path
from flask import Flask, flash, redirect, render_template, request, url_for
from config import Config
from db.database import (
    close_db,
    create_task,
    delete_task,
    init_db,
    list_tasks,
    toggle_task,
)

ALLOWED_PRIORITIES = {"low", "medium", "high"}
ALLOWED_FILTERS = {"all", "open", "done"}


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)

    app.teardown_appcontext(close_db)

    with app.app_context():
        init_db(Path(__file__).resolve().parent / "db" / "schema.sql")

    @app.after_request
    def apply_security_headers(response):
        headers = app.config.get("SECURITY_HEADERS", {})
        for header_name, header_value in headers.items():
            response.headers[header_name] = header_value
        return response

    @app.get("/")
    def index():
        current_filter = request.args.get("filter", "all")
        if current_filter not in ALLOWED_FILTERS:
            current_filter = "all"

        tasks = list_tasks(current_filter)
        return render_template(
            "index.html",
            tasks=tasks,
            current_filter=current_filter,
        )

    @app.post("/tasks")
    def add_task():
        raw_title = request.form.get("title", "")
        title = " ".join(raw_title.strip().split())
        priority = request.form.get("priority", "medium").strip().lower()
        max_len = app.config["MAX_TITLE_LENGTH"]

        if not title:
            flash("Inserisci un titolo valido per il task.", "error")
            return redirect(url_for("index"))

        if len(title) > max_len:
            flash(f"Il titolo non può superare {max_len} caratteri.", "error")
            return redirect(url_for("index"))

        if priority not in ALLOWED_PRIORITIES:
            priority = "medium"

        create_task(title=title, priority=priority)
        flash("Task aggiunto correttamente.", "ok")
        return redirect(url_for("index"))

    @app.post("/tasks/<int:task_id>/toggle")
    def toggle(task_id: int):
        updated = toggle_task(task_id)
        if not updated:
            flash("Task non trovato.", "error")
        return redirect(url_for("index"))

    @app.post("/tasks/<int:task_id>/delete")
    def remove(task_id: int):
        deleted = delete_task(task_id)
        if not deleted:
            flash("Task non trovato.", "error")
        else:
            flash("Task eliminato.", "ok")
        return redirect(url_for("index"))

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)