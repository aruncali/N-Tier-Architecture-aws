# APPLICATION TIER (Flask REST API) - business logic lives here
import os
import mysql.connector
from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
CORS(app)  # lets the presentation tier call this API


def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "taskuser"),
        password=os.getenv("DB_PASSWORD", "TaskPass123!"),
        database=os.getenv("DB_NAME", "ntier_db"),
    )


@app.route("/api/health")
def health():
    return jsonify(status="ok")


@app.route("/api/tasks", methods=["GET"])
def list_tasks():
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT id, title, is_done FROM tasks ORDER BY id DESC")
    rows = cur.fetchall()
    cur.close(); db.close()
    return jsonify(rows)


@app.route("/api/tasks", methods=["POST"])
def add_task():
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    # business logic / validation
    if not title:
        return jsonify(error="Title is required"), 400
    if len(title) > 255:
        return jsonify(error="Title too long"), 400

    db = get_db()
    cur = db.cursor()
    cur.execute("INSERT INTO tasks (title) VALUES (%s)", (title,))
    db.commit()
    new_id = cur.lastrowid
    cur.close(); db.close()
    return jsonify(id=new_id, title=title, is_done=False), 201


@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def toggle_task(task_id):
    db = get_db()
    cur = db.cursor()
    cur.execute("UPDATE tasks SET is_done = NOT is_done WHERE id = %s", (task_id,))
    db.commit()
    cur.close(); db.close()
    return jsonify(message="updated")


@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    db = get_db()
    cur = db.cursor()
    cur.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
    db.commit()
    cur.close(); db.close()
    return jsonify(message="deleted")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
