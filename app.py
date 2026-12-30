from flask import Flask, request, redirect, url_for, render_template_string
import os, sqlite3

app = Flask(__name__)
DB_PATH = os.getenv("DB_PATH", "/data/tasks.db")

PAGE = """
<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Docker Task Manager</title>
<style>
body{font-family:Arial,sans-serif;background:#f3f6fb;margin:0;color:#172033}
main{max-width:680px;margin:50px auto;padding:28px;background:white;border-radius:16px;box-shadow:0 8px 28px #15284a14}
h1{margin-top:0}.sub{color:#64748b}.add{display:flex;gap:8px;margin:22px 0}
input{flex:1;padding:12px;border:1px solid #cbd5e1;border-radius:8px;font-size:16px}
button{padding:11px 16px;border:0;border-radius:8px;background:#2563eb;color:white;font-weight:bold;cursor:pointer}
li{display:flex;justify-content:space-between;align-items:center;padding:12px 0;border-bottom:1px solid #e2e8f0}
a{color:#2563eb;text-decoration:none}.done{text-decoration:line-through;color:#94a3b8}
small{color:#64748b}
</style></head><body><main>
<h1>Docker Task Manager</h1><p class="sub">A simple Flask app running inside a Docker container.</p>
<form class="add" method="post" action="/add"><input name="task" placeholder="Enter a task..." required><button>Add task</button></form>
{% if tasks %}<ul style="list-style:none;padding:0">{% for task in tasks %}
<li><span class="{{'done' if task[2] else ''}}">{{task[1]}}</span><span><a href="/toggle/{{task[0]}}">{{'Undo' if task[2] else 'Done'}}</a> · <a href="/delete/{{task[0]}}">Delete</a></span></li>
{% endfor %}</ul>{% else %}<p>No tasks yet. Add your first task above.</p>{% endif %}
<small>Health: <a href="/health">/health</a> · Data stored in a persistent Docker volume.</small>
</main></body></html>
"""

def connect():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    db = sqlite3.connect(DB_PATH)
    db.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0)")
    return db

@app.get("/")
def home():
    with connect() as db:
        tasks = db.execute("SELECT id,title,done FROM tasks ORDER BY id DESC").fetchall()
    return render_template_string(PAGE, tasks=tasks)

@app.post("/add")
def add():
    title = request.form.get("task", "").strip()
    if title:
        with connect() as db:
            db.execute("INSERT INTO tasks(title) VALUES (?)", (title,))
    return redirect(url_for("home"))

@app.get("/toggle/<int:task_id>")
def toggle(task_id):
    with connect() as db:
        db.execute("UPDATE tasks SET done = 1-done WHERE id = ?", (task_id,))
    return redirect(url_for("home"))

@app.get("/delete/<int:task_id>")
def delete(task_id):
    with connect() as db:
        db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    return redirect(url_for("home"))

@app.get("/health")
def health():
    return {"status": "healthy", "application": "docker-task-manager"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
