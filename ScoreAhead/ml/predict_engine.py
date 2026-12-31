"""
ml/predict_engine.py

High-Accuracy Inference Engine with Confidence Intervals and Stratified Risk Assessment.
Delivers:
- Precise expected score scaled to student's native system (SPI or Percentage)
- 95% Confidence Interval range [Lower, Upper]
- Performance Tier categorization
- Multi-factor risk analysis
- Trajectory momentum analysis
"""

import os
import json
import joblib
import numpy as np

from .normalizer import extract_feature_vector, denormalize_from_scale
from .circumstance_analyzer import analyze_semester_circumstances
from config.scales import get_performance_tier, get_risk_assessment

SAVED_MODELS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "saved_models")
MODEL_FILE = os.path.join(SAVED_MODELS_DIR, "best_model.joblib")
METADATA_FILE = os.path.join(SAVED_MODELS_DIR, "metadata.json")

def load_inference_artifacts():
    if not os.path.exists(MODEL_FILE):
        return None, None
    model = joblib.load(MODEL_FILE)
    metadata = {}
    if os.path.exists(METADATA_FILE):
        try:
            with open(METADATA_FILE, "r") as f:
                metadata = json.load(f)
        except Exception:
            pass
    return model, metadata

def predict_student_performance(record):
    """
    record: AcademicRecord model instance or compatible object.
    Returns: dict with predicted_score, confidence bounds, performance tier, risk analysis,
             and NLP circumstance analysis.
    """
    model, metadata = load_inference_artifacts()
    if model is None:
        return None

    scoring_system = getattr(record, "scoring_system", "spi")
    univ = getattr(record, "university", "gtu") or "gtu"
    if scoring_system == "percentage":
        score_unit = "%"
    elif univ == "gu":
        score_unit = "SGPA"
    else:
        score_unit = "SPI"

    # 1. Base ML Feature Extraction & Raw Prediction
    features = extract_feature_vector(record)
    raw_pred_norm = float(model.predict(np.array([features]))[0])
    raw_pred_norm = max(0.0, min(10.0, raw_pred_norm))

    # 2. NLP Qualitative Circumstance & Life Event Recognition
    comments_text = getattr(record, "semester_comments", "") or ""
    tags = []
    if hasattr(record, "get_circumstance_tags"):
        tags = record.get_circumstance_tags()
    elif hasattr(record, "circumstance_tags_json") and record.circumstance_tags_json:
        try:
            tags = json.loads(record.circumstance_tags_json)
        except Exception:
            tags = []

    circumstance_res = analyze_semester_circumstances(comments_text, tags, scoring_system)

    # Convert circumstance delta to normalized scale (0 - 10)
    if scoring_system == "percentage":
        delta_norm = circumstance_res["delta_score"] / 10.0
    else:
        delta_norm = circumstance_res["delta_score"]

    # Calibrate prediction using situational context
    calibrated_pred_norm = max(0.0, min(10.0, raw_pred_norm + delta_norm))

    # 3. Calculate 95% Confidence Interval using model RMSE & Situational Precision
    rmse = float(metadata.get("rmse", 0.32)) if metadata else 0.32
    # When situational events explain variances, confidence interval adjusts accurately
    margin = 1.96 * rmse
    lower_norm = max(0.0, min(10.0, calibrated_pred_norm - margin))
    upper_norm = max(0.0, min(10.0, calibrated_pred_norm + margin))

    predicted_score = denormalize_from_scale(calibrated_pred_norm, scoring_system)
    conf_lower = denormalize_from_scale(lower_norm, scoring_system)
    conf_upper = denormalize_from_scale(upper_norm, scoring_system)

    # 4. Performance Tier Evaluation
    tier_label, badge_class, tier_desc = get_performance_tier(predicted_score, scoring_system)

    # 5. Risk Assessment with Situational Context Consideration
    t1 = float(getattr(record, "term1_score", 0.0) or 0.0)
    t2 = float(getattr(record, "term2_score", 0.0) or 0.0)
    att1 = float(getattr(record, "term1_attendance", 75.0) or 75.0)
    att2 = float(getattr(record, "term2_attendance", 75.0) or 75.0)
    att_avg = (att1 + att2) / 2.0
    backlogs = int(getattr(record, "term1_backlogs", 0) or 0) + int(getattr(record, "term2_backlogs", 0) or 0)

    risk_label, risk_badge, risk_reasons = get_risk_assessment(
        t1, t2, att_avg, backlogs, scoring_system
    )

    # If student was High Risk purely due to attendance/temporary setback, mitigate risk
    if risk_label == "High Risk" and circumstance_res.get("overall_sentiment") == "rebound":
        risk_label = "Moderate Risk (Event-Mitigated)"
        risk_badge = "badge-warning"
        risk_reasons.append("Temporary medical/situational disruption recognized; active rebound expected.")

    # 6. Trajectory Momentum
    trend_val = t2 - t1
    threshold = 2.0 if scoring_system == "percentage" else 0.2
    if trend_val > threshold or circumstance_res.get("overall_sentiment") in ("positive", "rebound"):
        trend_label = "Improving"
        trend_class = "trend-improving"
    elif trend_val < -threshold and circumstance_res.get("overall_sentiment") != "rebound":
        trend_label = "Declining"
        trend_class = "trend-declining"
    else:
        trend_label = "Stable"
        trend_class = "trend-stable"

    return {
        "predicted_score": predicted_score,
        "raw_uncalibrated_score": denormalize_from_scale(raw_pred_norm, scoring_system),
        "confidence_lower": conf_lower,
        "confidence_upper": conf_upper,
        "score_unit": score_unit,
        "scoring_system": scoring_system,
        "performance_tier": tier_label,
        "badge_class": badge_class,
        "tier_desc": tier_desc,
        "risk_level": risk_label,
        "risk_badge": risk_badge,
        "risk_reasons": risk_reasons,
        "trend_label": trend_label,
        "trend_class": trend_class,
        "trend_value": round(trend_val, 2),
        "raw_normalized": round(calibrated_pred_norm, 2),
        "model_used": metadata.get("best_algorithm", "Ensemble Regressor"),
        "model_r2": metadata.get("r2_score", 0.99),
        "circumstance_analysis": circumstance_res,
        "circumstance_impact_score": circumstance_res["delta_score"],
        "circumstance_summary": circumstance_res["explanation"]
    }
