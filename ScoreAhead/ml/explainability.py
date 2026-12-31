"""
ml/explainability.py

Explainable AI (XAI) and Strategic Educational Prescriptions.
Provides:
- Transparent Attribution: Identifies specific positive vs. attention factors from student's data
- Priority-Ranked SMART Recommendations (High / Medium / Low urgency)
- Subject-wise strength classification (Mastery / Steady / Needs Focus)
"""

from config.scales import grade_to_point, percentage_to_point

def generate_attributions(record, prediction_res):
    """
    Returns (positive_factors, attention_factors) based on the student's actual metrics.
    """
    positive = []
    attention = []

    scoring = getattr(record, "scoring_system", "spi")
    t1 = float(getattr(record, "term1_score", 0.0) or 0.0)
    t2 = float(getattr(record, "term2_score", 0.0) or 0.0)
    trend = t2 - t1

    att1 = float(getattr(record, "term1_attendance", 75.0) or 75.0)
    att2 = float(getattr(record, "term2_attendance", 75.0) or 75.0)
    att_avg = (att1 + att2) / 2.0

    b1 = int(getattr(record, "term1_backlogs", 0) or 0)
    b2 = int(getattr(record, "term2_backlogs", 0) or 0)
    backlogs = b1 + b2

    study_hours = int(getattr(record, "study_hours", 3) or 3)
    assignment_rate = int(getattr(record, "assignment_completion", 3) or 3)
    exam_prep = int(getattr(record, "exam_preparation", 3) or 3)
    time_mgmt = int(getattr(record, "time_management", 3) or 3)

    # 1. Academic Trajectory
    unit = "%" if scoring == "percentage" else " SPI"
    if trend >= (2.0 if scoring == "percentage" else 0.25):
        positive.append({
            "category": "Momentum",
            "title": f"Positive Academic Trajectory (+{round(trend, 2)}{unit})",
            "detail": f"Performance improved between {record.term1_name} and {record.term2_name}, demonstrating accelerating mastery.",
            "impact": "High Positive"
        })
    elif trend <= -(2.0 if scoring == "percentage" else 0.25):
        attention.append({
            "category": "Momentum",
            "title": f"Score Decline Recorded ({round(trend, 2)}{unit})",
            "detail": "Downward variance between recent terms indicates study fatigue or increased subject difficulty.",
            "impact": "High Negative"
        })

    # 2. Attendance
    if att_avg >= 85.0:
        positive.append({
            "category": "Engagement",
            "title": f"Outstanding Attendance ({round(att_avg, 1)}%)",
            "detail": "Consistent classroom participation strongly correlates with higher exam retention and internal marks.",
            "impact": "Moderate Positive"
        })
    elif att_avg < 75.0:
        attention.append({
            "category": "Engagement",
            "title": f"Attendance Below Regulatory Threshold ({round(att_avg, 1)}%)",
            "detail": "Attendance below 75% places internal assessment marks at risk and limits concept absorption.",
            "impact": "Severe Negative" if att_avg < 60.0 else "Moderate Negative"
        })

    # 3. Backlogs / Deficiencies
    if backlogs == 0:
        positive.append({
            "category": "Academic Health",
            "title": "Clean Academic Slate (0 Backlogs)",
            "detail": "No pending deficiencies or repeat exams allows 100% bandwidth for upcoming curriculum.",
            "impact": "High Positive"
        })
    else:
        attention.append({
            "category": "Academic Health",
            "title": f"Active Subject Backlogs ({backlogs} Pending)",
            "detail": "Diverting exam preparation time toward clearing uncleared subjects imposes academic drag.",
            "impact": "Severe Negative"
        })

    # 4. Learning Habits
    if study_hours >= 4:
        positive.append({
            "category": "Habits",
            "title": "High Self-Study Dedication",
            "detail": "Investing 3+ hours daily in focused self-study creates deep concept reinforcement.",
            "impact": "Moderate Positive"
        })
    elif study_hours <= 1:
        attention.append({
            "category": "Habits",
            "title": "Sub-Optimal Daily Study Allocation",
            "detail": "Less than 1 hour per day of independent revision leaves core topics vulnerable during exams.",
            "impact": "Moderate Negative"
        })

    if exam_prep >= 3:
        positive.append({
            "category": "Strategy",
            "title": "Proactive Exam Preparation Lead Time",
            "detail": "Beginning revision weeks in advance significantly reduces cognitive stress and memory decay.",
            "impact": "Moderate Positive"
        })
    elif exam_prep == 1:
        attention.append({
            "category": "Strategy",
            "title": "Last-Minute Cramming Habit",
            "detail": "Relying on night-before exam prep limits recall of multi-step problem solving.",
            "impact": "High Negative"
        })

    if assignment_rate >= 4:
        positive.append({
            "category": "Consistency",
            "title": "Flawless Assignment Submission",
            "detail": "Consistently completing assignments reinforces analytical ability and secures top continuous evaluation marks.",
            "impact": "Moderate Positive"
        })

    # 5. Situational Context & Life Events Recognition
    circ = prediction_res.get("circumstance_analysis", {}) if prediction_res else {}
    if circ and circ.get("has_circumstances"):
        for cat in circ.get("detected_categories", []):
            if cat.get("delta_spi", 0) > 0:
                positive.append({
                    "category": "Situational Context",
                    "title": f"NLP Recognized: {cat['label']}",
                    "detail": cat["narrative"],
                    "impact": f"Calibrated {circ.get('delta_display', '+0.30')}"
                })
            elif cat.get("delta_spi", 0) < 0:
                attention.append({
                    "category": "Situational Context",
                    "title": f"Workload Factor: {cat['label']}",
                    "detail": cat["narrative"],
                    "impact": f"Calibrated {circ.get('delta_display', '-0.10')}"
                })

    # 5. Subject Exam Status: Re-check, Re-assessment & Remedial Checks
    subs = getattr(record, "get_subjects", lambda: [])()
    recheck_subs = [s.get("name") for s in subs if s.get("status") in ("recheck_applied", "reassess_applied")]
    remedial_cleared_subs = [s.get("name") for s in subs if s.get("status") == "remedial_cleared"]
    remedial_pending_subs = [s.get("name") for s in subs if s.get("status") == "remedial_pending"]

    if recheck_subs:
        positive.append({
            "category": "Exam Evaluation",
            "title": f"Re-assessment / Re-check Pending ({len(recheck_subs)} Subject(s))",
            "detail": f"Official appeal submitted for {', '.join(recheck_subs[:2])}. Potential upward grade calibration recognized.",
            "impact": "Positive Upside"
        })
    if remedial_cleared_subs:
        positive.append({
            "category": "Academic Recovery",
            "title": f"Remedial / ATKT Clearance ({len(remedial_cleared_subs)} Cleared)",
            "detail": f"Successfully cleared backlogs in {', '.join(remedial_cleared_subs[:2])}. Upward resilience demonstrated.",
            "impact": "High Positive"
        })
    if remedial_pending_subs:
        attention.append({
            "category": "Remedial Alert",
            "title": f"Remedial / Repeat Exam Due ({len(remedial_pending_subs)} Subject(s))",
            "detail": f"Targeted exam preparation required for: {', '.join(remedial_pending_subs[:2])} before next university exam cycle.",
            "impact": "High Priority"
        })

    return positive, attention

def generate_smart_recommendations(record, prediction_res):
    """
    Builds concrete, prioritized SMART recommendations tailored to the student.
    """
    recs = []
    att1 = float(getattr(record, "term1_attendance", 75.0) or 75.0)
    att2 = float(getattr(record, "term2_attendance", 75.0) or 75.0)
    att_avg = (att1 + att2) / 2.0
    backlogs = int(getattr(record, "term1_backlogs", 0) or 0) + int(getattr(record, "term2_backlogs", 0) or 0)
    study_hours = int(getattr(record, "study_hours", 3) or 3)
    exam_prep = int(getattr(record, "exam_preparation", 3) or 3)
    time_mgmt = int(getattr(record, "time_management", 3) or 3)

    # High Priority: Backlogs
    if backlogs > 0:
        recs.append({
            "priority": "High",
            "badge_class": "badge-danger",
            "title": "Dedicated Backlog Clearance Sprint",
            "action": f"Allocate 45 minutes daily to previous semester syllabus and solve the past 3 years' university question papers for your {backlogs} pending backlog(s).",
            "timeframe": "First 4 weeks of the term",
            "kpi": f"Clear all {backlogs} backlogs in the upcoming remedial cycle."
        })

    # High/Medium Priority: Attendance
    if att_avg < 75.0:
        recs.append({
            "priority": "High" if att_avg < 65.0 else "Medium",
            "badge_class": "badge-danger" if att_avg < 65.0 else "badge-warning",
            "title": "Targeted Classroom Engagement Boost",
            "action": "Maintain an uninterrupted 85%+ attendance streak for the next 30 class days to pull your aggregate attendance above the university clearance threshold.",
            "timeframe": "Immediate 30-day monitoring window",
            "kpi": "Reach >= 80% aggregate attendance."
        })

    # Exam Preparation
    if exam_prep <= 2:
        recs.append({
            "priority": "High",
            "badge_class": "badge-danger",
            "title": "Shift from Cramming to Staggered Revision",
            "action": "Implement active recall with spaced repetition starting at least 3 weeks prior to midterm assessments rather than overnight cramming.",
            "timeframe": "Begin 21 days before exams",
            "kpi": "Complete 100% syllabus self-testing before exam week."
        })

    # Time Management & Study Blocks
    if study_hours <= 2 or time_mgmt <= 2:
        recs.append({
            "priority": "Medium",
            "badge_class": "badge-warning",
            "title": "Structured 90-Minute Daily Deep Work Blocks",
            "action": "Schedule dedicated 90-minute distraction-free study blocks every evening with phone notifications silenced to consolidate lecture concepts.",
            "timeframe": "Daily habit tracking",
            "kpi": "Log at least 5 deep-work sessions per week."
        })

    # Resource Diversification
    recs.append({
        "priority": "Low",
        "badge_class": "badge-info",
        "title": "Leverage Applied & Practical Learning Resources",
        "action": "Complement theoretical lecture notes with university repository question banks, lab simulations, and video walkthroughs of complex proofs/algorithms.",
        "timeframe": "Weekly topic reviews",
        "kpi": "Solve 2 applied mock problems per core subject every weekend."
    })

    # Situational Context SMART Recommendations
    circ = prediction_res.get("circumstance_analysis", {}) if prediction_res else {}
    if circ and circ.get("has_circumstances"):
        for cat in circ.get("detected_categories", []):
            cid = cat.get("id")
            if cid == "medical_disruption":
                recs.insert(0, {
                    "priority": "High",
                    "badge_class": "badge-primary",
                    "title": "Medical Rebound & Continuous Assessment Reconciliation",
                    "action": "Submit medical documentation to course coordinators to schedule any missed laboratory practicals or internal assessment re-tests.",
                    "timeframe": "First 10 days of semester",
                    "kpi": "Reconcile 100% of missed internal continuous evaluation credits."
                })
            elif cid == "internship_work":
                recs.append({
                    "priority": "Medium",
                    "badge_class": "badge-info",
                    "title": "Work-Study Synchronization Schedule",
                    "action": "Ring-fence 8 weekend hours for core academic theory revision so heavy project deliverables do not compromise university examinations.",
                    "timeframe": "Ongoing weekly rhythm",
                    "kpi": "Zero backlog risk while maintaining industry internship performance."
                })
            elif cid == "academic_intervention":
                recs.append({
                    "priority": "Medium",
                    "badge_class": "badge-success",
                    "title": "Consolidate Coaching Gains with Timed Mock Tests",
                    "action": "Pair supplemental tutoring with weekly past-year question paper solving under timed conditions to secure distinction honors.",
                    "timeframe": "Bi-weekly milestone",
                    "kpi": "Achieve >= 85% in timed practice test series."
                })

    return recs

def categorize_subject_performance(subjects, scoring_system="spi"):
    """
    Classifies a list of subjects into: Strong, Steady, Needs Attention.
    """
    strong = []
    steady = []
    weak = []

    for s in subjects:
        name = s.get("name", "Unknown Subject")
        grade = s.get("grade", "")
        pts = float(s.get("points", 0.0) or 0.0)
        
        status = s.get("status", "regular")
        status_suffix = ""
        if status == "recheck_applied":
            status_suffix = " • Re-check Pending"
        elif status == "reassess_applied":
            status_suffix = " • Re-assessment Pending"
        elif status == "remedial_cleared":
            status_suffix = " • Remedial Passed"
        elif status == "remedial_pending":
            status_suffix = " • Remedial Due"

        if status == "remedial_pending" or grade in ["FF", "F"]:
            disp = f"Grade {grade} ({pts} pts){status_suffix}" if scoring_system != "percentage" else f"{s.get('marks', 0)}%{status_suffix}"
            weak.append({"name": name, "display": disp, "badge": "badge-danger"})
            continue

        if scoring_system == "percentage":
            marks = float(s.get("marks", 0.0) or 0.0)
            max_m = float(s.get("max_marks", 100.0) or 100.0)
            pct = (marks / max_m) * 100.0 if max_m > 0 else 0.0
            
            if pct >= 75.0 or grade in ["AA", "AB", "A1", "A2", "A+", "A"]:
                strong.append({"name": name, "display": f"{round(pct, 1)}% ({grade}){status_suffix}" if grade else f"{round(pct, 1)}%{status_suffix}", "badge": "badge-success"})
            elif pct >= 50.0 or grade in ["BB", "BC", "B1", "B2", "B+", "B"]:
                steady.append({"name": name, "display": f"{round(pct, 1)}% ({grade}){status_suffix}" if grade else f"{round(pct, 1)}%{status_suffix}", "badge": "badge-primary"})
            else:
                weak.append({"name": name, "display": f"{round(pct, 1)}% ({grade}){status_suffix}" if grade else f"{round(pct, 1)}%{status_suffix}", "badge": "badge-danger"})
        else:
            if pts >= 8.0 or grade in ["AA", "AB", "A1", "A2", "A+", "A"]:
                strong.append({"name": name, "display": f"Grade {grade} ({pts} pts){status_suffix}", "badge": "badge-success"})
            elif pts >= 6.0 or grade in ["BB", "BC", "B1", "B2", "B+", "B"]:
                steady.append({"name": name, "display": f"Grade {grade} ({pts} pts){status_suffix}", "badge": "badge-primary"})
            else:
                weak.append({"name": name, "display": f"Grade {grade} ({pts} pts){status_suffix}", "badge": "badge-danger"})

    return {"strong": strong, "steady": steady, "weak": weak}
