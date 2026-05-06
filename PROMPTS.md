# AI Prompts Used — Q4 Weekly Check-In App

## Tool Used
Claude Code (claude-sonnet-4-6) — AI coding assistant that reads and writes files, runs terminal commands, and builds full applications through conversation.

## Prompts Used

### 1. Initial Planning
> "lets plan" — followed by reviewing the exam requirements document that described the app's fields, persistence requirements, and tech stack recommendation (Flask + SQLite).

### 2. App Generation
Claude Code read the requirements from `FINAL_EXAM_CLAUDE.md` and planned the following before writing any code:
- File structure (`app.py`, templates, static, requirements.txt)
- SQLite schema with all required fields
- Flask routes for form, submit, dashboard, and CSV export

### 3. Functional Verification
Claude Code ran its own test suite against the app using Flask's test client to confirm:
- Form loads at `/`
- Submission writes to the database and redirects to dashboard
- Dashboard displays submitted entries
- `/export/csv` returns a valid CSV with all data

## How AI Helped

Claude Code handled the entire build: database schema design, backend routing, HTML templating, CSS styling, and end-to-end testing. The human role was providing the requirements doc and approving the plan before execution. Total time from plan approval to working app: under 5 minutes.
