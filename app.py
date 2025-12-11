from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from datetime import date, datetime

app = Flask(__name__)
app.secret_key = "swapt-secret"

def get_db():
    conn = sqlite3.connect("swapt.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form["name"]
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE name = ?", (name,))
        user = cur.fetchone()
        if user:
            session["user_id"] = user["id"]
            session["role"] = user["role"]
            return redirect(url_for("attendance_page"))
    return render_template("login.html")

@app.route("/attendance", methods=["GET", "POST"])
def attendance_page():
    if "user_id" not in session:
        return redirect(url_for("login"))
    if request.method == "POST":
        btn = request.form["action"]  # in or out
        conn = get_db()
        cur = conn.cursor()
        today = date.today().isoformat()
        now = datetime.now().strftime("%H:%M:%S")

        if btn == "in":
            cur.execute("""
                INSERT INTO attendance(user_id, date, punch_in)
                VALUES(?,?,?)
            """, (session["user_id"], today, now))
        else:
            cur.execute("""
                UPDATE attendance
                SET punch_out = ?
                WHERE user_id = ? AND date = ?
            """, (now, session["user_id"], today))

        conn.commit()
    return render_template("attendance.html")

@app.route("/tasks", methods=["GET", "POST"])
def tasks_page():
    if "user_id" not in session:
        return redirect(url_for("login"))
    if request.method == "POST":
        desc = request.form["task_desc"]
        hours = float(request.form["hours_spent"])
        conn = get_db()
        cur = conn.cursor()
        today = date.today().isoformat()
        cur.execute("""
            INSERT INTO tasks(user_id, date, task_desc, hours_spent)
            VALUES(?,?,?,?)
        """, (session["user_id"], today, desc, hours))
        conn.commit()
    return render_template("tasks.html")

@app.route("/manager")
def manager_page():
    if session.get("role") != "manager":
        return redirect(url_for("login"))
    conn = get_db()
    cur = conn.cursor()
    today = date.today().isoformat()

    cur.execute("""
        SELECT u.name, a.date, a.punch_in, a.punch_out
        FROM attendance a
        JOIN users u ON u.id = a.user_id
        WHERE a.date = ?
    """, (today,))
    attendance_rows = cur.fetchall()

    cur.execute("""
        SELECT u.name, t.date, t.task_desc, t.hours_spent
        FROM tasks t
        JOIN users u ON u.id = t.user_id
        WHERE t.date = ?
    """, (today,))
    task_rows = cur.fetchall()

    return render_template("manager.html",
                           attendance_rows=attendance_rows,
                           task_rows=task_rows)

if __name__ == "__main__":
    app.run(debug=True)