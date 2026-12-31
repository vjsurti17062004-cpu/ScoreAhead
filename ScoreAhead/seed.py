"""Create the three documented local demo accounts."""
from werkzeug.security import generate_password_hash
from models import db, User


def seed_demo_data():
    # Remove the old bundled evaluation identities that used short/shared passwords.
    legacy_demo_ids = {
        "demo_mca", "demo_gu", "demo_btech", "demo_school", "demo_aiml",
        "demo_mech", "demo_civil", "demo_diploma", "255810694005",
        "255810694118", "255810694099",
    }
    for user in User.query.filter(User.enrollment_no.in_(legacy_demo_ids)).all():
        db.session.delete(user)
    accounts = [
        ("Aarav Shah", "student_good", "GoodStudent2026!", "student"),
        ("Diya Patel", "student_risk", "AtRiskStudent2026!", "student"),
        ("ScoreAhead Admin", "admin", "AdminScore2026!", "admin"),
    ]
    for name, enrollment, password, role in accounts:
        user = User.query.filter_by(enrollment_no=enrollment).first()
        if not user:
            db.session.add(User(full_name=name, enrollment_no=enrollment,
                                password=generate_password_hash(password), role=role))
        else:
            user.password = generate_password_hash(password)
    db.session.commit()
