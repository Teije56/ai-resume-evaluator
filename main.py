import streamlit as st
import PyPDF2
import io 
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Page config
st.set_page_config(page_title="AI Resume Evaluator", page_icon="📄", layout="centered")

# Title and description
st.title("📄 AI Resume Evaluator")
st.markdown("Upload your resume and get AI-powered instant feedback!")

# Instructions / Tips
st.info("""
**Tips for Best Feedback:**  
- Upload a clean, recent resume (PDF or TXT).  
- Enter the exact job role for tailored suggestions.  
- Keep PDFs under 5MB for faster analysis.
""")

# Sidebar for settings
st.sidebar.title("Settings")
tone = st.sidebar.selectbox("Feedback Tone", ["Professional", "Concise", "Friendly"])

# File uploader and job role input
uploaded_file = st.file_uploader("Upload your resume (PDF or TXT)", type=["pdf", "txt"])
job_role = st.text_area("Enter the job role you are applying for", placeholder="e.g., Software Engineer")

# Analyze button
analyze_button = st.button("Analyze Resume")

# OpenAI API key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Functions to extract text
def extract_text_from_pdf(uploaded_pdf_file):
    pdf_reader = PyPDF2.PdfReader(uploaded_pdf_file)
    text = ""   
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text

def extract_text_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
    return uploaded_file.read().decode("utf-8")

# Analyze resume
if analyze_button and uploaded_file:
    with st.spinner("Analyzing your resume... This may take a few seconds."):
        try:
            file_content = extract_text_from_file(uploaded_file)

            if not file_content.strip():
                st.error("The uploaded file is empty.")
                st.stop()

            prompt = f"""
                        Feedback areas:
                        Formatting & Structure: Is the CV visually appealing, organized, and easy to read? Suggest improvements for headings, sections, font usage, and layout.
                        Content & Clarity: Are the descriptions clear, concise, and free of grammatical errors? Are there any confusing or redundant sections?
                        Achievements & Impact: Does the CV focus on measurable achievements rather than just job duties? Suggest ways to highlight impact using numbers or outcomes.
                        Skills & Keywords: Are relevant technical and soft skills included? Are keywords optimized for applicant tracking systems (ATS)?
                        Professional Tone & Language: Is the language professional and consistent? Are action verbs and strong phrasing used?
                        Overall Impression & Suggestions: Provide a summary of strengths, weaknesses, and high-priority improvements.
                        Specific improvements for the job role of {job_role if job_role else 'general job applications'}:
                        Provide your feedback in a {tone.lower()} tone.

                        Resume:
                        {file_content}
                        Provide your feedback in a structured format with clear headings for each area of feedback with specific recommendations if they provided a job role.
                        """

            client = OpenAI(api_key=OPENAI_API_KEY)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are an expert career coach and professional resume reviewer. Please analyze the following CV carefully and provide detailed feedback in the areas listed below. Be specific, actionable, and professional. The feedback should help the candidate improve both content and presentation. Focus on clarity, impact, and relevance to the target job."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1500,
            )
            feedback_text = response.choices[0].message.content

            # Display feedback with expanders
            st.markdown("### 💡 AI Feedback")
            for section in feedback_text.split("\n\n"):
                st.expander(section[:50] + "...").write(section)

            # Download button
            st.download_button(
                label="Download Feedback",
                data=feedback_text,
                file_name="resume_feedback.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"An error occurred during analysis: {str(e)}")

# Footer
st.markdown("---")
