"""
config/scales.py

Universal Grading Scales, Normalization Mappings, and Thresholds.
Provides bi-directional conversion between:
- GTU 10-Point Scale: AA (10), AB (9), BB (8), BC (7), CC (6), CD (5), DD (4), FF (0)
- Gujarat University (GU) CBCS 10-Point Scale: O+ (10), O (10), A+ (9), A (8), B+ (7), B (6), C (5), P (4), F (0)
- School Percentage (0 - 100%)
- CBSE Letter Grades (A1, A2, B1, B2, C1, C2, D, E)
"""

GRADE_POINTS = {
    # GTU 10-point scale
    "AA": 10.0, "AB": 9.0, "BB": 8.0, "BC": 7.0,
    "CC": 6.0, "CD": 5.0, "DD": 4.0, "FF": 0.0,
    
    # Gujarat University (GU) UGC CBCS 10-point scale
    "O+": 10.0, # Outstanding+ / Distinction (90 - 100%)
    "O": 10.0,  # Outstanding (85 - 100%)
    "A+": 9.0,  # Excellent (80 - 89%)
    "A": 8.0,   # Very Good (70 - 79%)
    "B+": 7.0,  # Good (60 - 69%)
    "B": 6.0,   # Above Average (55 - 59%)
    "C": 5.0,   # Average (50 - 54%)
    "P": 4.0,   # Pass (40 - 49%)
    "F": 0.0,   # Fail (< 40%)

    # CBSE / School Letter Grades
    "A1": 10.0, "A2": 9.0, "B1": 8.0, "B2": 7.0,
    "C1": 6.0, "C2": 5.0, "D": 4.0, "E": 0.0,

    # General Letter Grades
    "C+": 6.0, "D+": 4.5
}

# Standard grade list options for UI dropdowns
GTU_GRADE_OPTIONS = [
    {"code": "AA", "points": 10.0, "label": "Grade AA (10.0 — Outstanding)"},
    {"code": "AB", "points": 9.0, "label": "Grade AB (9.0 — Excellent)"},
    {"code": "BB", "points": 8.0, "label": "Grade BB (8.0 — Very Good)"},
    {"code": "BC", "points": 7.0, "label": "Grade BC (7.0 — Good)"},
    {"code": "CC", "points": 6.0, "label": "Grade CC (6.0 — Fair)"},
    {"code": "CD", "points": 5.0, "label": "Grade CD (5.0 — Average)"},
    {"code": "DD", "points": 4.0, "label": "Grade DD (4.0 — Pass)"},
    {"code": "FF", "points": 0.0, "label": "Grade FF (0.0 — Fail / Backlog)"}
]

GU_GRADE_OPTIONS = [
    {"code": "O+", "points": 10.0, "label": "Grade O+ (10.0 — Distinction)"},
    {"code": "O", "points": 10.0, "label": "Grade O (10.0 — Outstanding)"},
    {"code": "A+", "points": 9.0, "label": "Grade A+ (9.0 — Excellent)"},
    {"code": "A", "points": 8.0, "label": "Grade A (8.0 — Very Good)"},
    {"code": "B+", "points": 7.0, "label": "Grade B+ (7.0 — Good)"},
    {"code": "B", "points": 6.0, "label": "Grade B (6.0 — Above Avg)"},
    {"code": "C", "points": 5.0, "label": "Grade C (5.0 — Average)"},
    {"code": "P", "points": 4.0, "label": "Grade P (4.0 — Pass)"},
    {"code": "F", "points": 0.0, "label": "Grade F (0.0 — Fail / Backlog)"}
]

CBSE_GRADE_OPTIONS = [
    {"code": "A1", "points": 10.0, "label": "Grade A1 (10.0 — Top 1/8th)"},
    {"code": "A2", "points": 9.0, "label": "Grade A2 (9.0 — Next 1/8th)"},
    {"code": "B1", "points": 8.0, "label": "Grade B1 (8.0 — Next 1/8th)"},
    {"code": "B2", "points": 7.0, "label": "Grade B2 (7.0 — Next 1/8th)"},
    {"code": "C1", "points": 6.0, "label": "Grade C1 (6.0 — Next 1/8th)"},
    {"code": "C2", "points": 5.0, "label": "Grade C2 (5.0 — Next 1/8th)"},
    {"code": "D", "points": 4.0, "label": "Grade D (4.0 — Passing)"},
    {"code": "E", "points": 0.0, "label": "Grade E (0.0 — Fail / Repeat)"}
]

STANDARD_GRADE_OPTIONS = ["AA", "AB", "BB", "BC", "CC", "CD", "DD", "FF"]

UNIVERSITIES = [
    {
        "id": "gtu",
        "name": "Gujarat Technological University (GTU)",
        "short_name": "GTU",
        "badge": "GTU 10-Point Scale (AA, AB, BB, BC, CC, CD, DD, FF)",
        "grading_system": "gtu",
        "score_label": "GTU SPI / CPI (0 - 10)",
        "grade_options": GTU_GRADE_OPTIONS
    },
    {
        "id": "gu",
        "name": "Gujarat University (GU)",
        "short_name": "GU",
        "badge": "GU CBCS 10-Point Scale (O+, O, A+, A, B+, B, C, P, F)",
        "grading_system": "gu",
        "score_label": "GU SGPA / CGPA (0 - 10)",
        "grade_options": GU_GRADE_OPTIONS
    },
    {
        "id": "other",
        "name": "Other University / Autonomous Institute",
        "short_name": "Other University",
        "badge": "UGC 10-Point / Percentage System",
        "grading_system": "other",
        "score_label": "Score / GPA (0 - 10)",
        "grade_options": GU_GRADE_OPTIONS
    }
]

def grade_to_point(grade):
    if not grade:
        return 0.0
    return GRADE_POINTS.get(str(grade).strip().upper(), 0.0)

def point_to_percentage(point, max_point=10.0):
    """GTU / UGC formula: Percentage = (CPI/SPI - 0.5) * 10 or linear scaling."""
    if point <= 0:
        return 0.0
    return min(100.0, max(0.0, round((point / max_point) * 100.0, 1)))

def percentage_to_point(percentage, max_point=10.0):
    if percentage <= 0:
        return 0.0
    return min(max_point, max(0.0, round((percentage / 100.0) * max_point, 2)))

def get_performance_tier(score, scoring_system="spi"):
    """
    Returns (Category, Badge Class, Description).
    score: float
    scoring_system: "spi" (0-10) or "percentage" (0-100)
    """
    if scoring_system == "percentage":
        if score >= 85.0:
            return "Outstanding (Distinction)", "badge-excellent", "Top-tier mastery with academic distinction."
        elif score >= 70.0:
            return "Proficient (First Class)", "badge-good", "Strong comprehension and steady academic command."
        elif score >= 50.0:
            return "Average (Second Class)", "badge-average", "Satisfactory grasp with room for strategic improvement."
        else:
            return "At Academic Risk", "badge-risk", "Requires immediate remedial attention to avoid failure."
    else:
        # SPI / SGPA 0 - 10
        if score >= 8.5:
            return "Outstanding (Distinction)", "badge-excellent", "Exceptional academic performance and deep subject mastery."
        elif score >= 7.0:
            return "Proficient (First Class)", "badge-good", "Consistent quality performance with solid fundamentals."
        elif score >= 5.5:
            return "Average (Satisfactory)", "badge-average", "Moderate performance with clear scope for optimization."
        else:
            return "At Academic Risk", "badge-risk", "Critical intervention required; high backlog vulnerability."

def get_risk_assessment(term1_score, term2_score, attendance, backlogs, scoring_system="spi"):
    """
    Evaluates multi-factor risk: Low, Medium, High.
    """
    avg_score = (term1_score + term2_score) / 2.0
    trend = term2_score - term1_score

    if scoring_system == "percentage":
        score_low_threshold = 50.0
        score_med_threshold = 65.0
        trend_declining = trend < -4.0
    else:
        score_low_threshold = 5.5
        score_med_threshold = 7.0
        trend_declining = trend < -0.4

    risk_flags = 0
    reasons = []

    if avg_score < score_low_threshold:
        risk_flags += 2
        reasons.append("Low overall academic score baseline")
    elif avg_score < score_med_threshold:
        risk_flags += 1

    if attendance < 60.0:
        risk_flags += 2
        reasons.append("Severe attendance deficiency (< 60%)")
    elif attendance < 75.0:
        risk_flags += 1
        reasons.append("Attendance below recommended 75% threshold")

    if backlogs >= 2:
        risk_flags += 2
        reasons.append(f"Multiple pending backlogs/deficiencies ({backlogs})")
    elif backlogs == 1:
        risk_flags += 1
        reasons.append("One active subject backlog")

    if trend_declining:
        risk_flags += 1
        reasons.append("Declining semester-over-semester momentum")

    if risk_flags >= 3:
        return "High Risk", "risk-high", reasons
    elif risk_flags >= 1:
        return "Medium Risk", "risk-medium", reasons
    else:
        return "Low Risk", "risk-low", ["Strong fundamentals and consistent academic engagement."]
