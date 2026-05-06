import sqlite3
import csv
import io
from flask import Flask, render_template, request, redirect, url_for, Response

app = Flask(__name__)
DB = 'checkins.db'


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS checkins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            accomplishments TEXT NOT NULL,
            goals TEXT NOT NULL,
            challenges TEXT NOT NULL,
            tool_name TEXT,
            tool_description TEXT,
            tool_link TEXT,
            tool_rating TEXT,
            submitted_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/submit', methods=['POST'])
def submit():
    data = request.form
    conn = get_db()
    conn.execute('''
        INSERT INTO checkins
            (name, department, accomplishments, goals, challenges,
             tool_name, tool_description, tool_link, tool_rating)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        data['name'],
        data['department'],
        data['accomplishments'],
        data['goals'],
        data['challenges'],
        data.get('tool_name', ''),
        data.get('tool_description', ''),
        data.get('tool_link', ''),
        data.get('tool_rating', ''),
    ))
    conn.commit()
    conn.close()
    return redirect(url_for('dashboard'))


@app.route('/dashboard')
def dashboard():
    conn = get_db()
    entries = conn.execute(
        'SELECT * FROM checkins ORDER BY submitted_at DESC'
    ).fetchall()
    conn.close()
    return render_template('dashboard.html', entries=entries)


@app.route('/export/csv')
def export_csv():
    conn = get_db()
    entries = conn.execute('SELECT * FROM checkins ORDER BY submitted_at DESC').fetchall()
    conn.close()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([
        'ID', 'Name', 'Department', 'Accomplishments', 'Goals', 'Challenges',
        'Tool Name', 'Tool Description', 'Tool Link', 'Tool Rating', 'Submitted At'
    ])
    for row in entries:
        writer.writerow(list(row))

    return Response(
        output.getvalue(),
        mimetype='text/csv',
        headers={'Content-Disposition': 'attachment; filename=checkins.csv'}
    )


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
