import html
import sqlite3
from pathlib import Path
import pytest

import db.database as db_module
from app import create_app


ROOT_DIR = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT_DIR / "db" / "schema.sql"


@pytest.fixture()
def client(tmp_path: Path, monkeypatch):
    db_file = tmp_path / "test_todo.sqlite3"

    conn = sqlite3.connect(db_file)
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
    conn.commit()
    conn.close()

    original_connect = sqlite3.connect

    def _connect_to_temp_db(database, *args, **kwargs):
        return original_connect(db_file, *args, **kwargs)

    monkeypatch.setattr(db_module.sqlite3, "connect", _connect_to_temp_db)

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client, db_file


def test_index_and_security_headers(client):
    test_client, _ = client
    resp = test_client.get("/")

    assert resp.status_code == 200
    assert resp.headers.get("X-Content-Type-Options") == "nosniff"
    assert resp.headers.get("X-Frame-Options") == "DENY"
    assert "Referrer-Policy" in resp.headers
    assert "Permissions-Policy" in resp.headers
    assert "Content-Security-Policy" in resp.headers


def test_create_task_prg_and_filter(client):
    test_client, _ = client
    resp = test_client.post(
        "/tasks",
        data={"title": "  Preparare report sicurezza  ", "priority": "high"},
        follow_redirects=False,
    )
    assert resp.status_code in (302, 303)

    page = test_client.get("/")
    assert page.status_code == 200
    assert "Preparare report sicurezza" in page.get_data(as_text=True)

    done_page = test_client.get("/?filter=done")
    assert done_page.status_code == 200
    assert "Preparare report sicurezza" not in done_page.get_data(as_text=True)


def test_sqli_payload_is_stored_as_literal_text(client):
    test_client, db_file = client
    payload = "' OR 1=1; DROP TABLE tasks; --"

    resp = test_client.post(
        "/tasks",
        data={"title": payload, "priority": "medium"},
        follow_redirects=True,
    )
    assert resp.status_code == 200
    assert "&#39; OR 1=1; DROP TABLE tasks; --" in resp.get_data(as_text=True)

    conn = sqlite3.connect(db_file)
    tables = {
        row[0]
        for row in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()
    }
    row = conn.execute("SELECT title FROM tasks").fetchone()
    conn.close()

    assert "tasks" in tables
    assert row is not None
    assert row[0] == payload


def test_xss_payload_is_escaped_in_html(client):
    test_client, _ = client
    xss_payload = "<script>alert('xss')</script>"

    test_client.post(
        "/tasks",
        data={"title": xss_payload, "priority": "low"},
        follow_redirects=True,
    )
    page = test_client.get("/")
    rendered_html = page.get_data(as_text=True)

    assert xss_payload not in rendered_html
    assert "&lt;script&gt;alert(&#39;xss&#39;)&lt;/script&gt;" in rendered_html


def test_empty_title_rejected_gracefully(client):
    test_client, db_file = client
    resp = test_client.post(
        "/tasks",
        data={"title": "   ", "priority": "high"},
        follow_redirects=True,
    )
    assert resp.status_code == 200

    conn = sqlite3.connect(db_file)
    count = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    conn.close()
    assert count == 0