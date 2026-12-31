"""
models/database.py

Unified SQLAlchemy Data Models supporting:
- Multi-tier student & admin user authentication
- Dynamic Academic Profiles (School 9th-12th & All College Degrees)
- Rich Subject Grading & Behavioural Metric Store
- High-Accuracy Machine Learning Predictions with Confidence Intervals
- Multi-Discipline Historical Benchmarking & Algorithm Leaderboards
"""

import json
from datetime import datetime, timezone
from flask_sqlalchemy import SQLAlchemy

def utc_now():
    return datetime.now(timezone.utc)

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(150), nullable=False)
    enrollment_no = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(150), nullable=True)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default="student")  # 'student' or 'admin'
    
    # Dynamic Education Details
    university = db.Column(db.String(80), default="gtu")  # 'gtu', 'gu', 'other'
    education_level = db.Column(db.String(50), default="college_ug")  # 'school', 'college_ug', 'college_pg'
    course_id = db.Column(db.String(80), nullable=True)
    course_name = db.Column(db.String(150), nullable=True)
    stream_name = db.Column(db.String(150), nullable=True)
    medium_of_study = db.Column(db.String(30), default="english")  # 'english' or 'gujarati'
    
    created_at = db.Column(db.DateTime, default=utc_now)
    
    academic_records = db.relationship("AcademicRecord", backref="user", cascade="all, delete-orphan", lazy=True)
    predictions = db.relationship("Prediction", backref="user", cascade="all, delete-orphan", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "full_name": self.full_name,
            "enrollment_no": self.enrollment_no,
            "role": self.role,
            "university": self.university,
            "education_level": self.education_level,
            "medium_of_study": self.medium_of_study,
            "course_name": self.course_name,
            "stream_name": self.stream_name,
        }


class AcademicRecord(db.Model):
    __tablename__ = "academic_records"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    university = db.Column(db.String(80), default="gtu")  # 'gtu', 'gu', 'other'
    education_level = db.Column(db.String(50), nullable=False)
    course_id = db.Column(db.String(80), nullable=False)
    course_name = db.Column(db.String(150), nullable=False)
    stream_name = db.Column(db.String(150), nullable=True)
    medium_of_study = db.Column(db.String(30), default="english")  # 'english' or 'gujarati'
    scoring_system = db.Column(db.String(30), default="spi")  # 'spi' (0-10) or 'percentage' (0-100)

    # Term 1 Data
    term1_name = db.Column(db.String(100), default="Term 1")
    term1_score = db.Column(db.Float, nullable=False, default=0.0)
    term1_cpi = db.Column(db.Float, nullable=True)
    term1_attendance = db.Column(db.Float, nullable=False, default=80.0)
    term1_backlogs = db.Column(db.Integer, nullable=False, default=0)

    # Term 2 Data
    term2_name = db.Column(db.String(100), default="Term 2")
    term2_score = db.Column(db.Float, nullable=False, default=0.0)
    term2_cpi = db.Column(db.Float, nullable=True)
    term2_attendance = db.Column(db.Float, nullable=False, default=80.0)
    term2_backlogs = db.Column(db.Integer, nullable=False, default=0)

    # Dynamic Subjects JSON list: [{"name": "Maths", "term": 1, "grade": "AA", "points": 10}]
    subjects_json = db.Column(db.Text, default="[]")

    # Learning Behaviours & Study Patterns (1 to 5 scale or 1 to 4)
    study_hours = db.Column(db.Integer, default=3)
    assignment_completion = db.Column(db.Integer, default=3)
    exam_preparation = db.Column(db.Integer, default=3)
    time_management = db.Column(db.Integer, default=3)
    learning_resources = db.Column(db.Integer, default=3)
    academic_goal = db.Column(db.String(100), default="first_class")

    # Qualitative Circumstances & Life Events
    semester_comments = db.Column(db.Text, nullable=True, default="")
    circumstance_tags_json = db.Column(db.Text, nullable=True, default="[]")

    # Optional self-assumed/probable result for the selected current semester.
    probable_current_semester = db.Column(db.Integer, nullable=True)
    probable_current_score = db.Column(db.Float, nullable=True)

    is_completed = db.Column(db.Boolean, default=False)
    updated_at = db.Column(db.DateTime, default=utc_now)

    def get_subjects(self):
        try:
            return json.loads(self.subjects_json) if self.subjects_json else []
        except Exception:
            return []

    def get_circumstance_tags(self):
        try:
            return json.loads(self.circumstance_tags_json) if self.circumstance_tags_json else []
        except Exception:
            return []

    def calculate_cpi_or_mean(self):
        subs = self.get_subjects()
        if not subs:
            return round((self.term1_score + self.term2_score) / 2.0, 2)
        total_pts = 0.0
        total_cr = 0.0
        marks_list = []
        for s in subs:
            cr = float(s.get("credits", 4.0) or 4.0)
            pt = s.get("points")
            if pt is not None:
                total_pts += (float(pt) * cr)
                total_cr += cr
            elif s.get("marks") is not None:
                marks_list.append(float(s["marks"]))
        if total_cr > 0:
            return round(total_pts / total_cr, 2)
        if marks_list:
            return round(sum(marks_list) / len(marks_list), 2)
        return round((self.term1_score + self.term2_score) / 2.0, 2)


class TermMark(db.Model):
    """One saved school term or college semester, used to build model records."""
    __tablename__ = "term_marks"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)
    level = db.Column(db.String(30), nullable=False)
    course_id = db.Column(db.String(80), nullable=True)
    standard_or_semester = db.Column(db.String(30), nullable=False)
    subjects_json = db.Column(db.Text, nullable=False, default="[]")
    score = db.Column(db.Float, nullable=False)
    attendance = db.Column(db.Float, nullable=False, default=85.0)
    backlogs = db.Column(db.Integer, nullable=False, default=0)
    updated_at = db.Column(db.DateTime, default=utc_now, onupdate=utc_now)


class Prediction(db.Model):
    __tablename__ = "predictions"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    academic_record_id = db.Column(db.Integer, db.ForeignKey("academic_records.id"), nullable=True)

    predicted_score = db.Column(db.Float, nullable=False)
    confidence_lower = db.Column(db.Float, nullable=False)
    confidence_upper = db.Column(db.Float, nullable=False)
    score_unit = db.Column(db.String(20), default="SPI")
    scoring_system = db.Column(db.String(30), default="spi")
    target_term_name = db.Column(db.String(150), default="Upcoming Semester / Final Exam")

    performance_tier = db.Column(db.String(60), nullable=False)
    risk_level = db.Column(db.String(30), nullable=False)  # 'Low Risk', 'Medium Risk', 'High Risk'
    trend_label = db.Column(db.String(30), nullable=False)  # 'Improving', 'Stable', 'Declining'

    positive_factors_json = db.Column(db.Text, default="[]")
    attention_factors_json = db.Column(db.Text, default="[]")
    recommendations_json = db.Column(db.Text, default="[]")

    # NLP Situational Context Recognition & Calibration
    circumstance_analysis_json = db.Column(db.Text, nullable=True, default="{}")
    circumstance_impact_score = db.Column(db.Float, nullable=True, default=0.0)
    circumstance_summary = db.Column(db.String(255), nullable=True, default="")

    actual_score = db.Column(db.Float, nullable=True)
    created_at = db.Column(db.DateTime, default=utc_now)

    def get_positive_factors(self):
        try:
            return json.loads(self.positive_factors_json) if self.positive_factors_json else []
        except Exception:
            return []

    def get_attention_factors(self):
        try:
            return json.loads(self.attention_factors_json) if self.attention_factors_json else []
        except Exception:
            return []

    def get_recommendations(self):
        try:
            return json.loads(self.recommendations_json) if self.recommendations_json else []
        except Exception:
            return []

    def get_circumstance_analysis(self):
        try:
            return json.loads(self.circumstance_analysis_json) if self.circumstance_analysis_json else {}
        except Exception:
            return {}


class HistoricalRecord(db.Model):
    """Universal multi-course historical dataset records used for model training."""
    __tablename__ = "historical_records"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(50))
    education_level = db.Column(db.String(50))
    course_id = db.Column(db.String(80))
    scoring_system = db.Column(db.String(30), default="spi")

    term1_norm = db.Column(db.Float, nullable=False)  # Normalized 0.0 - 10.0
    term2_norm = db.Column(db.Float, nullable=False)
    attendance_avg = db.Column(db.Float, nullable=False)  # 0 - 100%
    backlogs_total = db.Column(db.Integer, nullable=False)
    study_hours = db.Column(db.Integer, nullable=False)
    assignment_rate = db.Column(db.Integer, nullable=False)
    exam_prep = db.Column(db.Integer, nullable=False)
    time_mgmt = db.Column(db.Integer, nullable=False)
    resource_usage = db.Column(db.Integer, nullable=False)
    
    target_norm = db.Column(db.Float, nullable=False)  # Target actual score (0.0 - 10.0)
    uploaded_at = db.Column(db.DateTime, default=utc_now)


class ModelBenchmark(db.Model):
    """Tracks accuracy metrics across ML algorithms."""
    __tablename__ = "model_benchmarks"

    id = db.Column(db.Integer, primary_key=True)
    algorithm_name = db.Column(db.String(100), nullable=False)
    mae = db.Column(db.Float, nullable=False)
    rmse = db.Column(db.Float, nullable=False)
    r2_score = db.Column(db.Float, nullable=False)
    is_best = db.Column(db.Boolean, default=False)
    sample_size = db.Column(db.Integer, default=0)
    trained_at = db.Column(db.DateTime, default=utc_now)
