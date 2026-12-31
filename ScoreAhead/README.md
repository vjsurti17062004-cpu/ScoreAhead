# ScoreAhead

ScoreAhead is a Flask and SQLite student score prediction portal. It uses the saved estimators in `saved_models/` and the fixed feature order in `ml/normalizer.py`.

## Setup and run

1. Create a Python 3.10+ virtual environment and activate it.
2. Install dependencies with `python -m pip install -r requirements.txt`.
3. Set a stable secret key before starting, for example `SECRET_KEY` to a randomly generated 32-byte value. If unset, the app makes a random key at startup; sessions will expire when the process restarts.
4. Run `flask --app app init-db` to create the SQLite schema and local demo users.
5. Run `python app.py` (or `flask --app app run`). Debug mode is off unless `FLASK_DEBUG=true` is set.

Demo accounts (created by `init-db`):

| Role | Enrollment | Password |
|---|---|---|
| Student, good standing | `student_good` | `GoodStudent2026!` |
| Student, at risk | `student_risk` | `AtRiskStudent2026!` |
| Admin | `admin` | `AdminScore2026!` |

Change these passwords before deploying anywhere accessible to others. Passwordless `/demo/<username>` access is disabled unless `ENABLE_DEMO_LOGIN=true` is explicitly configured.

## Database migration

`db.create_all()` safely creates the new `term_marks` table in an existing SQLite database. Before running `init-db` on the old bundled database, back it up: the seeder removes the old bundled evaluation accounts (and their related records) because they used known passwords, then creates the three documented demo accounts. Other accounts and tables are preserved. To start clean, stop the app, back up and remove `instance/scoreahead.db`, then run `flask --app app init-db`.

## Project layout

- `app.py`: Flask routes, access control, and PDF generation
- `models/`: SQLAlchemy entities and SQLite setup
- `config/`: course catalog and scoring scales
- `ml/`: feature normalization, prediction, explanations, and training
- `saved_models/`: existing trained artifacts; keep the feature order unchanged
- `templates/`, `static/`: Bootstrap pages, styles, and browser scripts
- `seed.py`: local demo account seeding
- `tests/`, `verify_system.py`: automated and smoke checks

## Checks

Run `python -m pytest -q` for the pytest suite and `python verify_system.py` for the smoke check.
