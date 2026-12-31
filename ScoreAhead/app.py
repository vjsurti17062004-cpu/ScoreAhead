"""
app.py

ScoreAhead — Student Academic Performance & SPI Prediction System.
Minor Project (MC03094171) — MCA Semester 3
Lokmanya Institute of Management and Computer Applications (GTU Code: 581)
Project Team Candidates:
  1. Barot Abhishek Dhirajbhai (Enrolment No: 255810694005)
  2. Surti Vaishnavi Jayeshbhai (Enrolment No: 255810694118)
Guide: Asst. Prof. Ambili Thirumeni | Reviewer: Prof. Shital Ma'am

Features:
- GTU & Gujarat University dual-medium curriculum support
- Authentic GTU Credit-weighted SPI/CPI and GU SGPA/CGPA calculations
- Student performance prediction using Scikit-Learn Regression models
- Attendance and study habits correlation analysis
- Clean, responsive college portal interface with printable academic reports
"""

import os
import sys
import json
from functools import wraps
from datetime import datetime, timezone

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from flask import Flask, render_template, request, redirect, url_for, session, flash, send_file, jsonify, abort, make_response
from werkzeug.security import generate_password_hash, check_password_hash
from config import Config
from config.courses import (
    EDUCATION_LEVELS, STUDY_HOURS_OPTIONS, ASSIGNMENT_COMPLETION_OPTIONS,
    EXAM_PREPARATION_OPTIONS, TIME_MANAGEMENT_OPTIONS, LEARNING_RESOURCE_OPTIONS,
    ACADEMIC_GOAL_OPTIONS, UNIVERSITIES, get_school_subjects, get_college_subjects,
    get_course_semester_count
)
from config.scales import GTU_GRADE_OPTIONS, GU_GRADE_OPTIONS
from models import db, User, AcademicRecord, Prediction, HistoricalRecord, ModelBenchmark
from models.database import TermMark
from ml import (
    predict_student_performance, generate_attributions,
    generate_smart_recommendations, run_full_training_pipeline
)

app = Flask(__name__)
app.config.from_object(Config)

# Ensure instance and saved_models directories exist
os.makedirs(os.path.join(Config.BASE_DIR, "instance"), exist_ok=True)
os.makedirs(Config.SAVED_MODELS_DIR, exist_ok=True)
os.makedirs(Config.DATASET_DIR, exist_ok=True)

db.init_app(app)

@app.context_processor
def csrf_context():
    if "csrf_token" not in session:
        import secrets
        session["csrf_token"] = secrets.token_urlsafe(32)
    return {"csrf_token": session["csrf_token"]}

@app.before_request
def validate_csrf():
    if request.method == "POST":
        expected = session.get("csrf_token")
        supplied = request.form.get("csrf_token") or request.headers.get("X-CSRFToken")
        if not expected or not supplied or not __import__("hmac").compare_digest(expected, supplied):
            abort(400, description="Invalid or missing CSRF token")

def ensure_academic_record_schema():
    # Lightweight SQLite schema compatibility for environments without migrations.
    try:
        cols = {row[1] for row in db.session.execute(db.text("PRAGMA table_info(academic_records)")).fetchall()}
        if "probable_current_semester" not in cols:
            db.session.execute(db.text("ALTER TABLE academic_records ADD COLUMN probable_current_semester INTEGER"))
        if "probable_current_score" not in cols:
            db.session.execute(db.text("ALTER TABLE academic_records ADD COLUMN probable_current_score FLOAT"))
        db.session.commit()
    except Exception:
        db.session.rollback()

with app.app_context():
    db.create_all()
    ensure_academic_record_schema()

@app.after_request
def security_headers(response):
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
    return response


# ---------------------------------------------------------------------------
# Auth Guards & Helpers
# ---------------------------------------------------------------------------

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session or session.get("role") != "student":
            flash("Please sign in to access your student portal.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session or session.get("role") != "admin":
            flash("Faculty authentication required for administrative analytics.", "danger")
            return redirect(url_for("admin_login"))
        return f(*args, **kwargs)
    return decorated_function

def report_access_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        uid, role = session.get("user_id"), session.get("role")
        if not uid:
            endpoint = "admin_login" if request.path.startswith("/admin") else "login"
            return redirect(url_for(endpoint, next=request.path))
        if role not in ("admin", "student"):
            abort(403)
        pred_id = kwargs.get("pred_id")
        if role == "student" and pred_id is not None:
            prediction = db.session.get(Prediction, pred_id)
            if prediction is None:
                abort(404)
            if prediction.user_id != uid:
                abort(403)
        return f(*args, **kwargs)
    return decorated

def get_current_user():
    user_id = session.get("user_id")
    return db.session.get(User, user_id) if user_id else None

def get_saved_metadata():
    meta_path = os.path.join(Config.SAVED_MODELS_DIR, "metadata.json")
    if os.path.exists(meta_path):
        try:
            with open(meta_path, "r") as f:
                return json.load(f)
        except Exception:
            pass
    return {}


@app.get("/api/subjects")
@login_required
def api_subjects():
    level = request.args.get("level", "")
    if level == "school":
        subjects = get_school_subjects(request.args.get("standard"), request.args.get("stream"),
                                       request.args.get("medium", "english"), request.args.get("term", 1))
    elif level == "college":
        subjects = get_college_subjects(request.args.get("course", ""), request.args.get("semester"),
                                        request.args.get("medium", "english"), request.args.get("stream"))
    else:
        return jsonify(error="Choose school or college level."), 400
    if not subjects:
        return jsonify(error="No subjects found for those selections."), 404
    return jsonify(subjects=subjects)


# ---------------------------------------------------------------------------
# Public & Landing Routes
# ---------------------------------------------------------------------------

@app.route("/")
def home():
    if session.get("role") == "student":
        return redirect(url_for("dashboard"))
    if session.get("role") == "admin":
        return redirect(url_for("admin_dashboard"))
    return render_template("landing.html")


# ---------------------------------------------------------------------------
# Authentication Routes
# ---------------------------------------------------------------------------

@app.route("/login", methods=["GET", "POST"])
@app.route("/auth/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        enrollment = request.form.get("enrollment_no", "").strip()
        password = request.form.get("password", "")
        user = User.query.filter_by(enrollment_no=enrollment).first()
        if user and check_password_hash(user.password, password):
            session["user_id"] = user.id
            session["user_name"] = user.full_name
            session["role"] = user.role
            flash(f"Welcome back, {user.full_name}!", "success")
            if user.role == "admin":
                return redirect(url_for("admin_dashboard"))
            return redirect(url_for("dashboard"))

        flash("Invalid Enrollment Number or Password. Please verify your credentials.", "danger")
        return redirect(url_for("login"))

    return render_template("auth/login.html")


@app.route("/demo/<username>")
def quick_demo_login(username):
    if not app.config.get("ENABLE_DEMO_LOGIN", False):
        abort(404)
    user = User.query.filter_by(enrollment_no=username.strip()).first()
    if user:
        session.update(user_id=user.id, user_name=user.full_name, role=user.role)
        return redirect(url_for("admin_dashboard" if user.role == "admin" else "dashboard"))
    flash("Demo profile not found.", "warning")
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
@app.route("/auth/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        enrollment_no = request.form.get("enrollment_no", "").strip()
        education_level = request.form.get("education_level", "college_ug")
        university = request.form.get("university", "gtu")
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not full_name or not enrollment_no or not password:
            flash("All fields are required for registration.", "danger")
            return redirect(url_for("register"))
        if len(password) < 8:
            flash("Password must be at least 8 characters long.", "danger")
            return redirect(url_for("register"))

        if password != confirm_password:
            flash("Passwords do not match.", "danger")
            return redirect(url_for("register"))

        if User.query.filter_by(enrollment_no=enrollment_no).first():
            flash("This enrollment number is already registered. Please sign in.", "warning")
            return redirect(url_for("login"))

        new_user = User(
            full_name=full_name,
            enrollment_no=enrollment_no,
            education_level=education_level,
            university=university,
            password=generate_password_hash(password),
            role="student"
        )
        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful! You may now sign in.", "success")
        return redirect(url_for("login"))

    return render_template("auth/register.html", universities=UNIVERSITIES)


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        enrollment_no = (request.form.get("enrollment_no") or request.form.get("username") or "").strip()
        password = request.form.get("password", "")

        admin = User.query.filter_by(enrollment_no=enrollment_no, role="admin").first()
        if admin and check_password_hash(admin.password, password):
            session["user_id"] = admin.id
            session["user_name"] = admin.full_name
            session["role"] = "admin"
            flash("Faculty authenticated successfully.", "success")
            return redirect(url_for("admin_dashboard"))

        flash("Invalid faculty credentials.", "danger")
        return redirect(url_for("admin_login"))

    return render_template("auth/admin_login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been signed out.", "info")
    return redirect(url_for("login"))


# ---------------------------------------------------------------------------
# Student Portal Routes
# ---------------------------------------------------------------------------

@app.route("/dashboard")
@app.route("/student/dashboard")
@login_required
def dashboard():
    user = get_current_user()
    record = AcademicRecord.query.filter_by(user_id=user.id).order_by(AcademicRecord.updated_at.desc()).first()
    prediction = Prediction.query.filter_by(user_id=user.id).order_by(Prediction.created_at.desc()).first()
    return render_template("student/dashboard.html", user=user, record=record, prediction=prediction)


@app.route("/entry", methods=["GET", "POST"])
@app.route("/student/entry", methods=["GET", "POST"])
@login_required
def entry():
    user = get_current_user()
    record = AcademicRecord.query.filter_by(user_id=user.id).order_by(AcademicRecord.updated_at.desc()).first()

    if request.method == "POST":
        university_id = request.form.get("university_id", getattr(user, "university", "gtu") or "gtu")
        edu_level = request.form.get("education_level", user.education_level)
        course_id = request.form.get("course_id", "")
        stream_name = request.form.get("stream_name", "")
        medium_of_study = request.form.get("medium_of_study", "english")

        # Find course name and scoring system from catalog
        level_cfg = next((l for l in EDUCATION_LEVELS if l["id"] == edu_level), None)
        if level_cfg is None:
            flash("Choose a valid education level from the catalog.", "danger")
            return redirect(url_for("entry"))
        course_cfg = next((c for c in level_cfg["courses"] if c["id"] == course_id), None)
        if course_cfg is None:
            flash("Choose a valid course or standard from the catalog.", "danger")
            return redirect(url_for("entry"))
        try:
            selected_semester = int(request.form.get("semester", ""))
        except (ValueError, TypeError):
            flash("Choose your semester before entering marks.", "danger")
            return redirect(url_for("entry"))

        course_name = course_cfg["name"]
        scoring_system = level_cfg["scoring_system"]
        max_semesters = get_course_semester_count(course_id, edu_level)

        if edu_level == "school":
            if not 1 <= selected_semester <= max_semesters:
                flash(f"Choose a valid term for {course_name}.", "danger")
                return redirect(url_for("entry"))
            input_semesters = [selected_semester]
            lower_semester = None
            upper_semester = selected_semester
            if selected_semester > 2 and (
                not record or record.course_id != course_id or record.term2_name != f"Semester {selected_semester - 1}"
            ):
                flash(f"Enter and save Semester {selected_semester - 1} before continuing.", "warning")
                return redirect(url_for("entry"))
        else:
            # For college/diploma/UG/PG, selecting current semester S means enter marks for the previous
            # two semesters only (up to two available). Example: S=4 -> Sem 2 & 3, S=5 -> Sem 3 & 4.
            if not 1 <= selected_semester <= max_semesters:
                flash(f"Choose a semester from 1 to {max_semesters} for {course_name}.", "danger")
                return redirect(url_for("entry"))

            if selected_semester <= 1:
                probable_current_score_raw_sem1 = (request.form.get("probable_current_score") or "").strip()
                if probable_current_score_raw_sem1 == "":
                    flash("Semester 1 has no previous semesters to enter marks for. You can still enter your probable/assumed marks for current Semester 1, or select Semester 2 or higher.", "warning")
                    return redirect(url_for("entry"))
                try:
                    probable_current_score_sem1 = float(probable_current_score_raw_sem1)
                except (ValueError, TypeError):
                    flash("Enter a valid probable/assumed mark for current Semester 1.", "danger")
                    return redirect(url_for("entry"))
                if not 0 <= probable_current_score_sem1 <= 100:
                    flash("Probable/assumed marks for current Semester 1 must be between 0 and 100.", "danger")
                    return redirect(url_for("entry"))

                if not record:
                    record = AcademicRecord(user_id=user.id)
                    db.session.add(record)
                record.university = university_id
                record.education_level = edu_level
                record.course_id = course_id
                record.course_name = course_name
                record.stream_name = stream_name
                record.medium_of_study = medium_of_study
                record.scoring_system = scoring_system
                record.probable_current_semester = selected_semester
                record.probable_current_score = probable_current_score_sem1
                record.updated_at = datetime.now(timezone.utc)
                db.session.commit()
                flash("Probable/assumed marks for current Semester 1 saved. Enter previous semester marks when you select Semester 2 or higher.", "success")
                return redirect(url_for("entry"))

            if selected_semester >= 3:
                lower_semester = selected_semester - 2
                upper_semester = selected_semester - 1
            else:  # selected_semester == 2
                lower_semester = 1
                upper_semester = None
            input_semesters = [s for s in (lower_semester, upper_semester) if s and s >= 1]

            # Sliding-window continuity: the previous saved window must end at the lower semester of this pair.
            if selected_semester >= 4 and lower_semester and lower_semester > 1 and (
                not record or record.course_id != course_id or record.term2_name != f"Semester {lower_semester}"
            ):
                flash(f"Enter and save marks up to Semester {lower_semester} before continuing to Semester {selected_semester}.", "warning")
                return redirect(url_for("entry"))

        term1_name = course_cfg["terms"][0] if (course_cfg and len(course_cfg["terms"]) > 0) else "Term 1"
        term2_name = course_cfg["terms"][1] if (course_cfg and len(course_cfg["terms"]) > 1) else "Term 2"
        if edu_level == "school":
            term1_name = f"Semester {selected_semester - 1}" if selected_semester > 1 else "Previous Semester"
            term2_name = f"Semester {selected_semester}"
        else:
            term1_name = f"Semester {lower_semester}" if lower_semester else "Previous Semester"
            term2_name = f"Semester {upper_semester}" if upper_semester else ""

        try:
            term1_score = float(request.form.get("term1_score", 0.0))
            term1_attendance = float(request.form.get("term1_attendance", 85.0))
            term1_backlogs = int(request.form.get("term1_backlogs", 0))

            term2_score = float(request.form.get("term2_score", 0.0))
            term2_attendance = float(request.form.get("term2_attendance", 85.0))
            term2_backlogs = int(request.form.get("term2_backlogs", 0))
        except (ValueError, TypeError):
            flash("Please ensure all numeric term scores and attendance values are valid.", "danger")
            return redirect(url_for("entry"))
        if any(not 0 <= value <= 100 for value in (term1_attendance, term2_attendance)):
            flash("Attendance must be between 0 and 100 percent.", "danger")
            return redirect(url_for("entry"))
        max_score = float(level_cfg.get("max_score", 100))
        if any(not 0 <= value <= max_score for value in (term1_score, term2_score)):
            flash(f"Scores must be between 0 and {max_score:g} for this level.", "danger")
            return redirect(url_for("entry"))

        # Process dynamic subjects (Theory, Practical & Credits)
        subject_names = request.form.getlist("subject_names[]")
        subject_terms = request.form.getlist("subject_terms[]")
        subject_grades = request.form.getlist("subject_grades[]")
        subject_practical_grades = request.form.getlist("subject_practical_grades[]")
        subject_credits = request.form.getlist("subject_credits[]")
        subject_scores = request.form.getlist("subject_scores[]")
        subject_statuses = request.form.getlist("subject_statuses[]")

        from config.scales import grade_to_point
        stream_cfg = next((stream for stream in course_cfg.get("streams", [])
                           if stream.get("id") == stream_name), None)
        catalog_names = set()
        catalog_credit_map = {}
        catalog_subject_map = {}
        previous_names = set()
        current_names = set()
        if stream_cfg:
            catalog_names.update(stream_cfg.get("term1_subjects", []))
            catalog_names.update(stream_cfg.get("term2_subjects", []))
            previous_names = set(stream_cfg.get("term1_subjects", []))
            current_names = set(stream_cfg.get("term2_subjects", []))
        if edu_level != "school":
            catalog_names = set()
            previous_catalog = get_college_subjects(course_id, lower_semester, medium_of_study, stream_name) if lower_semester else []
            current_catalog = get_college_subjects(course_id, upper_semester, medium_of_study, stream_name) if upper_semester else []
            previous_names = {item["name"] for item in previous_catalog}
            current_names = {item["name"] for item in current_catalog}
            catalog_names.update(previous_names)
            catalog_names.update(current_names)
            catalog_credit_map = {item["name"]: item["credits"] for item in previous_catalog + current_catalog}
            catalog_subject_map = {item["name"]: item for item in previous_catalog + current_catalog}
        subjects_data = []
        for i in range(len(subject_names)):
            s_name = subject_names[i].strip()
            if not s_name:
                continue
            try:
                s_term = int(subject_terms[i]) if i < len(subject_terms) else 1
            except (ValueError, TypeError):
                flash("A subject has an invalid term selection.", "danger")
                return redirect(url_for("entry"))
            if s_term not in (1, 2) or (catalog_names and s_name not in catalog_names):
                flash(f"Subject '{s_name}' is not part of the selected course catalog.", "danger")
                return redirect(url_for("entry"))
            if edu_level != "school":
                term_names = previous_names if s_term == 1 else current_names
                expected_semester = lower_semester if s_term == 1 else upper_semester
                if s_name not in term_names:
                    flash(f"{s_name} is not listed for Semester {expected_semester}.", "danger")
                    return redirect(url_for("entry"))
            s_grade = subject_grades[i] if i < len(subject_grades) else ""
            s_practical = subject_practical_grades[i] if i < len(subject_practical_grades) else "NA"
            s_status = subject_statuses[i] if i < len(subject_statuses) else "regular"
            try:
                s_credits = float(subject_credits[i]) if (i < len(subject_credits) and subject_credits[i]) else 4.0
            except (ValueError, TypeError):
                s_credits = 4.0
            if edu_level != "school":
                s_credits = float(catalog_credit_map.get(s_name, 4))
            try:
                s_score = float(subject_scores[i]) if (i < len(subject_scores) and subject_scores[i]) else None
            except (ValueError, TypeError):
                flash(f"Enter a valid mark for {s_name}.", "danger")
                return redirect(url_for("entry"))
            if s_score is not None and not 0 <= s_score <= 100:
                flash(f"Marks for {s_name} must be between 0 and 100.", "danger")
                return redirect(url_for("entry"))
            allowed_grades = {"AA", "AB", "BB", "BC", "CC", "CD", "DD", "FF", "O+", "O", "A+", "A", "B+", "B", "C", "P", "F"}
            if s_grade and s_grade not in allowed_grades:
                flash(f"Choose a valid grade for {s_name}.", "danger")
                return redirect(url_for("entry"))

            # Compute combined point if practical grade exists
            if s_grade and s_practical and s_practical != "NA":
                th_pt = grade_to_point(s_grade)
                pr_pt = grade_to_point(s_practical)
                s_pt = round((th_pt * 0.7) + (pr_pt * 0.3), 2)
            elif s_grade:
                s_pt = round(grade_to_point(s_grade), 2)
            else:
                s_pt = None

            subjects_data.append({
                "code": catalog_subject_map.get(s_name, {}).get("code", ""),
                "name": s_name,
                "term": s_term,
                "credits": s_credits,
                "grade": s_grade,
                "theory_grade": s_grade,
                "practical_grade": s_practical,
                "points": s_pt,
                "marks": s_score,
                "max_marks": 100.0 if s_score is not None else None,
                "status": s_status,
            })

        # Behaviour questions (safe float/int parsing)
        def _parse_int_safe(val, default=3):
            try:
                return int(round(float(val)))
            except (ValueError, TypeError):
                return default

        study_hours = _parse_int_safe(request.form.get("study_hours", 3))
        assignment_completion = _parse_int_safe(request.form.get("assignment_completion", 3))
        exam_preparation = _parse_int_safe(request.form.get("exam_preparation", 3))
        time_management = _parse_int_safe(request.form.get("time_management", 3))
        learning_resources = _parse_int_safe(request.form.get("learning_resources", 3))
        academic_goal = request.form.get("academic_goal", "first_class")

        # Circumstance comments & qualitative tags
        semester_comments = request.form.get("semester_comments", "").strip()
        circumstance_tags = request.form.getlist("circumstance_tags[]")

        # Optional probable/assumed marks for the selected current semester.
        probable_current_score_raw = (request.form.get("probable_current_score") or "").strip()
        probable_current_score = None
        if probable_current_score_raw != "":
            try:
                probable_current_score = float(probable_current_score_raw)
            except (ValueError, TypeError):
                flash("Enter a valid probable/assumed mark for the current semester.", "danger")
                return redirect(url_for("entry"))
            if not 0 <= probable_current_score <= max_score:
                flash(f"Probable/assumed current semester marks must be between 0 and {max_score:g}.", "danger")
                return redirect(url_for("entry"))

        # Auto-link Re-check and Remedial status with circumstance tags
        has_recheck = any(s.get("status") in ("recheck_applied", "reassess_applied") for s in subjects_data)
        has_remedial_cleared = any(s.get("status") == "remedial_cleared" for s in subjects_data)
        if has_recheck and "Re-checking / Re-assessment Appeal" not in circumstance_tags:
            circumstance_tags.append("Re-checking / Re-assessment Appeal")
        if has_remedial_cleared and "Remedial & Backlog Academic Recovery" not in circumstance_tags:
            circumstance_tags.append("Remedial & Backlog Academic Recovery")

        if not record:
            record = AcademicRecord(user_id=user.id)
            db.session.add(record)

        record.university = university_id
        record.education_level = edu_level
        record.course_id = course_id
        record.course_name = course_name
        record.stream_name = stream_name
        record.medium_of_study = medium_of_study
        user.medium_of_study = medium_of_study
        record.scoring_system = scoring_system
        # Mathematical Backlog Synchronization for 100% Precision
        t1_computed_backlogs = sum(1 for s in subjects_data if s["term"] == 1 and (s.get("grade") == "FF" or s.get("status") == "remedial_pending" or (s.get("marks") is not None and float(s["marks"]) < 35)))
        t2_computed_backlogs = sum(1 for s in subjects_data if s["term"] == 2 and (s.get("grade") == "FF" or s.get("status") == "remedial_pending" or (s.get("marks") is not None and float(s["marks"]) < 35)))
        if t1_computed_backlogs > 0:
            term1_backlogs = max(term1_backlogs, t1_computed_backlogs)
        if t2_computed_backlogs > 0:
            term2_backlogs = max(term2_backlogs, t2_computed_backlogs)

        record.term1_name = term1_name
        record.term1_score = term1_score
        record.term1_attendance = term1_attendance
        record.term1_backlogs = term1_backlogs
        record.term2_name = term2_name
        record.term2_score = term2_score
        record.term2_attendance = term2_attendance
        record.term2_backlogs = term2_backlogs
        record.subjects_json = json.dumps(subjects_data)
        record.study_hours = study_hours
        record.assignment_completion = assignment_completion
        record.exam_preparation = exam_preparation
        record.time_management = time_management
        record.learning_resources = learning_resources
        record.academic_goal = academic_goal
        record.semester_comments = semester_comments
        record.circumstance_tags_json = json.dumps(circumstance_tags)
        record.probable_current_semester = selected_semester
        record.probable_current_score = probable_current_score
        record.is_completed = True if edu_level != "school" else not (selected_semester == 1)
        record.updated_at = datetime.now(timezone.utc)

        user.university = university_id
        user.education_level = edu_level
        user.course_id = course_id
        user.course_name = course_name
        user.stream_name = stream_name

        db.session.commit()
        if edu_level == "school" and selected_semester == 1:
            flash("Enter one more term to get your prediction.", "info")
            return redirect(url_for("entry"))
        flash("Academic record and semester circumstances saved successfully. Please review your profile.", "success")
        return redirect(url_for("review"))

    selected_semester_value = ""
    if record:
        level_for_record = record.education_level or user.education_level
        course_for_record = record.course_id or (user.course_id or "")
        sem_count = get_course_semester_count(course_for_record, level_for_record) if course_for_record else 0
        term2_match = re.search(r"Semester\s+(\d+)", record.term2_name or "")
        term1_match = re.search(r"Semester\s+(\d+)", record.term1_name or "")
        if term2_match:
            upper_sem = int(term2_match.group(1))
            if level_for_record == "school":
                selected_semester_value = str(upper_sem)
            else:
                selected_semester_value = str(min(upper_sem + 1, sem_count or (upper_sem + 1)))
        elif term1_match and level_for_record != "school":
            # Single previous-semester save (e.g. selected current Semester 2 -> entered Semester 1 only).
            lower_sem = int(term1_match.group(1))
            selected_semester_value = str(min(lower_sem + 1, sem_count or (lower_sem + 1)))

    return render_template(
        "student/entry.html",
        user=user,
        record=record,
        saved_tags=record.get_circumstance_tags() if record else [],
        selected_semester_value=selected_semester_value,
        universities=UNIVERSITIES,
        gtu_grades=GTU_GRADE_OPTIONS,
        gu_grades=GU_GRADE_OPTIONS,
        education_levels=EDUCATION_LEVELS,
        study_hours_options=STUDY_HOURS_OPTIONS,
        assignment_options=ASSIGNMENT_COMPLETION_OPTIONS,
        exam_prep_options=EXAM_PREPARATION_OPTIONS,
        time_mgmt_options=TIME_MANAGEMENT_OPTIONS,
        resource_options=LEARNING_RESOURCE_OPTIONS,
        goal_options=ACADEMIC_GOAL_OPTIONS,
        semester_count=get_course_semester_count(
            record.course_id if record else (user.course_id or ""),
            record.education_level if record else user.education_level
        )
    )


@app.route("/review")
@app.route("/student/review")
@login_required
def review():
    user = get_current_user()
    record = AcademicRecord.query.filter_by(user_id=user.id).order_by(AcademicRecord.updated_at.desc()).first()
    if not record or not record.is_completed:
        flash("Please complete your academic record details first.", "warning")
        return redirect(url_for("entry"))

    subjects = record.get_subjects()
    circumstance_tags = record.get_circumstance_tags()
    return render_template("student/review.html", user=user, record=record, subjects=subjects, circumstance_tags=circumstance_tags)


@app.route("/predict", methods=["POST"])
@login_required
def run_prediction():
    user = get_current_user()
    record = AcademicRecord.query.filter_by(user_id=user.id).order_by(AcademicRecord.updated_at.desc()).first()

    if not record or not record.is_completed:
        flash("Academic record incomplete. Please submit your data first.", "warning")
        return redirect(url_for("entry"))

    res = predict_student_performance(record)
    if not res:
        # If model is not trained yet, run training pipeline automatically
        run_full_training_pipeline()
        res = predict_student_performance(record)

    positive_factors, attention_factors = generate_attributions(record, res)
    recommendations = generate_smart_recommendations(record, res)

    # Determine target term name from catalog
    target_name = "Upcoming Semester SPI"
    for lvl in EDUCATION_LEVELS:
        for c in lvl["courses"]:
            if c["id"] == record.course_id:
                target_name = c.get("target_term", target_name)
                break

    prediction = Prediction(
        user_id=user.id,
        academic_record_id=record.id,
        predicted_score=res["predicted_score"],
        confidence_lower=res["confidence_lower"],
        confidence_upper=res["confidence_upper"],
        score_unit=res["score_unit"],
        scoring_system=res["scoring_system"],
        target_term_name=target_name,
        performance_tier=res["performance_tier"],
        risk_level=res["risk_level"],
        trend_label=res["trend_label"],
        positive_factors_json=json.dumps(positive_factors),
        attention_factors_json=json.dumps(attention_factors),
        recommendations_json=json.dumps(recommendations),
        circumstance_analysis_json=json.dumps(res.get("circumstance_analysis", {})),
        circumstance_impact_score=res.get("circumstance_impact_score", 0.0),
        circumstance_summary=res.get("circumstance_summary", "")
    )
    db.session.add(prediction)
    db.session.commit()

    flash("Semester prediction and performance report generated successfully!", "success")
    return redirect(url_for("prediction_result"))


@app.route("/prediction")
@app.route("/student/prediction")
@login_required
def prediction_result():
    user = get_current_user()
    prediction = Prediction.query.filter_by(user_id=user.id).order_by(Prediction.created_at.desc()).first()
    if not prediction:
        flash("No active prediction found. Please submit your academic record to generate one.", "info")
        return redirect(url_for("entry"))

    record = AcademicRecord.query.get(prediction.academic_record_id) if prediction.academic_record_id else (
        AcademicRecord.query.filter_by(user_id=user.id).order_by(AcademicRecord.updated_at.desc()).first()
    )
    metadata = get_saved_metadata()

    return render_template(
        "student/prediction.html",
        user=user,
        record=record,
        prediction=prediction,
        positive_factors=prediction.get_positive_factors(),
        attention_factors=prediction.get_attention_factors(),
        recommendations=prediction.get_recommendations(),
        circumstance_analysis=prediction.get_circumstance_analysis(),
        model_name=metadata.get("best_algorithm", "Ensemble Regressor")
    )


@app.route("/report")
@report_access_required
def latest_academic_report():
    user_id = session.get("user_id")
    query = Prediction.query.order_by(Prediction.created_at.desc())
    if session.get("role") == "student":
        query = query.filter_by(user_id=user_id)
    prediction = query.first()
    if not prediction:
        flash("No active prediction found. Please submit your academic record to generate one.", "info")
        return redirect(url_for("entry"))
    return redirect(url_for("academic_report", pred_id=prediction.id))


@app.route("/report/<int:pred_id>")
@report_access_required
def academic_report(pred_id):
    prediction = Prediction.query.get_or_404(pred_id)
    user = User.query.get_or_404(prediction.user_id)
    record = AcademicRecord.query.get(prediction.academic_record_id) or (
        AcademicRecord.query.filter_by(user_id=user.id).first()
    )
    return render_template(
        "student/report.html",
        user=user,
        record=record,
        prediction=prediction,
        positive_factors=prediction.get_positive_factors(),
        attention_factors=prediction.get_attention_factors(),
        recommendations=prediction.get_recommendations(),
        circumstance_analysis=prediction.get_circumstance_analysis()
    )


@app.route("/report/<int:pred_id>/pdf")
@report_access_required
def academic_report_pdf(pred_id):
    import unicodedata
    prediction = Prediction.query.get_or_404(pred_id)
    student = User.query.get_or_404(prediction.user_id)
    record = db.session.get(AcademicRecord, prediction.academic_record_id) if prediction.academic_record_id else None
    # Draw a compact, designed one-page report using only built-in PDF fonts.
    # This keeps the endpoint dependency-free while giving the download clear hierarchy.
    page_width, page_height = 612, 792
    commands = []
    def pdf_text(value, x, top, size=10, color=(.12, .18, .28), bold=False):
        clean = " ".join(unicodedata.normalize("NFKD", str(value)).encode("ascii", "replace").decode("ascii").split())
        clean = clean.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        r, g, b = color
        font = "F2" if bold else "F1"
        baseline = page_height - top - size
        commands.append(f"{r:.3f} {g:.3f} {b:.3f} rg BT /{font} {size} Tf {x:.1f} {baseline:.1f} Td ({clean}) Tj ET")
    def pdf_rect(x, top, width, height, color, stroke=None):
        r, g, b = color
        y = page_height - top - height
        if stroke:
            sr, sg, sb = stroke
            commands.append(f"{sr:.3f} {sg:.3f} {sb:.3f} RG 0.7 w {r:.3f} {g:.3f} {b:.3f} rg {x:.1f} {y:.1f} {width:.1f} {height:.1f} re B")
        else:
            commands.append(f"{r:.3f} {g:.3f} {b:.3f} rg {x:.1f} {y:.1f} {width:.1f} {height:.1f} re f")
    def pdf_rule(x1, top, x2, color=(.86, .89, .93)):
        y = page_height - top
        r, g, b = color
        commands.append(f"{r:.3f} {g:.3f} {b:.3f} RG 0.7 w {x1:.1f} {y:.1f} m {x2:.1f} {y:.1f} l S")

    navy = (.10, .18, .34)
    blue = (.15, .39, .86)
    muted = (.39, .45, .54)
    white = (1, 1, 1)
    left, right = 42, 570
    content_width = right - left

    # Header band
    pdf_rect(0, 0, page_width, 112, navy)
    pdf_rect(0, 108, page_width, 4, blue)
    pdf_text("SCOREAHEAD  /  STUDENT PERFORMANCE", left, 22, 9, (.72, .81, .98), True)
    pdf_text("Academic Prediction Report", left, 43, 22, white, True)
    pdf_text(f"REPORT  SA-{prediction.id}    |    GENERATED {datetime.now().strftime('%d %b %Y, %H:%M')}", left, 79, 9, (.83, .88, .96))

    # Student identity panel
    y = 130
    pdf_rect(left, y, content_width, 76, (.965, .976, .995), (.87, .90, .95))
    pdf_text("STUDENT", left + 14, y + 10, 8, muted, True)
    pdf_text(student.full_name or "Student", left + 14, y + 26, 12, navy, True)
    pdf_text(f"Enrollment: {student.enrollment_no or 'Not set'}", left + 14, y + 48, 9, muted)
    pdf_text("PROGRAM / COURSE", left + 284, y + 10, 8, muted, True)
    course = (record.course_name if record else student.course_name) or "Not set"
    pdf_text(course[:42], left + 284, y + 26, 11, navy, True)
    pdf_text(f"Target term: {prediction.target_term_name or 'Upcoming semester'}", left + 284, y + 48, 9, muted)

    # Three compact score highlight cards
    y = 222
    pdf_text("PERFORMANCE AT A GLANCE", left, y, 9, blue, True)
    y += 17
    gap = 10
    card_width = (content_width - 2 * gap) / 3
    total_backlogs = (record.term1_backlogs + record.term2_backlogs) if record else 0
    metric_values = [
        ("PREDICTED SCORE", f"{prediction.predicted_score} {prediction.score_unit}", f"Range {prediction.confidence_lower} - {prediction.confidence_upper}", (.92, .96, 1)),
        ("CLASSIFICATION", prediction.performance_tier or "Not available", prediction.trend_label or "Performance outlook", (.94, .98, .96)),
        ("ACADEMIC STANDING", prediction.risk_level or "Not available", f"Active backlogs: {total_backlogs}", (.99, .97, .91)),
    ]
    for index, (label, value, note, fill) in enumerate(metric_values):
        x = left + index * (card_width + gap)
        pdf_rect(x, y, card_width, 76, fill, (.87, .90, .95))
        pdf_text(label, x + 10, y + 9, 7.5, muted, True)
        value_size = 16 if index == 0 else 10
        pdf_text(value[:30], x + 10, y + 26, value_size, navy, True)
        pdf_text(note[:42], x + 10, y + 54, 8, muted)

    # Semester summary
    y += 94
    pdf_text("SEMESTER SUMMARY", left, y, 9, blue, True)
    y += 16
    pdf_rect(left, y, content_width, 43, (.97, .98, .99), (.88, .91, .95))
    if record:
        pdf_text(f"{record.term1_name}: {record.term1_score} {prediction.score_unit}   |   Attendance {record.term1_attendance}%   |   Backlogs {record.term1_backlogs}", left + 11, y + 8, 8.5)
        pdf_text(f"{record.term2_name}: {record.term2_score} {prediction.score_unit}   |   Attendance {record.term2_attendance}%   |   Backlogs {record.term2_backlogs}", left + 11, y + 25, 8.5)
    else:
        pdf_text("Academic record is unavailable.", left + 11, y + 14, 9, muted)

    # Subject grades table
    y += 58
    pdf_text("SUBJECT PERFORMANCE", left, y, 9, blue, True)
    y += 16
    pdf_rect(left, y, content_width, 22, navy)
    pdf_text("SUBJECT", left + 10, y + 6, 8, white, True)
    pdf_text("CREDITS", left + 365, y + 6, 8, white, True)
    pdf_text("GRADE / MARKS", left + 438, y + 6, 8, white, True)
    y += 22
    subjects = record.get_subjects() if record else []
    if subjects:
        for index, subject in enumerate(subjects[:10]):
            if index % 2 == 0:
                pdf_rect(left, y, content_width, 22, (.97, .98, .995))
            name = str(subject.get("name", "Subject"))
            grade = subject.get("theory_grade") or subject.get("grade")
            if subject.get("marks") is not None:
                grade = f"{subject.get('marks')}%"
            practical = subject.get("practical_grade")
            if practical and practical != "NA":
                grade = f"{grade or '-'} / Pr: {practical}"
            pdf_text(name[:55], left + 10, y + 6, 8.5)
            pdf_text(f"{subject.get('credits') or 4} cr", left + 365, y + 6, 8.5, muted)
            pdf_text(str(grade or "Not entered")[:22], left + 438, y + 6, 8.5, navy, True)
            pdf_rule(left, y + 22, right)
            y += 22
    else:
        pdf_text("No subject details were included in this record.", left + 10, y + 7, 8.5, muted)
        y += 22

    # Keep guidance compact; prioritize the subject table when it fills the page.
    attention = prediction.get_attention_factors()[:3]
    recommendations = prediction.get_recommendations()[:3]
    if y <= 615:
        y += 14
        pdf_text("NEXT STEPS", left, y, 9, blue, True)
        y += 16
        pdf_rect(left, y, content_width, 74, (.97, .98, 1), (.88, .91, .96))
        guidance = []
        guidance.extend([f"Focus: {item.get('title', item) if isinstance(item, dict) else item}" for item in attention[:2]])
        guidance.extend([f"Suggested action: {item.get('title', item) if isinstance(item, dict) else item}" for item in recommendations[:2]])
        if not guidance:
            guidance = ["Continue consistent preparation and review your subject-wise progress."]
        for index, item in enumerate(guidance[:3]):
            clean = unicodedata.normalize("NFKD", str(item)).encode("ascii", "replace").decode("ascii")
            pdf_text(clean[:94], left + 11, y + 9 + index * 18, 8.5, navy)
        y += 82
    pdf_rule(left, 748, right)
    pdf_text("ScoreAhead estimates support planning and are not official university results.", left, 758, 8, muted)

    # Build a standards-compliant PDF using built-in Helvetica fonts.
    stream = "\n".join(commands).encode("ascii")
    objects = [None, b"<< /Type /Catalog /Pages 2 0 R >>", None,
               b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
               b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>"]
    page_refs = []
    page_id = len(objects)
    content_id = page_id + 1
    page_refs.append(f"{page_id} 0 R")
    objects.extend([
        f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {page_width} {page_height}] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents {content_id} 0 R >>".encode("ascii"),
        f"<< /Length {len(stream)} >>\nstream\n".encode("ascii") + stream + b"\nendstream"
    ])
    objects[2] = f"<< /Type /Pages /Kids [{' '.join(page_refs)}] /Count {len(page_refs)} >>".encode("ascii")

    pdf_bytes = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for object_id, obj in enumerate(objects[1:], start=1):
        offsets.append(len(pdf_bytes))
        pdf_bytes.extend(f"{object_id} 0 obj\n".encode("ascii"))
        pdf_bytes.extend(obj)
        pdf_bytes.extend(b"\nendobj\n")
    xref_offset = len(pdf_bytes)
    pdf_bytes.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode("ascii"))
    for offset in offsets[1:]:
        pdf_bytes.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    pdf_bytes.extend(f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref_offset}\n%%EOF".encode("ascii"))

    response = make_response(bytes(pdf_bytes))
    response.mimetype = "application/pdf"
    response.headers["Content-Disposition"] = f'attachment; filename="scoreahead-report-{pred_id}.pdf"'
    return response

@app.route("/prediction/<int:pred_id>/actual", methods=["POST"])
@login_required
def record_actual_score(pred_id):
    prediction = Prediction.query.get_or_404(pred_id)
    try:
        actual_val = float(request.form.get("actual_score"))
        prediction.actual_score = actual_val
        db.session.commit()
        flash(f"Actual score ({actual_val} {prediction.score_unit}) recorded. Thank you for contributing to model validation!", "success")
    except (ValueError, TypeError):
        flash("Invalid numerical score entered.", "danger")
    return redirect(url_for("prediction_result"))


@app.route("/history")
@app.route("/student/history")
@login_required
def history():
    user = get_current_user()
    predictions = Prediction.query.filter_by(user_id=user.id).order_by(Prediction.created_at.desc()).all()
    return render_template("student/history.html", user=user, predictions=predictions)


@app.route("/profile", methods=["GET", "POST"])
@app.route("/student/profile", methods=["GET", "POST"])
@login_required
def profile():
    user = get_current_user()
    if request.method == "POST":
        action = request.form.get("action")
        if action == "update_profile":
            user.full_name = request.form.get("full_name", user.full_name).strip()
            user.education_level = request.form.get("education_level", user.education_level)
            db.session.commit()
            session["user_name"] = user.full_name
            flash("Profile details updated.", "success")
        elif action == "change_password":
            current_pw = request.form.get("current_password", "")
            new_pw = request.form.get("new_password", "")
            confirm_pw = request.form.get("confirm_new_password", "")

            if not check_password_hash(user.password, current_pw):
                flash("Current password incorrect.", "danger")
            elif new_pw != confirm_pw:
                flash("New passwords do not match.", "danger")
            elif len(new_pw) < 4:
                flash("New password must be at least 4 characters.", "warning")
            else:
                user.password = generate_password_hash(new_pw)
                db.session.commit()
                flash("Password updated successfully.", "success")
        return redirect(url_for("profile"))

    return render_template("student/profile.html", user=user)


# ---------------------------------------------------------------------------
# Faculty / Admin Portal Routes
# ---------------------------------------------------------------------------

@app.route("/admin/dashboard")
@admin_required
def admin_dashboard():
    total_students = User.query.filter_by(role="student").count()
    school_count = User.query.filter_by(role="student", education_level="school").count()
    diploma_count = User.query.filter_by(role="student", education_level="diploma").count()
    college_ug_count = User.query.filter_by(role="student", education_level="college_ug").count()
    college_pg_count = User.query.filter_by(role="student", education_level="college_pg").count()

    high_risk_count = Prediction.query.filter_by(risk_level="High Risk").count()
    metadata = get_saved_metadata()

    return render_template(
        "admin/dashboard.html",
        total_students=total_students,
        school_count=school_count,
        diploma_count=diploma_count,
        college_ug_count=college_ug_count,
        college_pg_count=college_pg_count,
        high_risk_count=high_risk_count,
        metadata=metadata
    )


@app.route("/admin/students")
@admin_required
def admin_students():
    tier = request.args.get("tier")
    risk = request.args.get("risk")

    query = User.query.filter_by(role="student")
    if tier:
        query = query.filter_by(education_level=tier)

    students = query.order_by(User.created_at.desc()).all()
    student_data = []

    for s in students:
        rec = AcademicRecord.query.filter_by(user_id=s.id).order_by(AcademicRecord.updated_at.desc()).first()
        pred = Prediction.query.filter_by(user_id=s.id).order_by(Prediction.created_at.desc()).first()

        if risk == "high" and (not pred or pred.risk_level != "High Risk"):
            continue

        student_data.append({
            "user": s,
            "record": rec,
            "prediction": pred,
        })

    return render_template(
        "admin/students.html",
        student_data=student_data,
        current_tier=tier,
        risk_filter=risk
    )


@app.route("/admin/factors")
@admin_required
def admin_factors():
    metadata = get_saved_metadata()
    return render_template("admin/factors.html", metadata=metadata)


@app.route("/admin/training")
@admin_required
def admin_training():
    metadata = get_saved_metadata()
    return render_template("admin/training.html", metadata=metadata)


@app.route("/admin/train-action", methods=["POST"])
@admin_required
def admin_train_action():
    meta = run_full_training_pipeline()
    flash(f"Retraining complete! Best Algorithm: {meta['best_algorithm']} with R²: {(meta['r2_score']*100):.1f}%", "success")
    return redirect(url_for("admin_training"))


@app.route("/admin/students/<int:user_id>/delete", methods=["POST"])
@admin_required
def admin_delete_student(user_id):
    student = User.query.filter_by(id=user_id, role="student").first_or_404()

    # Remove related term marks explicitly (not covered by User relationship cascades).
    TermMark.query.filter_by(user_id=student.id).delete(synchronize_session=False)

    db.session.delete(student)
    db.session.commit()

    flash(f"Student '{student.full_name}' ({student.enrollment_no}) and related records were deleted.", "success")
    return redirect(request.referrer or url_for("admin_students"))


# ---------------------------------------------------------------------------
# Database Seeder & Demo Accounts
# ---------------------------------------------------------------------------

from seed import seed_demo_data


# Ensure demo accounts and predictions exist on WSGI boot
# ---------------------------------------------------------------------------
# CLI Command
# ---------------------------------------------------------------------------

@app.cli.command("init-db")
def init_db():
    with app.app_context():
        db.create_all()
        seed_demo_data()
        print("Universal Database initialized & demo accounts seeded.")


# ---------------------------------------------------------------------------
# Application Entry Point
# ---------------------------------------------------------------------------

def get_local_ip():
    try:
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


if __name__ == "__main__":
    local_ip = get_local_ip()
    print("\n" + "="*75)
    print(" ScoreAhead — Student Academic Performance & SPI Prediction System")
    print(" Team: Barot Abhishek Dhirajbhai (255810694005) & Surti Vaishnavi (255810694118)")
    print(" MCA 3rd Sem Minor Project — Lokmanya Institute (GTU Code: 581)")
    print(" Guide: Asst. Prof. Ambili Thirumeni | Reviewer: Prof. Shital Ma'am")
    print(" " + "-"*73)
    print(" * Laptop / Computer URL : http://127.0.0.1:5000")
    if local_ip != "127.0.0.1":
        print(f" * Mobile / Phone Wi-Fi  : http://{local_ip}:5000 (Open on ANY Phone or Tablet!)")
    print(" " + "-"*73)
    print(" Demo accounts are documented in README.md (create them with flask --app app init-db).")
    print("="*75 + "\n")

    def free_port(port=5000):
        """Free port 5000 if an old background python process from a previous run is holding it."""
        if os.name != "nt":
            return
        current_pid = os.getpid()
        try:
            import subprocess
            output = subprocess.check_output(["netstat", "-ano", "-p", "tcp"], text=True, errors="ignore")
            for line in output.splitlines():
                if f":{port} " in line and "LISTENING" in line:
                    parts = line.strip().split()
                    if len(parts) >= 5:
                        pid = int(parts[-1])
                        if pid > 0 and pid != current_pid:
                            try:
                                subprocess.run(f"taskkill /F /PID {pid}", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                            except Exception:
                                pass
        except Exception:
            pass

    def open_browser():
        """Wait until Flask server is actually listening, then launch default browser."""
        import time, socket
        url = "http://127.0.0.1:5000"
        for _ in range(30):
            time.sleep(0.4)
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(0.5)
                s.connect(("127.0.0.1", 5000))
                s.close()
                break
            except Exception:
                continue
        time.sleep(0.3)
        try:
            if os.name == "nt":
                os.system(f"start {url}")
            elif hasattr(os, "startfile"):
                os.startfile(url)
            else:
                import webbrowser
                webbrowser.open(url, new=2)
        except Exception:
            try:
                import webbrowser
                webbrowser.open(url, new=2)
            except Exception:
                pass

    # Free port 5000 if an old zombie process is holding it
    if os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        free_port(5000)

    # Launch browser automatically when the server is ready (VS Code, CMD, PowerShell, IDEs)
    if os.environ.get("SCOREAHEAD_BROWSER_OPENED") != "1":
        os.environ["SCOREAHEAD_BROWSER_OPENED"] = "1"
        import threading
        threading.Thread(target=open_browser, daemon=True).start()

    app.run(debug=os.environ.get("FLASK_DEBUG", "false").lower() == "true", host="0.0.0.0", port=5000)
