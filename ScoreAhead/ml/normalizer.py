"""
ml/normalizer.py

Universal feature normalization, transformation, and feature vector extraction.
Normalizes disparate grading conventions (SPI 0-10, CBSE GPA, Percentage 0-100%)
into a standardized scale (0.0 to 10.0) so a unified high-accuracy model handles
School (9th-12th) and all College/University branches seamlessly.
"""

import numpy as np
from config.scales import grade_to_point, point_to_percentage, percentage_to_point

FEATURE_NAMES = [
    "term1_score_norm",
    "term2_score_norm",
    "academic_trend",
    "attendance_avg",
    "backlogs_total",
    "subject_avg_norm",
    "study_hours",
    "assignment_rate",
    "exam_prep",
    "time_mgmt",
    "resource_usage",
    "subject_consistency",
]

def normalize_to_scale(value, scoring_system="spi"):
    """Normalizes any score to a canonical 0.0 - 10.0 scale."""
    if value is None:
        return 0.0
    val = float(value)
    if scoring_system == "percentage":
        return percentage_to_point(val, max_point=10.0)
    # Already 0-10 scale
    return max(0.0, min(10.0, val))

def denormalize_from_scale(normalized_value, scoring_system="spi"):
    """Converts a normalized 0.0 - 10.0 score back to the target scoring system."""
    val = max(0.0, min(10.0, float(normalized_value)))
    if scoring_system == "percentage":
        return round(point_to_percentage(val, max_point=10.0), 1)
    return round(val, 2)

def extract_feature_vector(record):
    """
    Extracts the 12-dimensional canonical feature vector from an AcademicRecord
    or dictionary representation.
    """
    scoring_system = getattr(record, "scoring_system", "spi")
    
    t1 = normalize_to_scale(getattr(record, "term1_score", 0.0), scoring_system)
    t2 = normalize_to_scale(getattr(record, "term2_score", 0.0), scoring_system)
    trend = round(t2 - t1, 2)
    
    att1 = float(getattr(record, "term1_attendance", 75.0) or 75.0)
    att2 = float(getattr(record, "term2_attendance", 75.0) or 75.0)
    attendance_avg = round((att1 + att2) / 2.0, 1)
    
    b1 = int(getattr(record, "term1_backlogs", 0) or 0)
    b2 = int(getattr(record, "term2_backlogs", 0) or 0)
    backlogs_total = b1 + b2
    
    # Process subjects with Credit weighting (GTU & GU Standard)
    subjects = record.get_subjects() if hasattr(record, "get_subjects") else []
    points = []
    credits_list = []
    for s in subjects:
        pts = s.get("points")
        c = float(s.get("credits", 4.0) or 4.0)
        if pts is not None:
            points.append(float(pts))
            credits_list.append(c)
        elif s.get("grade"):
            points.append(grade_to_point(s["grade"]))
            credits_list.append(c)
        elif s.get("marks") and s.get("max_marks"):
            pct = (float(s["marks"]) / float(s["max_marks"])) * 100.0
            points.append(percentage_to_point(pct))
            credits_list.append(c)

    if points:
        if sum(credits_list) > 0 and len(credits_list) == len(points):
            subject_avg = round(float(np.average(points, weights=credits_list)), 2)
        else:
            subject_avg = round(float(np.mean(points)), 2)
        # Low variance means high consistency across subjects
        subject_consistency = round(float(10.0 - min(10.0, np.std(points) * 2.0)), 2)
    else:
        subject_avg = round((t1 + t2) / 2.0, 2)
        subject_consistency = 8.0

    study_hours = int(getattr(record, "study_hours", 3) or 3)
    assignment_rate = int(getattr(record, "assignment_completion", 3) or 3)
    exam_prep = int(getattr(record, "exam_preparation", 3) or 3)
    time_mgmt = int(getattr(record, "time_management", 3) or 3)
    resource_usage = int(getattr(record, "learning_resources", 3) or 3)

    return [
        t1,
        t2,
        trend,
        attendance_avg,
        backlogs_total,
        subject_avg,
        study_hours,
        assignment_rate,
        exam_prep,
        time_mgmt,
        resource_usage,
        subject_consistency,
    ]
