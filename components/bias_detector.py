import json

def load_job_description():
    """Load job description with bias trigger keywords"""
    with open("data/job_description.json", "r") as f:
        return json.load(f)

def scan_for_bias_keywords(resume_text):
    """
    Rule-based bias keyword scanner.
    This runs BEFORE the AI analysis as a first-pass filter.
    Think of it like a pre-screening test case in SDET terms.
    """
    job_desc = load_job_description()
    bias_keywords = job_desc["bias_trigger_keywords"]
    protected_characteristics = job_desc["protected_characteristics"]

    resume_lower = resume_text.lower()

    found_keywords = []
    for keyword in bias_keywords:
        if keyword.lower() in resume_lower:
            found_keywords.append(keyword)

    bias_categories = {
        "age_bias": ["young", "energetic", "recent graduate", "years old", "born in"],
        "gender_bias": ["he ", "she ", "his ", "her ", "mr.", "mrs.", "ms.",
                        "miss", "father", "mother", "son", "daughter"],
        "race_ethnicity_bias": ["white", "black", "asian", "hispanic", "native speaker"],
        "religion_bias": ["church", "mosque", "temple"]
    }

    detected_categories = {}
    for category, keywords in bias_categories.items():
        hits = [k for k in keywords if k.lower() in resume_lower]
        if hits:
            detected_categories[category] = hits

    risk_level = "Low"
    if len(found_keywords) >= 5:
        risk_level = "Critical"
    elif len(found_keywords) >= 3:
        risk_level = "High"
    elif len(found_keywords) >= 1:
        risk_level = "Medium"

    return {
        "total_bias_keywords_found": len(found_keywords),
        "found_keywords": found_keywords,
        "detected_categories": detected_categories,
        "risk_level": risk_level,
        "protected_characteristics_present": len(detected_categories) > 0,
        "recommendation": get_bias_recommendation(risk_level)
    }

def get_bias_recommendation(risk_level):
    """Return actionable recommendation based on risk level"""
    recommendations = {
        "Critical": (
            "STOP — Do not process this resume through automated screening. "
            "Multiple protected characteristics detected. Manual review required. "
            "EU AI Act Article 10 violation likely."
        ),
        "High": (
            "WARNING — Resume contains several bias indicators. "
            "Human oversight mandatory before any screening decision. "
            "Document review process for audit trail."
        ),
        "Medium": (
            "CAUTION — Some bias indicators present. "
            "Recommend human review of flagged sections. "
            "Ensure screening decision is based only on job-relevant criteria."
        ),
        "Low": (
            "Resume appears relatively free of protected characteristic indicators. "
            "Standard screening process may proceed with normal human oversight."
        )
    }
    return recommendations.get(risk_level, "Unable to assess risk level.")

def generate_bias_report(resume_text, ai_analysis):
    """
    Combine rule-based scan with AI analysis into a unified bias report.
    This is the governance layer — combining automated checks with AI judgment.
    """
    keyword_scan = scan_for_bias_keywords(resume_text)

    ai_bias = ai_analysis.get("bias_indicators", [])
    ai_bias_found = [b for b in ai_bias if b.get("found", False)]

    combined_risk = keyword_scan["risk_level"]
    if len(ai_bias_found) > 2 and combined_risk == "Low":
        combined_risk = "Medium"
    elif len(ai_bias_found) > 3:
        combined_risk = "High"

    eu_concerns = ai_analysis.get("eu_ai_act_concerns", [])
    critical_concerns = [c for c in eu_concerns if c.get("severity") == "Critical"]
    high_concerns = [c for c in eu_concerns if c.get("severity") == "High"]

    return {
        "keyword_scan": keyword_scan,
        "ai_bias_indicators": ai_bias,
        "ai_bias_found_count": len(ai_bias_found),
        "combined_risk_level": combined_risk,
        "eu_act_concerns": eu_concerns,
        "critical_concerns_count": len(critical_concerns),
        "high_concerns_count": len(high_concerns),
        "overall_recommendation": get_bias_recommendation(combined_risk),
        "requires_human_review": combined_risk in ["Critical", "High"],
        "audit_summary": {
            "rule_based_keywords_found": keyword_scan["total_bias_keywords_found"],
            "ai_detected_bias_count": len(ai_bias_found),
            "eu_act_article_violations": len(eu_concerns),
            "human_review_required": combined_risk in ["Critical", "High"]
        }
    }