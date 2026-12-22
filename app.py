"""Quick Notes: a small Flask + SQLite note-taking app."""
import os
import sqlite3
from contextlib import closing
from datetime import datetime, timezone

from flask import Flask, jsonify, request

app = Flask(__name__)

# Keep the database next to this file. Tests can point NOTES_DB somewhere else.
DATABASE = os.environ.get(
    "NOTES_DB", os.path.join(os.path.dirname(os.path.abspath(__file__)), "notes.db")
)


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row  # lets us read columns by name
    return connection


def init_db():
    """Create the notes table if it does not exist yet."""
    # closing() closes the connection; "with connection" commits the change.
    with closing(get_connection()) as connection, connection:
        connection.execute(
            """CREATE TABLE IF NOT EXISTS notes (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   text TEXT NOT NULL,
                   created_at TEXT NOT NULL
               )"""
        )


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.get("/notes")
def get_notes():
    try:
        with closing(get_connection()) as connection:
            rows = connection.execute(
                "SELECT id, text, created_at FROM notes ORDER BY id DESC"  # newest first
            ).fetchall()
    except sqlite3.Error:
        app.logger.exception("Could not read notes")
        return jsonify(error="Could not load notes. Please try again."), 500
    return jsonify([dict(row) for row in rows])


@app.post("/notes")
def create_note():
    # silent=True gives None for bad JSON, so we can send our own error.
    data = request.get_json(silent=True)
    text = data.get("text") if isinstance(data, dict) else None

    # Server-side validation: the browser checks can be bypassed.
    if not isinstance(text, str) or not text.strip():
        return jsonify(error="Please write something before saving."), 400

    note = {"text": text.strip(), "created_at": datetime.now(timezone.utc).isoformat()}
    try:
        with closing(get_connection()) as connection, connection:
            # The ? placeholders protect against SQL injection.
            cursor = connection.execute(
                "INSERT INTO notes (text, created_at) VALUES (?, ?)",
                (note["text"], note["created_at"]),
            )
            note["id"] = cursor.lastrowid
    except sqlite3.Error:
        app.logger.exception("Could not save note")
        return jsonify(error="Could not save the note. Please try again."), 500
    return jsonify(note), 201


@app.delete("/notes/<int:note_id>")
def delete_note(note_id):
    try:
        with closing(get_connection()) as connection, connection:
            cursor = connection.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    except sqlite3.Error:
        app.logger.exception("Could not delete note")
        return jsonify(error="Could not delete the note. Please try again."), 500
    if cursor.rowcount == 0:
        return jsonify(error="That note no longer exists."), 404
    return jsonify(deleted=note_id)


init_db()  # runs on every start; existing notes are kept

if __name__ == "__main__":
    app.run()
