# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Spendly** — a Flask-based expense tracker web app targeting Indian Rupee users. This is a scaffold project with placeholder routes; core features (database, auth, CRUD) are to be implemented step-by-step.

## Setup & Commands

```bash
cd expense-tracker

# Create and activate virtual environment (one-time)
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run development server
python app.py          # listens on http://localhost:5001

# Run tests
pytest
pytest path/to/test.py -v   # single file
pytest -k test_name         # single test by name
```

**Dependencies** (requirements.txt): `flask==3.1.3`, `werkzeug==3.1.6`, `pytest==8.3.5`, `pytest-flask==1.3.0`

## Architecture

- **Flask app** (`app.py`): single-file app, `debug=True`, port 5001. Routes are scaffolded with placeholder implementations (logout, profile, expense CRUD). Real routes render Jinja2 templates; placeholder routes return plain-text strings.
- **Database** (`database/db.py`): not yet implemented. Expected to expose `get_db()` (SQLite connection with row_factory + foreign keys), `init_db()` (CREATE TABLE IF NOT EXISTS), and `seed_db()` (sample data).
- **Templates**: Jinja2 with `base.html` as layout. Pages: landing, login, register, terms, privacy. All navigation lives in the base template navbar; footer includes Terms and Privacy links.
- **Static assets**: CSS (`style.css`, `landing.css`) and JS (`main.js`) under `static/`. Landing page has a video modal (#videoModal) triggered by the "See how it works" button.
- **Fonts**: Google Fonts — DM Serif Display (headings) and DM Sans (body).

## Testing

Tests use `pytest` + `pytest-flask`. No test files exist yet. When adding tests, use the `app` fixture provided by `pytest-flask` and the `client` fixture from `app.py`.

## Notes

- The `venv/` directory is gitignored but present locally.
- No package manager beyond pip; no JavaScript build tooling.
- `expense_tracker.db` is gitignored (SQLite database file).
- `.claude/plans/` is gitignored.
