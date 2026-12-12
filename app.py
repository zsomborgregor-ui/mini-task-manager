import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, abort


def create_app(database=None):
    app = Flask(__name__)
    app.config['DATABASE'] = database or os.environ.get('TASK_DB', 'tasks.db')

    def connect():
        db = sqlite3.connect(app.config['DATABASE'])
        db.row_factory = sqlite3.Row
        return db

    with connect() as db:
        db.execute('CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, title TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0)')

    @app.get('/')
    def index():
        with connect() as db:
            tasks = db.execute('SELECT * FROM tasks ORDER BY id DESC').fetchall()
        return render_template('index.html', tasks=tasks)

    @app.post('/tasks')
    def add():
        title = request.form.get('title', '').strip()
        if not title or len(title) > 200:
            abort(400)
        with connect() as db:
            db.execute('INSERT INTO tasks (title) VALUES (?)', (title,))
        return redirect(url_for('index'), code=303)

    @app.post('/tasks/<int:task_id>/toggle')
    def toggle(task_id):
        with connect() as db:
            if not db.execute('UPDATE tasks SET done = 1-done WHERE id = ?', (task_id,)).rowcount:
                abort(404)
        return redirect(url_for('index'), code=303)

    @app.post('/tasks/<int:task_id>/delete')
    def delete(task_id):
        with connect() as db:
            if not db.execute('DELETE FROM tasks WHERE id = ?', (task_id,)).rowcount:
                abort(404)
        return redirect(url_for('index'), code=303)

    @app.get('/health')
    def health():
        with connect() as db:
            db.execute('SELECT COUNT(*) FROM tasks').fetchone()
        return {'status': 'ok'}

    return app


if __name__ == '__main__':
    create_app().run(host='0.0.0.0', port=8000)
