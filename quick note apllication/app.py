
from flask import Flask, request, jsonify, render_template
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_NAME = "notes.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    columns = [
        row["name"] for row in
        conn.execute("PRAGMA table_info(notes)").fetchall()
    ]

    migrations = {
        "subject": "ALTER TABLE notes ADD COLUMN subject TEXT DEFAULT 'Other'",
        "is_favorite": "ALTER TABLE notes ADD COLUMN is_favorite INTEGER DEFAULT 0",
        "is_pinned": "ALTER TABLE notes ADD COLUMN is_pinned INTEGER DEFAULT 0",
        "reminder_at": "ALTER TABLE notes ADD COLUMN reminder_at TEXT",
        "is_completed": "ALTER TABLE notes ADD COLUMN is_completed INTEGER DEFAULT 0",
        "updated_at": "ALTER TABLE notes ADD COLUMN updated_at TEXT"
    }

    for column, sql in migrations.items():
        if column not in columns:
            conn.execute(sql)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/notes", methods=["POST"])
def save_note():
    data = request.get_json(silent=True) or {}

    note = str(data.get("text", "")).strip()
    subject = str(data.get("subject", "Other")).strip() or "Other"
    reminder_at = data.get("reminder_at") or None

    if not note:
        return jsonify({"error": "Note cannot be empty"}), 400

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = get_connection()
    conn.execute("""
        INSERT INTO notes
        (text, subject, created_at, updated_at, reminder_at)
        VALUES (?, ?, ?, ?, ?)
    """, (note, subject, now, now, reminder_at))

    conn.commit()
    conn.close()

    return jsonify({"message": "Note saved successfully!"}), 201


@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_connection()

    notes = conn.execute("""
        SELECT * FROM notes
        ORDER BY is_pinned DESC, id DESC
    """).fetchall()

    conn.close()
    return jsonify([dict(note) for note in notes])


@app.route("/notes/<int:note_id>", methods=["PUT"])
def edit_note(note_id):
    data = request.get_json(silent=True) or {}

    note = str(data.get("text", "")).strip()
    subject = str(data.get("subject", "Other")).strip() or "Other"
    reminder_at = data.get("reminder_at") or None

    if not note:
        return jsonify({"error": "Note cannot be empty"}), 400

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = get_connection()
    cursor = conn.execute("""
        UPDATE notes
        SET text = ?, subject = ?, reminder_at = ?, updated_at = ?
        WHERE id = ?
    """, (note, subject, reminder_at, now, note_id))

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({"message": "Note updated successfully!"})


@app.route("/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    conn = get_connection()
    cursor = conn.execute(
        "DELETE FROM notes WHERE id = ?", (note_id,)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({"message": "Note deleted successfully!"})


@app.route("/notes/<int:note_id>/favorite", methods=["PATCH"])
def favorite_note(note_id):
    data = request.get_json(silent=True) or {}
    favorite = 1 if data.get("is_favorite") else 0

    conn = get_connection()
    cursor = conn.execute(
        "UPDATE notes SET is_favorite = ? WHERE id = ?",
        (favorite, note_id)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({"message": "Favourite status updated!"})


@app.route("/notes/<int:note_id>/pin", methods=["PATCH"])
def pin_note(note_id):
    data = request.get_json(silent=True) or {}
    pinned = 1 if data.get("is_pinned") else 0

    conn = get_connection()
    cursor = conn.execute(
        "UPDATE notes SET is_pinned = ? WHERE id = ?",
        (pinned, note_id)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({"message": "Pin status updated!"})


@app.route("/notes/<int:note_id>/complete", methods=["PATCH"])
def complete_note(note_id):
    data = request.get_json(silent=True) or {}
    completed = 1 if data.get("is_completed") else 0

    conn = get_connection()
    cursor = conn.execute(
        "UPDATE notes SET is_completed = ? WHERE id = ?",
        (completed, note_id)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({"message": "Progress updated!"})


if __name__ == "__main__":
    create_table()
    app.run(debug=True)

