# Weekly Check-In App — Tutorial

## How to Run

1. Install dependencies: `pip install flask`
2. Start the server: `python app.py`
3. Open your browser to `http://localhost:5000`

## How It Works

The Weekly Check-In App is a Flask web application backed by SQLite, so all submitted data persists to a local database file (`checkins.db`) and is available across sessions and users on the same machine. The form collects a team member's name, department, weekly accomplishments, upcoming goals, and current challenges — plus an optional section for logging any new tools or technologies they evaluated that week (with a name, description, optional link, and a 1-5 rating). Submitting the form writes a row to the database and immediately redirects to the dashboard, where all submissions appear as cards sorted by most recent. From the dashboard, any user can download the full dataset as a CSV file with one click, making it easy to drop into Excel or share with leadership.

## AI Tools Used

Built with Claude Code (claude-sonnet-4-6). Claude Code generated all application files from a structured requirements document, including the Flask backend, SQLite schema, Jinja2 templates, CSS styling, and this documentation. The only human steps were reviewing the output and running the app.
