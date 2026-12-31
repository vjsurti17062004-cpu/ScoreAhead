"""
ml/circumstance_analyzer.py

Natural Language & Qualitative Situational Context Analyzer for EduPredict Universal.
Analyzes student-reported semester circumstances, events, and qualitative notes:
- Medical / Health disruptions (acute illness vs chronic recovery)
- Professional / Internship commitments (practical growth vs time conflict)
- Competitions, Hackathons & Extracurricular leadership
- Academic interventions (coaching, tutoring, peer study, study habit reset)
- Personal / Family hardships & mental health stress
- Learning environment & relocation enhancements

Delivers:
- Categorized situational tags
- Quantitative accuracy calibration delta (Delta SPI or Delta Percentage)
- Adjusted confidence metric
- Transparent explanatory attribution for student & faculty
"""

import re
import json

# Pre-defined known categories and their keyword dictionaries
CATEGORY_RULES = {
    "medical_disruption": {
        "label": "Medical / Health Disruption",
        "icon": "bi-hospital",
        "badge": "badge-medical",
        "keywords": [
            "sick", "illness", "fever", "dengue", "malaria", "typhoid", "covid", "viral",
            "hospital", "hospitalized", "hospitalisation", "surgery", "accident", "fracture",
            "medical", "health", "doctor", "prescribed", "bed rest", "infection", "jaundice",
            "operation", "clinic", "treatment"
        ],
        "recovery_keywords": [
            "recovered", "recovering", "better now", "healthy", "healed", "fine now", "resumed",
            "back on track", "fully well", "overcome", "normal now"
        ],
        "base_impact_spi": 0.35,     # Event-driven rebound credit (reverses false downward spiral)
        "base_impact_pct": 3.5,
        "default_type": "event_rebound"
    },
    "internship_work": {
        "label": "Internship & Technical Employment",
        "icon": "bi-briefcase-fill",
        "badge": "badge-internship",
        "keywords": [
            "internship", "intern", "part-time", "job", "work", "working", "freelance",
            "startup", "company", "industry", "stipend", "remote work", "client project",
            "developer role", "trainee"
        ],
        "positive_signals": [
            "gained experience", "practical skills", "coding", "hands-on", "industry project",
            "manage time", "learned a lot", "deployed"
        ],
        "stress_signals": [
            "tired", "exhausted", "late night", "time shortage", "could not attend", "hectic",
            "heavy workload", "no time", "missed lectures"
        ],
        "base_impact_spi": 0.15,
        "base_impact_pct": 1.5,
        "default_type": "practical_enrichment"
    },
    "competition_leadership": {
        "label": "Hackathons, Competitions & Leadership",
        "icon": "bi-trophy-fill",
        "badge": "badge-competition",
        "keywords": [
            "hackathon", "competition", "contest", "sports", "cricket", "football", "badminton",
            "tournament", "cultural", "fest", "college fest", "club", "president", "lead",
            "captain", "won", "winner", "runner up", "finalist", "organized", "conference"
        ],
        "base_impact_spi": 0.20,
        "base_impact_pct": 2.0,
        "default_type": "practical_enrichment"
    },
    "academic_intervention": {
        "label": "Supplemental Coaching & Study Revision",
        "icon": "bi-mortarboard-fill",
        "badge": "badge-academic",
        "keywords": [
            "coaching", "tutor", "tutoring", "classes", "tuition", "mentor", "mentorship",
            "youtube", "online course", "coursera", "udemy", "nptel", "library",
            "revision", "daily study", "test series", "group study", "previous year papers",
            "notes", "solved papers", "extra classes", "doubt solving"
        ],
        "base_impact_spi": 0.30,
        "base_impact_pct": 3.0,
        "default_type": "positive_intervention"
    },
    "personal_hardship": {
        "label": "Personal / Family Hardship & Stress",
        "icon": "bi-heart-pulse-fill",
        "badge": "badge-hardship",
        "keywords": [
            "family", "bereavement", "loss", "death", "financial", "crisis", "emergency",
            "travel", "relocation", "anxiety", "depression", "mental health", "stress",
            "burnout", "panic", "headache", "distraction", "struggled mentally"
        ],
        "base_impact_spi": 0.20,     # Mitigating contextual allowance
        "base_impact_pct": 2.0,
        "default_type": "mitigating_circumstance"
    },
    "environment_enhancement": {
        "label": "Study Environment & Routine Optimization",
        "icon": "bi-house-check-fill",
        "badge": "badge-environment",
        "keywords": [
            "hostel", "room", "flat", "shifted", "moved", "quiet", "routine", "timetable",
            "sleep schedule", "study table", "peer group", "roommate", "focus"
        ],
        "base_impact_spi": 0.25,
        "base_impact_pct": 2.5,
        "default_type": "positive_intervention"
    },
    "recheck_reassessment": {
        "label": "Re-checking / Re-assessment Appeal",
        "icon": "bi-patch-check-fill",
        "badge": "badge-academic",
        "keywords": [
            "recheck", "rechecking", "reassessment", "re-assessment", "reevaluation",
            "paper seeing", "re-check", "inspection", "applied for recheck", "paper recheck",
            "reassessment applied", "recheck applied", "recheck result"
        ],
        "base_impact_spi": 0.20,
        "base_impact_pct": 2.0,
        "default_type": "grade_appeal_upside"
    },
    "remedial_recovery": {
        "label": "Remedial & Backlog Academic Recovery",
        "icon": "bi-arrow-up-circle-fill",
        "badge": "badge-academic",
        "keywords": [
            "remedial", "atkt", "repeat exam", "cleared backlog", "remedial pass", "atkt cleared",
            "backlog cleared", "remedial attempt", "passed in remedial", "cleared in remedial"
        ],
        "base_impact_spi": 0.25,
        "base_impact_pct": 2.5,
        "default_type": "rebound_recovery"
    }
}


def analyze_semester_circumstances(comments_text="", selected_tags=None, scoring_system="spi"):
    """
    Parses qualitative comments and tags, recognizes key academic influences,
    and calculates a calibrated accuracy delta.
    
    Returns a dictionary containing:
    - has_circumstances: bool
    - detected_categories: list of dicts with category details
    - overall_sentiment: string
    - impact_direction: string
    - delta_score: float (calibrated adjustment to add to normalized predicted score)
    - explanation: string
    - faculty_audit_note: string
    """
    if selected_tags is None:
        selected_tags = []
        
    text = (comments_text or "").strip()
    text_lower = text.lower()
    
    has_input = bool(text or selected_tags)
    if not has_input:
        return {
            "has_circumstances": False,
            "raw_text": "",
            "selected_tags": [],
            "detected_categories": [],
            "overall_sentiment": "neutral",
            "impact_direction": "Standard Baseline",
            "delta_score": 0.0,
            "delta_display": "+0.00",
            "confidence_adjustment": 0.0,
            "explanation": "No specific external life events or disruptions reported. Baseline regression model applied standard cohort trajectory.",
            "faculty_audit_note": "Normal academic record without noted external disruptions."
        }

    detected = []
    total_delta_spi = 0.0
    total_delta_pct = 0.0
    
    # 1. Match from selected tags directly
    tag_mapping = {
        "medical": "medical_disruption",
        "health": "medical_disruption",
        "internship": "internship_work",
        "job": "internship_work",
        "hackathon": "competition_leadership",
        "sports": "competition_leadership",
        "coaching": "academic_intervention",
        "tutoring": "academic_intervention",
        "hardship": "personal_hardship",
        "family": "personal_hardship",
        "stress": "personal_hardship",
        "environment": "environment_enhancement",
        "hostel": "environment_enhancement"
    }
    
    matched_cat_ids = set()
    
    for tag in selected_tags:
        tag_l = tag.lower()
        for key, cat_id in tag_mapping.items():
            if key in tag_l:
                matched_cat_ids.add(cat_id)

    # 2. Match from text keywords via Regex
    for cat_id, cat_info in CATEGORY_RULES.items():
        kw_hits = [kw for kw in cat_info["keywords"] if re.search(r'\b' + re.escape(kw) + r'\b', text_lower)]
        if kw_hits:
            matched_cat_ids.add(cat_id)

    # 3. Process matches and calculate contextual calibration
    rebound_detected = False
    intervention_detected = False
    workload_friction_detected = False
    
    for cat_id in matched_cat_ids:
        cat_info = CATEGORY_RULES[cat_id]
        
        # Check sub-signals for medical recovery
        is_recovered = False
        if cat_id == "medical_disruption":
            rec_hits = [kw for kw in cat_info["recovery_keywords"] if kw in text_lower]
            if rec_hits or "recover" in text_lower or "better" in text_lower:
                is_recovered = True
                rebound_detected = True
        
        # Check sub-signals for internship stress vs enrichment
        has_stress = False
        if cat_id == "internship_work":
            stress_hits = [kw for kw in cat_info["stress_signals"] if kw in text_lower]
            if stress_hits:
                has_stress = True
                workload_friction_detected = True
        
        # Determine category delta
        if cat_id == "medical_disruption":
            # If student experienced medical issue but has recovered, this is an acute event:
            # Rebound adjustment restores predicted potential that was artificially suppressed by sick days.
            delta_s = 0.40 if is_recovered else 0.25
            delta_p = 4.0 if is_recovered else 2.5
            narrative = "Acute medical disruption identified. Rebound calibration applied to counter artificial attendance/grade drop."
        elif cat_id == "internship_work":
            if has_stress:
                delta_s = -0.10
                delta_p = -1.0
                narrative = "Internship time pressure identified. Model incorporated practical application gain with realistic revision margin."
            else:
                delta_s = 0.20
                delta_p = 2.0
                narrative = "Technical industry exposure recognized. Practical skill enrichment enhances application-oriented subjects."
        elif cat_id == "academic_intervention":
            intervention_detected = True
            delta_s = 0.30
            delta_p = 3.0
            narrative = "Structured supplemental coaching & daily revision detected. Applied positive learning momentum factor."
        elif cat_id == "competition_leadership":
            delta_s = 0.20
            delta_p = 2.0
            narrative = "Technical competition / hackathon engagement acknowledged. Fosters hands-on engineering problem solving."
        elif cat_id == "environment_enhancement":
            delta_s = 0.25
            delta_p = 2.5
            narrative = "Study routine & environmental optimization recognized. Promotes sustained concentration."
        else: # personal hardship
            delta_s = 0.20
            delta_p = 2.0
            narrative = "External personal circumstance noted. Applied empathetic mitigating factor to avoid undue high-risk penalization."

        total_delta_spi += delta_s
        total_delta_pct += delta_p

        detected.append({
            "id": cat_id,
            "label": cat_info["label"],
            "icon": cat_info["icon"],
            "badge": cat_info["badge"],
            "narrative": narrative,
            "delta_spi": delta_s,
            "delta_pct": delta_p
        })

    # Bound maximum allowable contextual adjustment to preserve ML model integrity
    total_delta_spi = max(-0.40, min(0.60, round(total_delta_spi, 2)))
    total_delta_pct = max(-4.0, min(6.0, round(total_delta_pct, 1)))

    if scoring_system == "percentage":
        calibrated_delta = total_delta_pct
        delta_str = f"+{calibrated_delta:.1f}%" if calibrated_delta > 0 else f"{calibrated_delta:.1f}%"
    else:
        calibrated_delta = total_delta_spi
        delta_str = f"+{calibrated_delta:.2f} SPI" if calibrated_delta > 0 else f"{calibrated_delta:.2f} SPI"

    # Determine overall sentiment & impact direction
    if rebound_detected:
        direction = "Rebound Calibration (Temporary Setback Overcome)"
        sentiment = "rebound"
        explanation = (
            f"The NLP engine identified a temporary medical/personal disruption during recent examinations. "
            f"Because this was an isolated situational event rather than chronic academic decline, the model applied "
            f"a {delta_str} rebound calibration, raising forecast precision to reflect genuine student capability."
        )
    elif intervention_detected or total_delta_spi > 0.25:
        direction = "Positive Learning Momentum"
        sentiment = "positive"
        explanation = (
            f"Recognized active positive interventions (supplemental tutoring, systematic revision, or optimized routine). "
            f"Calibrated predicted trajectory upward by {delta_str} to account for enhanced preparation velocity."
        )
    elif workload_friction_detected:
        direction = "Workload & Time-Allocation Balance"
        sentiment = "workload"
        explanation = (
            f"Identified dual commitments (work/internship/competitions). Model balanced practical industry strengths "
            f"with a calibrated margin ({delta_str}) to safeguard theoretical exam preparation."
        )
    else:
        direction = "Context-Informed Calibration"
        sentiment = "neutral_adjusted"
        explanation = (
            f"Situational notes reviewed. The AI factored in {len(detected)} contextual conditions, "
            f"applying a fine-tuned {delta_str} precision adjustment."
        )

    faculty_note = (
        f"Student logged {len(detected)} situational circumstance(s): "
        f"{', '.join(d['label'] for d in detected)}. "
        f"Situational delta: {delta_str}. Faculty review recommended for holistic appraisal."
    )

    return {
        "has_circumstances": True,
        "raw_text": text,
        "selected_tags": selected_tags,
        "detected_categories": detected,
        "overall_sentiment": sentiment,
        "impact_direction": direction,
        "delta_score": calibrated_delta,
        "delta_display": delta_str,
        "confidence_adjustment": 0.05,
        "explanation": explanation,
        "faculty_audit_note": faculty_note
    }
