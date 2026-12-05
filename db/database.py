import sqlite3
from pathlib import Path
from flask import current_app, g


def get_db() -> sqlite3.Connection:
    if "db" not in g:
        db_path = Path(current_app.config["DATABASE_PATH"])
        db_path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        g.db = conn
    return g.db


def close_db(e=None) -> None:
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db(schema_path: Path) -> None:
    conn = get_db()
    with open(schema_path, "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.commit()


def list_tasks(filter_status: str = "all") -> list[sqlite3.Row]:
    db = get_db()
    if filter_status == "open":
        cur = db.execute(
            "SELECT id, title, priority, done, created_at FROM tasks WHERE done = ? ORDER BY id DESC",
            (0,),
        )
    elif filter_status == "done":
        cur = db.execute(
            "SELECT id, title, priority, done, created_at FROM tasks WHERE done = ? ORDER BY id DESC",
            (1,),
        )
    else:
        cur = db.execute(
            "SELECT id, title, priority, done, created_at FROM tasks ORDER BY done ASC, id DESC"
        )
    return cur.fetchall()


def create_task(title: str, priority: str) -> None:
    db = get_db()
    db.execute(
        "INSERT INTO tasks (title, priority, done) VALUES (?, ?, ?)",
        (title, priority, 0),
    )
    db.commit()


def toggle_task(task_id: int) -> bool:
    db = get_db()
    cur = db.execute(
        "UPDATE tasks SET done = CASE WHEN done = 1 THEN 0 ELSE 1 END WHERE id = ?",
        (task_id,),
    )
    db.commit()
    return cur.rowcount > 0


def delete_task(task_id: int) -> bool:
    db = get_db()
    cur = db.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,),
    )
    db.commit()
    return cur.rowcount > 0