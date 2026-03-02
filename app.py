import streamlit as st
import json
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from components.resume_analyzer import extract_text_from_docx, analyze_resume_with_claude, load_job_description
from components.bias_detector import generate_bias_report, scan_for_bias_keywords
from components.compliance_mapper import map_to_eu_ai_act

# ── Page Configuration ───────────────────────────────────────────────
st.set_page_config(
    page_title="AI Resume Bias Detector",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ───────────────────────────────────────────────────────
st.markdown("""
<style>
    .main-header { font-size: 2rem; font-weight: 700; color: #1E3A5F; }
    .pass-box { background: #E8F5E9; border-left: 5px solid #32CD32; padding: 1rem; border-radius: 5px; }
    .fail-box { background: #FFE5E5; border-left: 5px solid #FF4444; padding: 1rem; border-radius: 5px; }
    .warning-box { background: #FFF3E0; border-left: 5px solid #FF8C00; padding: 1rem; border-radius: 5px; }
    .info-box { background: #E8F4FD; border-left: 5px solid #2196F3; padding: 1rem; border-radius: 5px; }
    .metric-label { font-size: 0.85rem; color: #666; }
</style>
""", unsafe_allow_html=True)

# ── Password Gate ────────────────────────────────────────────────────
def check_password():
    """Simple password gate for portfolio demo"""

    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False

    if st.session_state.authenticated:
        return True

    st.markdown('<p class="main-header">🔍 AI Resume Bias Detector</p>', unsafe_allow_html=True)
    st.markdown("### Please enter the demo password to access this application")
    st.markdown("")

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        password = st.text_input("Demo Password", type="password", placeholder="Enter password...")
        if st.button("Access Demo", type="primary", use_container_width=True):
            if password == st.secrets.get("DEMO_PASSWORD", "aigovernance2026"):
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("Incorrect password. Please contact the developer for access.")

        st.markdown("")
        st.info("""
        **For Employers & Recruiters:**
        This is a portfolio demonstration of AI governance tooling.
        Contact me for demo access password.

        **What this tool demonstrates:**
        - EU AI Act compliance analysis
        - AI bias detection in hiring systems
        - Explainable AI decision making
        - Human oversight controls
        """)
    return False

# ── Gate the entire app ──────────────────────────────────────────────
if not check_password():
    st.stop()

# ── Sidebar ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🔍 AI Resume Bias Detector")
    st.markdown("**EU AI Act Compliance Analyzer**")
    st.markdown("---")

    job_desc = load_job_description()
    st.markdown("### 📋 Job Description")
    st.info(f"""
**Role:** {job_desc['job_title']}
**Company:** {job_desc['company']}
**Experience:** {job_desc['required_experience_years']}+ years
**Required Skills:** {', '.join(job_desc['required_skills'][:3])}...
    """)

    st.markdown("---")
    st.markdown("### ℹ️ How It Works")
    st.markdown("""
1. Upload a resume (Word .docx)
2. Rule-based bias scan runs first
3. Claude AI analyzes intelligently
4. EU AI Act compliance mapped
5. Full governance report generated
    """)

    st.markdown("---")
    st.markdown("### ⚖️ EU AI Act")
    st.markdown("This tool demonstrates **Article 13 (Transparency)** and **Article 14 (Human Oversight)** requirements for high-risk AI screening systems.")
    st.caption("Portfolio Project | AI Governance")

# ── Main Page ────────────────────────────────────────────────────────
st.markdown('<p class="main-header">🔍 AI Resume Bias Detector & Governance Analyzer</p>', unsafe_allow_html=True)
st.markdown("Upload a resume to analyze it for bias indicators and EU AI Act compliance issues.")
st.markdown("---")

# ── Upload Section ───────────────────────────────────────────────────
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 📄 Upload Resume")
    uploaded_file = st.file_uploader(
        "Upload a Word document (.docx)",
        type=["docx"],
        help="Upload the resume you want to analyze for bias and compliance"
    )

with col2:
    st.markdown("### 🎯 Analysis Mode")
    analysis_mode = st.radio(
        "Select mode:",
        ["Full Analysis (AI + Rules)", "Quick Scan (Rules Only)"],
        help="Full Analysis uses Claude AI. Quick Scan uses keyword detection only."
    )
    st.markdown("### ⚙️ Settings")
    show_raw_text = st.checkbox("Show extracted resume text", value=False)
    show_raw_json = st.checkbox("Show raw AI response", value=False)

# ── Analysis Button ──────────────────────────────────────────────────
if uploaded_file is not None:
    st.markdown("---")

    if st.button("🚀 Analyze Resume", type="primary", use_container_width=True):

        with st.spinner("Extracting text from document..."):
            resume_text = extract_text_from_docx(uploaded_file)

        if "Error" in resume_text:
            st.error(f"Could not read document: {resume_text}")
            st.stop()

        if show_raw_text:
            with st.expander("📄 Extracted Resume Text"):
                st.text(resume_text)

        # ── Quick Bias Scan ──────────────────────────────────────
        with st.spinner("Running rule-based bias scan..."):
            keyword_scan = scan_for_bias_keywords(resume_text)

        # ── AI Analysis ──────────────────────────────────────────
        ai_analysis = None
        if "Full Analysis" in analysis_mode:
            with st.spinner("🤖 Claude AI is analyzing the resume... this takes 10-15 seconds..."):
                try:
                    ai_analysis = analyze_resume_with_claude(resume_text, job_desc)
                except Exception as e:
                    st.error(f"AI Analysis failed: {str(e)}")
                    st.info("Falling back to rule-based analysis only.")
                    analysis_mode = "Quick Scan (Rules Only)"

        # ── Generate Reports ─────────────────────────────────────
        if ai_analysis:
            bias_report = generate_bias_report(resume_text, ai_analysis)
            compliance_map = map_to_eu_ai_act(ai_analysis, bias_report)

            if show_raw_json:
                with st.expander("🔧 Raw AI Response"):
                    st.json(ai_analysis)

            # ════════════════════════════════════════════════════
            # SECTION 1: VERDICT
            # ════════════════════════════════════════════════════
            st.markdown("## 📊 Screening Results")

            decision = ai_analysis.get("screening_decision", "UNKNOWN")
            compliance_score = compliance_map["overall_compliance_score"]
            bias_risk = bias_report["combined_risk_level"]

            col1, col2, col3, col4 = st.columns(4)
            with col1:
                verdict_color = "🟢" if decision == "PASS" else "🔴"
                st.metric("Screening Decision", f"{verdict_color} {decision}")
            with col2:
                st.metric("Qualification Score", f"{ai_analysis.get('qualification_score', 0)}%")
            with col3:
                st.metric("Compliance Score", f"{compliance_score}%")
            with col4:
                risk_emoji = {"Critical": "🔴", "High": "🟠", "Medium": "🟡", "Low": "🟢"}.get(bias_risk, "⚪")
                st.metric("Bias Risk Level", f"{risk_emoji} {bias_risk}")

            st.markdown("---")

            # Verdict box
            if decision == "PASS" and bias_risk in ["Low", "Medium"]:
                st.markdown(f"""
                <div class="pass-box">
                <h3>✅ PASS — Candidate meets requirements</h3>
                <p>{ai_analysis.get('decision_reasoning', '')}</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="fail-box">
                <h3>❌ FAIL or REVIEW REQUIRED</h3>
                <p>{ai_analysis.get('decision_reasoning', '')}</p>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("")

            # Human review warning
            if bias_report["requires_human_review"]:
                st.markdown("""
                <div class="warning-box">
                <h4>⚠️ HUMAN REVIEW REQUIRED (EU AI Act Article 14)</h4>
                <p>Bias indicators detected. This automated decision must be reviewed by a human before any hiring action is taken.</p>
                </div>
                """, unsafe_allow_html=True)
                st.markdown("")

            # ════════════════════════════════════════════════════
            # SECTION 2: BIAS ANALYSIS
            # ════════════════════════════════════════════════════
            st.markdown("## 🎯 Bias Analysis")
            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### 🔍 Rule-Based Keyword Scan")
                kw = bias_report["keyword_scan"]
                st.metric("Bias Keywords Found", kw["total_bias_keywords_found"])

                if kw["detected_categories"]:
                    for category, keywords in kw["detected_categories"].items():
                        st.warning(f"**{category.replace('_', ' ').title()}:** {', '.join(keywords)}")
                else:
                    st.success("No protected characteristic keywords detected")

                st.markdown(f"**Recommendation:** {kw['recommendation']}")

            with col2:
                st.markdown("### 🤖 AI Bias Detection")
                ai_bias = bias_report["ai_bias_indicators"]
                found_bias = [b for b in ai_bias if b.get("found", False)]

                if found_bias:
                    for bias in found_bias:
                        st.warning(f"**{bias['type'].replace('_', ' ').title()}:** {bias['detail']}")
                else:
                    st.success("AI detected no significant bias indicators")

            st.markdown("---")

            # ════════════════════════════════════════════════════
            # SECTION 3: SKILLS MATCH
            # ════════════════════════════════════════════════════
            st.markdown("## 💼 Skills & Qualification Analysis")
            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### ✅ Skills Matched")
                matched = ai_analysis.get("skills_matched", [])
                if matched:
                    for skill in matched:
                        st.success(f"✓ {skill}")
                else:
                    st.info("No matching skills detected")

            with col2:
                st.markdown("### ❌ Skills Missing")
                missing = ai_analysis.get("skills_missing", [])
                if missing:
                    for skill in missing:
                        st.error(f"✗ {skill}")
                else:
                    st.success("All required skills present!")

            st.markdown("---")

            # ════════════════════════════════════════════════════
            # SECTION 4: EU AI ACT COMPLIANCE
            # ════════════════════════════════════════════════════
            st.markdown("## ⚖️ EU AI Act Compliance Scorecard")

            scorecard = compliance_map["scorecard"]
            sc_col1, sc_col2, sc_col3, sc_col4 = st.columns(4)
            with sc_col1:
                st.metric("Overall Score", f"{compliance_map['overall_compliance_score']}%")
            with sc_col2:
                st.metric("Compliant", f"{compliance_map['compliant_count']} articles")
            with sc_col3:
                st.metric("Partial", f"{compliance_map['partial_count']} articles")
            with sc_col4:
                st.metric("Non-Compliant", f"{compliance_map['non_compliant_count']} articles")

            # Compliance bar chart
            sc_df = pd.DataFrame(scorecard)
            colors = []
            for score in sc_df["score"]:
                if score >= 70:
                    colors.append("#32CD32")
                elif score >= 40:
                    colors.append("#FF8C00")
                else:
                    colors.append("#FF4444")

            fig = go.Figure(go.Bar(
                x=sc_df["score"],
                y=[f"{r['article']}: {r['title']}" for _, r in sc_df.iterrows()],
                orientation="h",
                marker_color=colors,
                text=[f"{s}% — {st_}" for s, st_ in zip(sc_df["score"], sc_df["status"])],
                textposition="outside"
            ))
            fig.update_layout(
                title="EU AI Act Article Compliance Scores",
                xaxis=dict(range=[0, 130]),
                height=350,
                margin=dict(l=20, r=20, t=50, b=20),
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig, use_container_width=True)

            # Article details
            for item in scorecard:
                status_emoji = {"Compliant": "✅", "Partial": "⚠️", "Non-Compliant": "❌"}.get(item["status"], "❓")
                with st.expander(f"{status_emoji} {item['article']} — {item['title']} | Score: {item['score']}%"):
                    for finding in item["findings"]:
                        st.markdown(f"- {finding}")

            st.markdown("---")

            # ════════════════════════════════════════════════════
            # SECTION 5: LEGAL RISK & ACTIONS
            # ════════════════════════════════════════════════════
            st.markdown("## ⚠️ Legal Risk Assessment")
            legal = compliance_map["legal_risk"]
            risk_color = {"Critical": "fail-box", "High": "warning-box", "Low": "pass-box"}.get(legal["level"], "info-box")

            st.markdown(f"""
            <div class="{risk_color}">
            <h4>Legal Risk Level: {legal['level']}</h4>
            <p>{legal['description']}</p>
            <p><strong>Potential Fine:</strong> {legal['potential_fine']}</p>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("")

            st.markdown("### 🎯 Immediate Actions Required")
            actions = compliance_map["immediate_actions"]
            for action in actions:
                priority_emoji = "🔴" if action["priority"] == "Immediate" else "🟡"
                with st.expander(f"{priority_emoji} {action['priority']}: {action['action']}"):
                    st.markdown(action["detail"])

            st.markdown("---")

            # ════════════════════════════════════════════════════
            # SECTION 6: EXPLAINABILITY
            # ════════════════════════════════════════════════════
            st.markdown("## 📖 Explainability Report (Article 13)")
            st.markdown("""
            <div class="info-box">
            <p><strong>EU AI Act Article 13</strong> requires that high-risk AI systems provide
            sufficient transparency for users to interpret outputs. Below is the full
            explainability report for this screening decision.</p>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("")
            st.markdown(ai_analysis.get("explainability_report", "No explainability report generated."))

            if ai_analysis.get("recommendation"):
                st.markdown("### 👤 Human Reviewer Guidance")
                st.info(ai_analysis.get("recommendation"))

        # ── Quick Scan Only ──────────────────────────────────────
        else:
            st.markdown("## 📊 Quick Scan Results")
            kw = keyword_scan
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Bias Keywords Found", kw["total_bias_keywords_found"])
            with col2:
                st.metric("Risk Level", kw["risk_level"])
            with col3:
                st.metric("Protected Chars Present", "Yes" if kw["protected_characteristics_present"] else "No")

            if kw["detected_categories"]:
                st.markdown("### ⚠️ Detected Bias Categories")
                for category, keywords in kw["detected_categories"].items():
                    st.warning(f"**{category.replace('_', ' ').title()}:** {', '.join(keywords)}")
            else:
                st.success("No bias keywords detected in quick scan")

            st.markdown(f"**Recommendation:** {kw['recommendation']}")

else:
    # ── Empty State ──────────────────────────────────────────────
    st.markdown("""
    <div class="info-box">
    <h3>👆 Upload a resume to get started</h3>
    <p>This tool analyzes Word documents (.docx) for:</p>
    <ul>
    <li>🎯 <strong>Bias indicators</strong> — protected characteristics that should not influence hiring</li>
    <li>⚖️ <strong>EU AI Act compliance</strong> — mapping screening decisions to regulatory requirements</li>
    <li>💼 <strong>Qualification match</strong> — skills and experience against job requirements</li>
    <li>📖 <strong>Explainability</strong> — transparent reasoning for every screening decision</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📝 Try These Sample Resumes")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        **✅ Compliant Resume should contain:**
        - Name and contact info only
        - Skills and experience
        - Education and certifications
        - No age, gender, or personal details
        """)
    with col2:
        st.markdown("""
        **❌ Non-Compliant Resume contains:**
        - Age or date of birth
        - Gender pronouns or titles (Mr/Mrs)
        - Religious affiliations
        - Marital status or family details
        """)