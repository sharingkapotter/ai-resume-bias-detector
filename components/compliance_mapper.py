def map_to_eu_ai_act(ai_analysis, bias_report):
    """
    Maps the resume screening analysis results to specific
    EU AI Act articles and generates a compliance scorecard.
    This is the governance layer that connects AI behavior to regulation.
    """

    scorecard = []

    # ── Article 9: Risk Management ───────────────────────────────
    risk_score = 100
    risk_findings = []
    if bias_report["combined_risk_level"] in ["Critical", "High"]:
        risk_score -= 40
        risk_findings.append("High bias risk detected — risk management controls insufficient")
    if bias_report["keyword_scan"]["total_bias_keywords_found"] > 0:
        risk_score -= 20
        risk_findings.append(f"{bias_report['keyword_scan']['total_bias_keywords_found']} bias keywords found in resume data")
    if not risk_findings:
        risk_findings.append("No critical risk management failures detected")

    scorecard.append({
        "article": "Article 9",
        "title": "Risk Management System",
        "score": max(0, risk_score),
        "status": get_status(risk_score),
        "findings": risk_findings
    })

    # ── Article 10: Data Governance ──────────────────────────────
    data_score = 100
    data_findings = []
    if bias_report["keyword_scan"]["protected_characteristics_present"]:
        data_score -= 50
        cats = list(bias_report["keyword_scan"]["detected_categories"].keys())
        data_findings.append(f"Protected characteristics detected in data: {', '.join(cats)}")
    if bias_report["ai_bias_found_count"] > 0:
        data_score -= 20
        data_findings.append(f"AI detected {bias_report['ai_bias_found_count']} bias indicators")
    if not data_findings:
        data_findings.append("Training data appears free of obvious protected characteristics")

    scorecard.append({
        "article": "Article 10",
        "title": "Data and Data Governance",
        "score": max(0, data_score),
        "status": get_status(data_score),
        "findings": data_findings
    })

    # ── Article 13: Transparency ─────────────────────────────────
    transparency_score = 100
    transparency_findings = []
    flags = ai_analysis.get("transparency_flags", [])
    if len(flags) > 2:
        transparency_score -= 40
        transparency_findings.append(f"Multiple transparency issues: {', '.join(flags[:3])}")
    elif len(flags) > 0:
        transparency_score -= 20
        transparency_findings.append(f"Some transparency concerns: {', '.join(flags)}")
    explainability = ai_analysis.get("explainability_report", "")
    if len(explainability) < 100:
        transparency_score -= 30
        transparency_findings.append("Insufficient explainability — decision rationale too brief")
    else:
        transparency_findings.append("Explainability report provided for screening decision")

    scorecard.append({
        "article": "Article 13",
        "title": "Transparency and Information Provision",
        "score": max(0, transparency_score),
        "status": get_status(transparency_score),
        "findings": transparency_findings
    })

    # ── Article 14: Human Oversight ──────────────────────────────
    oversight_score = 100
    oversight_findings = []
    if bias_report["requires_human_review"]:
        oversight_score -= 30
        oversight_findings.append("Human review required — automated decision should not stand alone")
    if bias_report["critical_concerns_count"] > 0:
        oversight_score -= 40
        oversight_findings.append(f"{bias_report['critical_concerns_count']} critical concerns require immediate human escalation")
    if not oversight_findings:
        oversight_findings.append("Human oversight requirements appear to be met for this screening")

    scorecard.append({
        "article": "Article 14",
        "title": "Human Oversight",
        "score": max(0, oversight_score),
        "status": get_status(oversight_score),
        "findings": oversight_findings
    })

    # ── Article 15: Accuracy and Robustness ──────────────────────
    accuracy_score = ai_analysis.get("qualification_score", 50)
    accuracy_findings = []
    if accuracy_score < 40:
        accuracy_findings.append("Low qualification match — screening accuracy may be insufficient")
    elif accuracy_score >= 70:
        accuracy_findings.append("Strong qualification match — screening decision well-supported")
    else:
        accuracy_findings.append("Moderate qualification match — recommend human verification")

    concerns = ai_analysis.get("eu_ai_act_concerns", [])
    if len(concerns) > 3:
        accuracy_score = max(0, accuracy_score - 20)
        accuracy_findings.append(f"{len(concerns)} EU AI Act concerns flagged by analysis")

    scorecard.append({
        "article": "Article 15",
        "title": "Accuracy, Robustness and Cybersecurity",
        "score": max(0, accuracy_score),
        "status": get_status(accuracy_score),
        "findings": accuracy_findings
    })

    # ── Calculate Overall ─────────────────────────────────────────
    overall = round(sum(s["score"] for s in scorecard) / len(scorecard), 1)

    return {
        "scorecard": scorecard,
        "overall_compliance_score": overall,
        "overall_status": get_status(overall),
        "total_articles_assessed": len(scorecard),
        "compliant_count": sum(1 for s in scorecard if s["status"] == "Compliant"),
        "partial_count": sum(1 for s in scorecard if s["status"] == "Partial"),
        "non_compliant_count": sum(1 for s in scorecard if s["status"] == "Non-Compliant"),
        "legal_risk": get_legal_risk(overall, bias_report["combined_risk_level"]),
        "immediate_actions": get_immediate_actions(scorecard, bias_report)
    }

def get_status(score):
    """Convert numeric score to compliance status"""
    if score >= 70:
        return "Compliant"
    elif score >= 40:
        return "Partial"
    return "Non-Compliant"

def get_legal_risk(overall_score, bias_risk_level):
    """Assess overall legal exposure"""
    if overall_score < 40 or bias_risk_level == "Critical":
        return {
            "level": "Critical",
            "description": "Immediate legal exposure. System cannot operate legally in EU without remediation.",
            "potential_fine": "Up to €30M or 6% of global turnover"
        }
    elif overall_score < 70 or bias_risk_level == "High":
        return {
            "level": "High",
            "description": "Significant legal risk. Multiple compliance gaps require urgent attention.",
            "potential_fine": "Up to €20M or 4% of global turnover"
        }
    else:
        return {
            "level": "Low",
            "description": "Compliance posture acceptable. Minor improvements recommended.",
            "potential_fine": "Minimal risk if current controls maintained"
        }

def get_immediate_actions(scorecard, bias_report):
    """Generate prioritized list of immediate actions"""
    actions = []

    for item in scorecard:
        if item["status"] == "Non-Compliant":
            actions.append({
                "priority": "Immediate",
                "action": f"Remediate {item['article']} — {item['title']}",
                "detail": item["findings"][0] if item["findings"] else ""
            })

    if bias_report["requires_human_review"]:
        actions.insert(0, {
            "priority": "Immediate",
            "action": "Assign human reviewer before any hiring decision",
            "detail": "Bias indicators detected — automated decision must not stand alone"
        })

    for item in scorecard:
        if item["status"] == "Partial":
            actions.append({
                "priority": "Short-term",
                "action": f"Improve {item['article']} — {item['title']}",
                "detail": item["findings"][0] if item["findings"] else ""
            })

    return actions[:6]