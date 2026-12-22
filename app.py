
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import date
from collections import Counter

app = Flask(__name__)
app.secret_key = "flowtrack123"

def connect():
    con = sqlite3.connect("flowtrack.db")
    con.row_factory = sqlite3.Row
    return con

def init_db():
    con = connect()
    con.execute("""
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            employee TEXT NOT NULL,
            stage TEXT NOT NULL,
            expected_days INTEGER NOT NULL,
            due_date TEXT NOT NULL,
            status TEXT DEFAULT 'Pending'
        )
    """)
    con.commit()
    con.close()

def get_risk(t):
    if t["status"] == "Completed":
        return "Completed"

    remaining = (date.fromisoformat(t["due_date"]) - date.today()).days

    if remaining < 0:
        return "Delayed"
    elif remaining <= 2:
        return "High Risk"
    elif remaining <= 5:
        return "Medium Risk"
    return "Low Risk"

@app.route("/")
def index():
    con = connect()
    tasks = con.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()
    con.close()

    data = []
    for t in tasks:
        d = dict(t)
        d["risk"] = get_risk(t)
        data.append(d)

    total = len(data)
    completed = sum(t["status"] == "Completed" for t in data)
    pending = sum(t["status"] != "Completed" for t in data)
    delayed = sum(t["risk"] == "Delayed" for t in data)

    counts = Counter(
        t["stage"] for t in data if t["risk"] == "Delayed"
    )

    return render_template(
        "index.html",
        tasks=data,
        total=total,
        completed=completed,
        pending=pending,
        delayed=delayed,
        bottlenecks=counts.most_common()
    )

@app.route("/add", methods=["GET", "POST"])
def add_task():
    if request.method == "POST":
        name = request.form["name"].strip()
        employee = request.form["employee"].strip()
        stage = request.form["stage"]
        expected = int(request.form["expected_days"])
        due = request.form["due_date"]

        if not name or not employee or expected < 1:
            flash("Please enter valid details.")
            return redirect(url_for("add_task"))

        try:
            date.fromisoformat(due)
        except ValueError:
            flash("Invalid due date.")
            return redirect(url_for("add_task"))

        con = connect()
        con.execute("""
            INSERT INTO tasks
            (name, employee, stage, expected_days, due_date)
            VALUES (?, ?, ?, ?, ?)
        """, (name, employee, stage, expected, due))

        con.commit()
        con.close()

        flash("Task added successfully!")
        return redirect(url_for("index"))

    return render_template("add_task.html")

@app.route("/update/<int:id>", methods=["POST"])
def update_task(id):
    status = request.form["status"]

    if status not in ["Pending", "In Progress", "Completed"]:
        flash("Invalid status.")
        return redirect(url_for("index"))

    con = connect()
    con.execute(
        "UPDATE tasks SET status=? WHERE id=?",
        (status, id)
    )
    con.commit()
    con.close()

    flash("Task updated successfully!")
    return redirect(url_for("index"))

@app.route("/delete/<int:id>", methods=["POST"])
def delete_task(id):
    con = connect()
    con.execute("DELETE FROM tasks WHERE id=?", (id,))
    con.commit()
    con.close()

    flash("Task deleted!")
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
