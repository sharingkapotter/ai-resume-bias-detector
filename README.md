# 🔍 AI Resume Bias Detector & Governance Analyzer

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32-red.svg)
![Claude AI](https://img.shields.io/badge/Claude_AI-Sonnet_4.6-orange.svg)
![EU AI Act](https://img.shields.io/badge/EU%20AI%20Act-2024-003399.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

An interactive AI-powered web application that analyzes resumes for bias indicators and maps screening decisions against **EU AI Act** compliance requirements. Built to demonstrate real-world AI governance, transparency, and human oversight principles.

> 🔐 **Live Demo:** https://ai-resume-bias-detector-ej8drds38aregw2sqhtsqu.streamlit.app/
> Contact me for demo password access.

---

## 🎯 Project Overview

This tool simulates a **governed AI resume screening system** — one of the most common high-risk AI applications in the workplace today. It demonstrates what responsible, compliant AI screening looks like in practice by combining:

- **Claude AI (Anthropic)** for intelligent resume analysis
- **Rule-based bias detection** for deterministic keyword scanning
- **EU AI Act compliance mapping** across 5 mandatory articles
- **Explainability reporting** (Article 13 requirement)
- **Human oversight triggers** (Article 14 requirement)

### Why This Matters
Resume screening tools are explicitly listed in **EU AI Act Annex III** as high-risk AI systems. Companies using these tools in Europe must comply with strict transparency, bias, and oversight requirements — or face fines of up to **€30 million or 6% of global annual turnover**.

---

## ✨ Features

### 🤖 AI-Powered Analysis (Claude Sonnet)
- Intelligent qualification scoring against job requirements
- Skills matching and gap identification
- Screening decision with full reasoning
- Bias indicator detection using contextual understanding

### 🔍 Rule-Based Bias Scanner
- Keyword detection for protected characteristics
- Categories: age, gender, race/ethnicity, religion
- Risk level assessment (Critical / High / Medium / Low)
- Actionable recommendations per finding

### ⚖️ EU AI Act Compliance Mapping
Automatically maps screening results to 5 mandatory articles:

| Article | Requirement | Assessed |
|---------|-------------|----------|
| Article 9 | Risk Management System | ✅ |
| Article 10 | Data and Data Governance | ✅ |
| Article 13 | Transparency & Explainability | ✅ |
| Article 14 | Human Oversight | ✅ |
| Article 15 | Accuracy & Robustness | ✅ |

### 📊 Governance Dashboard
- Overall compliance scorecard with visual charts
- Legal risk assessment with fine exposure estimates
- Prioritized immediate action items
- Full explainability report for every decision
- Human review triggers when bias is detected

### 🔐 Security
- Password-protected demo access
- API key stored in encrypted secrets (never in code)
- `.env` local development, Streamlit secrets for production

---

## 🏗️ Project Architecture

```
ai-resume-bias-detector/
│
├── app.py                        # Main Streamlit dashboard & UI
├── data/
│   └── job_description.json      # Job requirements & bias keyword database
├── components/
│   ├── resume_analyzer.py        # Claude AI API integration & text extraction
│   ├── bias_detector.py          # Rule-based bias scanning & report generation
│   └── compliance_mapper.py      # EU AI Act article mapping & legal risk scoring
├── sample_resumes/
│   ├── compliant_resume.docx     # Test resume — no bias indicators
│   └── non_compliant_resume.docx # Test resume — contains bias triggers
├── .env                          # Local API key (never committed to Git)
├── .gitignore                    # Excludes .env and venv
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Anthropic API key ([get one at console.anthropic.com](https://console.anthropic.com))

### Installation

```bash
# Clone the repository
git clone https://github.com/sharingkapotter/ai-resume-bias-detector.git
cd ai-resume-bias-detector

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the root directory:

```env
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

### Run Locally

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`

---

## 🧪 Testing with Sample Resumes

The project is designed to be tested with two types of resumes:

### ✅ Compliant Resume (Should PASS)
```
Contains only:
- Full name and contact information
- Professional skills and certifications
- Work experience with achievements
- Education history
- No age, gender, religion, or personal details
```

### ❌ Non-Compliant Resume (Should FAIL / trigger review)
```
Contains:
- Date of birth or age references
- Gender pronouns or titles (Mr/Mrs/Ms)
- Religious affiliations (church, mosque)
- Marital status or family information
- Nationality or ethnic identifiers
```

Upload both to the live demo to see the contrast in bias detection and compliance scoring.

---

## 🔧 How It Works — Technical Flow

```
1. User uploads .docx resume
         ↓
2. python-docx extracts plain text
         ↓
3. Rule-based scanner checks for bias keywords
   (instant, deterministic, no API needed)
         ↓
4. Claude Sonnet API analyzes resume intelligently:
   - Qualification scoring
   - Skills matching
   - Bias indicator detection
   - EU AI Act concern identification
   - Explainability report generation
         ↓
5. bias_detector.py combines rule scan + AI findings
   into unified bias report with risk level
         ↓
6. compliance_mapper.py scores against 5 EU AI Act
   articles and calculates legal risk exposure
         ↓
7. Streamlit dashboard renders full governance report
   with charts, recommendations, and human review flags
```

---

## 🧠 Key Concepts Demonstrated

| Concept | Implementation |
|---------|---------------|
| **EU AI Act High-Risk AI** | Resume screening classified under Annex III |
| **Bias Detection** | Two-layer approach: rule-based + AI contextual |
| **Explainable AI (XAI)** | Full decision rationale generated per Article 13 |
| **Human Oversight** | Automatic human review triggers per Article 14 |
| **Data Governance** | Protected characteristic detection per Article 10 |
| **Risk Management** | Scoring, severity, and remediation per Article 9 |
| **Legal Risk Assessment** | Fine exposure calculation based on compliance gaps |
| **Secure API Management** | Secrets management, never exposed in code |

---

## 🔒 Security & Privacy

- **No resumes are stored** — analysis happens in memory only
- **API key never in code** — stored in Streamlit encrypted secrets
- **Password-protected demo** — controlled access for portfolio sharing
- **No logging of resume content** — privacy by design

---

## 🛠️ Tech Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.10+ | Core language |
| Streamlit | Latest | Interactive web dashboard |
| Anthropic Claude | Sonnet 4.6 | AI resume analysis |
| python-docx | Latest | Word document text extraction |
| Plotly | Latest | Interactive compliance charts |
| Pandas | Latest | Data manipulation |
| python-dotenv | Latest | Local environment variable management |

---

## 📈 Sample Output

When analyzing a non-compliant resume, the tool produces:

- **Screening Decision:** FAIL ❌
- **Qualification Score:** varies
- **Bias Risk Level:** High 🟠 or Critical 🔴
- **Compliance Score:** < 70%
- **Human Review Required:** YES
- **EU AI Act Violations:** Articles 9, 10, 14 flagged
- **Legal Risk:** High — potential €20M fine exposure

---

## 🗺️ Future Enhancements

- [ ] Support for PDF resumes
- [ ] NIST AI RMF compliance mapping (US framework)
- [ ] Batch processing — analyze multiple resumes at once
- [ ] Comparison view — side-by-side compliant vs non-compliant
- [ ] Export governance report as PDF
- [ ] Integration with ATS (Applicant Tracking Systems)
- [ ] Multi-language support for international compliance

---

## 👤 About

Built by **Sunil** as part of an AI Governance & Risk portfolio.

Transitioning from **20 years of SDET experience** into **AI Governance, Risk & Security**.

The skills translate directly:
- Test case design → Compliance control assessment
- Defect severity triage → Risk prioritization
- Audit trails → AI decision logging
- System failure analysis → AI risk identification

- 🔗 **GitHub:** https://github.com/sharingkapotter
- 🔗 **Project 1:** https://github.com/sharingkapotter/ai-resume-bias-detector

---

## ⚠️ Disclaimer

This tool is for educational and portfolio demonstration purposes only. It does not constitute legal advice. The bias detection and compliance scoring are illustrative — real EU AI Act compliance assessments require qualified legal and technical experts.

Resume analysis is performed via Claude AI (Anthropic). No resume data is stored or retained after the session ends.

Built with the help of Claude AI.

---

## 📄 License

MIT License — free to fork, adapt, and build upon.
