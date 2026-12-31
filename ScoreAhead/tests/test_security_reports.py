import re

from werkzeug.security import generate_password_hash

from app import app, db
from models import User, Prediction


def csrf(client):
    with client.session_transaction() as state:
        state["csrf_token"] = "test-token"
    return "test-token"


def create_user(enrollment, role="student"):
    user = User(full_name=enrollment, enrollment_no=enrollment,
                password=generate_password_hash("valid-password-2026"), role=role)
    db.session.add(user)
    db.session.flush()
    return user


def test_password_bypass_removed_and_pdf_access_control():
    app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)
    with app.app_context():
        db.create_all()
        stamp = str(__import__("uuid").uuid4())[:8]
        student = create_user("student-" + stamp)
        other = create_user("other-" + stamp)
        admin = create_user("admin-" + stamp, "admin")
        prediction = Prediction(user_id=student.id, predicted_score=8.0,
            confidence_lower=7.2, confidence_upper=8.8, score_unit="SPI",
            scoring_system="spi", performance_tier="Good", risk_level="Low Risk",
            trend_label="Stable", positive_factors_json="[]", attention_factors_json="[]",
            recommendations_json="[]")
        db.session.add(prediction)
        db.session.commit()
        pred_id, student_id, other_id, admin_id = prediction.id, student.id, other.id, admin.id

    client = app.test_client()
    token = csrf(client)
    result = client.post("/login", data={"csrf_token": token,
        "enrollment_no": "student-" + stamp, "password": "demo123"})
    assert result.status_code == 302
    with client.session_transaction() as state:
        assert "user_id" not in state
        state.update(user_id=student_id, role="student")
    assert client.get(f"/report/{pred_id}/pdf").status_code == 200
    with client.session_transaction() as state:
        state.update(user_id=other_id, role="student")
    assert client.get(f"/report/{pred_id}/pdf").status_code == 403
    with client.session_transaction() as state:
        state.update(user_id=admin_id, role="admin")
    response = client.get(f"/report/{pred_id}/pdf")
    assert response.status_code == 200
    assert response.mimetype == "application/pdf"
    assert response.data.startswith(b"%PDF")
    with client.session_transaction() as state:
        state.clear()
    assert client.get(f"/report/{pred_id}/pdf").status_code == 302
    with app.app_context():
        for enrollment in ("student-" + stamp, "other-" + stamp, "admin-" + stamp):
            user = User.query.filter_by(enrollment_no=enrollment).first()
            if user:
                db.session.delete(user)
        db.session.commit()
