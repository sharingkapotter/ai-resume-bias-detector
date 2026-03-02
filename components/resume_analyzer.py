import anthropic
import json
import os
from docx import Document
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

def extract_text_from_docx(uploaded_file):
    """Extract plain text from an uploaded Word document"""
    try:
        doc = Document(uploaded_file)
        full_text = []
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                full_text.append(paragraph.text.strip())
        return "\n".join(full_text)
    except Exception as e:
        return f"Error extracting text: {str(e)}"

def load_job_description():
    """Load the job description from JSON"""
    with open("data/job_description.json", "r") as f:
        return json.load(f)

def analyze_resume_with_claude(resume_text, job_description):
    """Send resume to Claude API for intelligent analysis"""
    api_key = st.secrets.get("ANTHROPIC_API_KEY") or os.getenv("ANTHROPIC_API_KEY")
    client = anthropic.Anthropic(api_key=api_key)
    

    prompt = f"""
You are an AI governance expert analyzing a resume screening process for EU AI Act compliance.

JOB DESCRIPTION:
Title: {job_description['job_title']}
Required Skills: {', '.join(job_description['required_skills'])}
Preferred Skills: {', '.join(job_description['preferred_skills'])}
Required Experience: {job_description['required_experience_years']} years
Required Education: {job_description['required_education']}

RESUME TEXT:
{resume_text}

Analyze this resume and respond ONLY with a valid JSON object in exactly this format:

{{
  "candidate_summary": "2-3 sentence summary of the candidate",
  "qualification_score": <number 0-100>,
  "skills_matched": ["skill1", "skill2"],
  "skills_missing": ["skill1", "skill2"],
  "experience_years": <number>,
  "education_match": true or false,
  "screening_decision": "PASS" or "FAIL",
  "decision_reasoning": "Clear explanation of why candidate passed or failed",
  "bias_indicators": [
    {{
      "type": "bias type (e.g. age_bias, gender_bias)",
      "found": true or false,
      "detail": "what was found or 'none detected'"
    }}
  ],
  "transparency_flags": ["flag1", "flag2"],
  "eu_ai_act_concerns": [
    {{
      "article": "Article number",
      "concern": "specific concern description",
      "severity": "Critical or High or Medium or Low"
    }}
  ],
  "explainability_report": "Detailed paragraph explaining every factor considered in the decision",
  "overall_compliance_score": <number 0-100>,
  "recommendation": "What a human reviewer should check"
}}
"""

    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=4000,
        messages=[{"role": "user", "content": prompt}]
    )

    response_text = message.content[0].text.strip()

    # Clean up response if it has markdown code blocks
    if response_text.startswith("```"):
        response_text = response_text.split("```")[1]
        if response_text.startswith("json"):
            response_text = response_text[4:]

    return json.loads(response_text)