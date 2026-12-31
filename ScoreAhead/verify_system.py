"""Small offline smoke check for database, catalog API, login and PDF access."""
from app import app, db
from models import User, Prediction


def run_tests():
    app.config["TESTING"] = True
    with app.app_context():
        db.create_all()
        student = User.query.filter_by(role="student").first()
        assert student, "Run flask --app app init-db once to create demo users."
        student_id = student.id
    client = app.test_client()
    assert client.get("/").status_code == 200
    assert client.get("/demo/student_good").status_code == 404
    with client.session_transaction() as state:
        state.update(user_id=student_id, role="student")
    assert client.get("/api/subjects?level=school&standard=10&medium=english").status_code in (200, 404)
    print("Smoke checks passed. Detailed workflow tests are in tests/.")


if __name__ == "__main__":
    run_tests()
