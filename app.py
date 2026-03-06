import streamlit as st
import pandas as pd
import plotly.express as px
from job_scraper import fetch_live_jobs
from pdf_reader import extract_text_from_pdf
from skill_extractor import extract_skills
from analyser import score_resume
from predictor import predict_jobs
from gap_analyser import get_skill_gap
from report_generator import generate_report

# ── PAGE CONFIG ──
st.set_page_config(page_title="Resume Analyser & Job Role Predictor", page_icon="🧠", layout="wide")

# ── CUSTOM CSS ──
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #0d0d1a;
    color: #e8e8f0;
}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* ── HEADER ── */
.header-box {
    background: linear-gradient(135deg, #1a1a2e, #16213e);
    border: 1px solid #2a2a4a;
    border-radius: 16px;
    padding: 16px 40px;
    margin-bottom: 16px;
    text-align: center;
}

.header-title {
    font-size: 38px;
    font-weight: 700;
    background: linear-gradient(90deg, #a78bfa, #7c6cfc, #00e5b0);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 6px;
}

.header-subtitle {
    color: #6b6b8a;
    font-size: 14px;
}

/* ── SECTION TITLE ── */
.section-title {
    font-size: 16px;
    font-weight: 600;
    color: #a78bfa;
    margin: 0 0 14px 0;
    padding-bottom: 8px;
    border-bottom: 1px solid #2a2a4a;
}

/* ── PANEL (white card) ── */
.panel {
    background: #12121f;
    border: 1px solid #2a2a4a;
    border-radius: 14px;
    padding: 22px;
    height: 100%;
}

/* ── SCORE CARD ── */
.score-card {
    background: linear-gradient(135deg, #1a1a2e, #16213e);
    border: 1px solid #2a2a4a;
    border-radius: 14px;
    padding: 28px;
    text-align: center;
}

.score-number {
    font-size: 80px;
    font-weight: 700;
    line-height: 1;
    margin-bottom: 6px;
}

.score-excellent { color: #00e5b0; }
.score-good      { color: #a78bfa; }
.score-average   { color: #ffd93d; }
.score-poor      { color: #ff6b6b; }

.score-label {
    font-size: 12px;
    color: #6b6b8a;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin-bottom: 14px;
}

.score-verdict {
    display: inline-block;
    padding: 6px 20px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 20px;
}

.verdict-excellent { background: rgba(0,229,176,0.1);  border: 1px solid rgba(0,229,176,0.3);  color: #00e5b0; }
.verdict-good      { background: rgba(167,139,250,0.1); border: 1px solid rgba(167,139,250,0.3); color: #a78bfa; }
.verdict-average   { background: rgba(255,217,61,0.1);  border: 1px solid rgba(255,217,61,0.3);  color: #ffd93d; }
.verdict-poor      { background: rgba(255,107,107,0.1); border: 1px solid rgba(255,107,107,0.3); color: #ff6b6b; }

/* ── MINI METRICS ── */
.mini-metrics {
    display: flex;
    justify-content: space-around;
    gap: 10px;
    margin-top: 8px;
}

.mini-metric {
    text-align: center;
}

.mini-val {
    font-size: 22px;
    font-weight: 700;
    color: #a78bfa;
}

.mini-name {
    font-size: 10px;
    color: #6b6b8a;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-top: 2px;
}

/* ── JOB CARDS ── */
.job-card {
    background: #0d0d1a;
    border: 1px solid #2a2a4a;
    border-radius: 10px;
    padding: 14px 18px;
    margin-bottom: 10px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.job-rank-label {
    font-size: 10px;
    color: #6b6b8a;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 3px;
}

.job-title-text {
    font-size: 14px;
    font-weight: 600;
    color: #e8e8f0;
}

.job-match-pct {
    font-size: 24px;
    font-weight: 700;
    color: #00e5b0;
}

/* ── SKILL TAGS ── */
.tag-wrap {
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
    margin-top: 8px;
}

.tag {
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 500;
}

.tag-have    { background: rgba(0,229,176,0.1);  border: 1px solid rgba(0,229,176,0.3);  color: #00e5b0; }
.tag-missing { background: rgba(255,107,107,0.1); border: 1px solid rgba(255,107,107,0.3); color: #ff6b6b; }
.tag-skill   { background: rgba(167,139,250,0.1); border: 1px solid rgba(167,139,250,0.3); color: #a78bfa; }

/* ── GAP BOX ── */
.gap-box {
    background: #0d0d1a;
    border: 1px solid #2a2a4a;
    border-radius: 10px;
    padding: 16px;
    margin-bottom: 0;
    height: 100%;
}

.gap-box-title {
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 12px;
}

.gap-have-title    { color: #00e5b0; }
.gap-missing-title { color: #ff6b6b; }

/* ── SUGGESTION ── */
.suggestion-card {
    background: #0d0d1a;
    border: 1px solid #2a2a4a;
    border-left: 3px solid #a78bfa;
    border-radius: 10px;
    padding: 13px 16px;
    margin-bottom: 9px;
    font-size: 13px;
    color: #b0b0cc;
    line-height: 1.6;
}

/* ── READINESS BAR ── */
.readiness-wrap {
    margin: 10px 0 16px 0;
}

.readiness-label {
    display: flex;
    justify-content: space-between;
    font-size: 12px;
    color: #6b6b8a;
    margin-bottom: 6px;
}

.readiness-track {
    height: 8px;
    background: #1a1a2e;
    border-radius: 4px;
    overflow: hidden;
}

.readiness-fill {
    height: 100%;
    border-radius: 4px;
    background: linear-gradient(90deg, #7c6cfc, #00e5b0);
}

/* ── BUTTONS ── */
.stButton > button {
    background: linear-gradient(135deg, #7c6cfc, #5a4fcf) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 12px 32px !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    font-family: 'Inter', sans-serif !important;
    width: 100% !important;
    box-shadow: 0 4px 20px rgba(124,108,252,0.3) !important;
    transition: all 0.2s !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 28px rgba(124,108,252,0.5) !important;
}

/* ── INPUTS ── */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background-color: #12121f !important;
    border: 1px solid #2a2a4a !important;
    border-radius: 10px !important;
    color: #e8e8f0 !important;
}

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #7c6cfc !important;
    box-shadow: 0 0 0 3px rgba(124,108,252,0.15) !important;
}

/* ── FILE UPLOADER ── */
.stFileUploader > div {
    background: #12121f !important;
    border: 2px dashed #2a2a4a !important;
    border-radius: 12px !important;
}

/* ── SELECTBOX ── */
.stSelectbox > div > div {
    background-color: #12121f !important;
    border: 1px solid #2a2a4a !important;
    border-radius: 10px !important;
    color: #e8e8f0 !important;
}

/* ── EXPANDER ── */
.streamlit-expanderHeader {
    background: #12121f !important;
    border: 1px solid #2a2a4a !important;
    border-radius: 10px !important;
    color: #a78bfa !important;
}

/* ── PROGRESS ── */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #7c6cfc, #00e5b0) !important;
    border-radius: 10px !important;
}

/* ── DOWNLOAD BUTTON ── */
.stDownloadButton > button {
    background: linear-gradient(135deg, #00e5b0, #00b890) !important;
    color: #0d0d1a !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    width: 100% !important;
}
            
/* ── LIVE JOB CARDS ── */
.live-job-card {
    background: #12121f;
    border: 1px solid #2a2a4a;
    border-radius: 12px;
    padding: 18px 20px;
    margin-bottom: 12px;
    transition: border-color 0.2s;
}

.live-job-card:hover { border-color: #a78bfa; }

.live-job-title {
    font-size: 15px;
    font-weight: 600;
    color: #e8e8f0;
    margin-bottom: 6px;
}

.live-job-company {
    font-size: 13px;
    color: #a78bfa;
    margin-bottom: 4px;
}

.live-job-meta {
    font-size: 11px;
    color: #6b6b8a;
    margin-bottom: 10px;
}

.live-job-btn {
    display: inline-block;
    padding: 5px 14px;
    background: rgba(124,108,252,0.15);
    border: 1px solid rgba(124,108,252,0.3);
    border-radius: 6px;
    color: #a78bfa;
    font-size: 12px;
    text-decoration: none;
}
            
.block-container {
    padding-top: 16px !important;
    padding-bottom: 16px !important;
}

hr { border-color: #2a2a4a !important; }

</style>
""", unsafe_allow_html=True)

# ── HEADER ──
st.markdown("""
<div class="header-box">
    <div class="header-title">Resume Analyser & Job Role Predictor</div>
    <div class="header-subtitle">Upload your resume · Get instant score · Predict your best job roles</div>
</div>
""", unsafe_allow_html=True)

# ════════════════════════════════════════
# ROW 1 — Upload | Auto Detect | Target Job
# ════════════════════════════════════════
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="panel"><div class="section-title">📄 Upload Resume</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("PDF only", type=["pdf"], label_visibility="collapsed")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="panel"><div class="section-title">⚡ Auto-Detected Skills</div>', unsafe_allow_html=True)
    if uploaded_file:
        with st.spinner("Reading..."):
            raw_text = extract_text_from_pdf(uploaded_file)
        auto_skills = extract_skills(raw_text)
        if auto_skills:
            tags_html = '<div class="tag-wrap">' + "".join(
                f'<span class="tag tag-skill">{s}</span>' for s in auto_skills
            ) + '</div>'
            st.markdown(tags_html, unsafe_allow_html=True)
        else:
            st.warning("No skills detected.")
        extra = st.text_input("➕ Add missing skills", placeholder="e.g. Python, SQL")
        if extra:
            auto_skills += [s.strip() for s in extra.split(",")]
    else:
        st.markdown('<p style="color:#6b6b8a;font-size:13px;">Upload a PDF to detect skills</p>', unsafe_allow_html=True)
        auto_skills = []
        raw_text = ""
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="panel"><div class="section-title">🎯 Target Job & Name</div>', unsafe_allow_html=True)
    target_job = st.selectbox("Target Job Role", [
    "AI Engineer",
    "Data Scientist",
    "Data Analyst",
    "Software Engineer",
    "Full Stack Developer",
    "DevOps Engineer",
    "Cloud Architect",
    "Cybersecurity Analyst",
    "Network Engineer",
    "UI/UX Designer",
    "Machine Learning Engineer",
    "MLOps Engineer",
    "Data Engineer",
    "Prompt Engineer"
    ], label_visibility="collapsed")
    name = st.text_input("Your Name", placeholder="Enter your name")
    st.markdown("<div style='margin-top:10px'></div>", unsafe_allow_html=True)
    analyse = st.button("🚀 Analyse My Resume")
    st.markdown('</div>', unsafe_allow_html=True)

# ════════════════════════════════════════
# ANALYSE LOGIC
# ════════════════════════════════════════
if analyse:
    if not uploaded_file:
        st.error("Please upload your resume PDF first!")
    elif not name:
        st.error("Please enter your name!")
    elif not auto_skills:
        st.error("No skills detected. Please add skills manually!")
    else:
        score = score_resume(
            skills=auto_skills,
            summary=raw_text,
            projects=raw_text,
            certs=raw_text,
            experience=raw_text
        )
        jobs = predict_jobs(auto_skills)
        have, missing, gap_match = get_skill_gap(auto_skills, target_job)

        # Score styling
        if score >= 75:
            score_cls, verdict_cls, verdict_text = "score-excellent", "verdict-excellent", "Excellent 🌟"
        elif score >= 50:
            score_cls, verdict_cls, verdict_text = "score-good", "verdict-good", "Good ✅"
        elif score >= 30:
            score_cls, verdict_cls, verdict_text = "score-average", "verdict-average", "Average ⚡"
        else:
            score_cls, verdict_cls, verdict_text = "score-poor", "verdict-poor", "Needs Work 🔧"

        st.markdown("<div style='margin-top:10px'></div>", unsafe_allow_html=True)

        # ════════════════════════════════════════
        # ROW 2 — Score Card | Job Predictions
        # ════════════════════════════════════════
        col4, col5 = st.columns([1, 1])

        with col4:
            st.markdown(f"""
            <div class="score-card">
                <div class="section-title">🏆 Resume Score</div>
                <div class="score-number {score_cls}">{score}</div>
                <div class="score-label">out of 100</div>
                <div class="score-verdict {verdict_cls}">{verdict_text}</div>
                <div class="mini-metrics">
                    <div class="mini-metric">
                        <div class="mini-val">{len(auto_skills)}</div>
                        <div class="mini-name">Skills</div>
                    </div>
                    <div class="mini-metric">
                        <div class="mini-val">{len(have)}</div>
                        <div class="mini-name">Matched</div>
                    </div>
                    <div class="mini-metric">
                        <div class="mini-val">{gap_match}%</div>
                        <div class="mini-name">Readiness</div>
                    </div>
                    <div class="mini-metric">
                        <div class="mini-val">{len(missing)}</div>
                        <div class="mini-name">Gaps</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col5:
            ranks = ["🥇 Best Match", "🥈 Strong Match", "🥉 Good Match"]
            jobs_html = '<div class="panel"><div class="section-title">🎯 Top Job Predictions</div>'
            for i, job in enumerate(jobs):
                jobs_html += f"""
                <div class="job-card">
                    <div>
                        <div class="job-rank-label">{ranks[i]}</div>
                        <div class="job-title-text">{job['job_title']}</div>
                    </div>
                    <div class="job-match-pct">{job['match_score']}%</div>
                </div>"""
            jobs_html += '</div>'
            st.markdown(jobs_html, unsafe_allow_html=True)

        st.markdown("<div style='margin-top:10px'></div>", unsafe_allow_html=True)

        # ════════════════════════════════════════
        # ROW 3 — Pie Chart | Skill Gap | Suggestions
        # ════════════════════════════════════════
        col6, col7, col8 = st.columns(3)

        with col6:
            st.markdown('<div class="panel"><div class="section-title">🥧 Skill Distribution</div>', unsafe_allow_html=True)
            skill_categories = {
                "Technical":  len(auto_skills),
                "Soft Skills": raw_text.lower().count("communication") +
                            raw_text.lower().count("leadership") +
                            raw_text.lower().count("teamwork") + 1,
                "Tools": raw_text.lower().count("git") +
                        raw_text.lower().count("docker") +
                        raw_text.lower().count("jupyter") + 1,
                "Domain": raw_text.lower().count("healthcare") +
                        raw_text.lower().count("finance") +
                        raw_text.lower().count("retail") + 1
            }
            fig = px.pie(
                values=list(skill_categories.values()),
                names=list(skill_categories.keys()),
                color_discrete_sequence=["#7c6cfc", "#00e5b0", "#ffd93d", "#ff6b6b"],
                template="plotly_dark",
                hole=0.4
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#e8e8f0",
                height=280,
                width=280,
                margin=dict(t=0, b=40, l=0, r=0),
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=-0.35,
                    xanchor="center",
                    x=0.5,
                    font=dict(size=9)
                )
            )

            # Center the chart using columns trick
            c1, c2, c3 = st.columns([0.5, 2, 0.5])
            with c2:
                st.plotly_chart(fig, use_container_width=False)

            st.markdown('</div>', unsafe_allow_html=True)

        with col7:
            have_tags = '<div class="tag-wrap">' + "".join(
                f'<span class="tag tag-have">{s}</span>' for s in have
            ) + '</div>' if have else '<p style="color:#6b6b8a;font-size:12px;">None detected</p>'

            miss_tags = '<div class="tag-wrap">' + "".join(
                f'<span class="tag tag-missing">{s}</span>' for s in missing
            ) + '</div>' if missing else '<p style="color:#6b6b8a;font-size:12px;">No gaps!</p>'

            st.markdown(f"""
            <div class="panel">
                <div class="section-title">🗺 Skill Gap — {target_job}</div>
                <div class="readiness-wrap">
                    <div class="readiness-label">
                        <span>Job Readiness</span>
                        <span>{gap_match}%</span>
                    </div>
                    <div class="readiness-track">
                        <div class="readiness-fill" style="width:{gap_match}%"></div>
                    </div>
                </div>
                <div class="gap-box" style="margin-bottom:10px">
                    <div class="gap-box-title gap-have-title">✅ You Have ({len(have)})</div>
                    {have_tags}
                </div>
                <div class="gap-box">
                    <div class="gap-box-title gap-missing-title">❌ To Learn ({len(missing)})</div>
                    {miss_tags}
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col8:
            suggestions = []
            if len(auto_skills) < 6:
                suggestions.append("➕ Add more technical skills — aim for at least 8 to 10.")
            if len(raw_text) < 300:
                suggestions.append("📝 Resume text is short. Ensure PDF is not a scanned image.")
            if "project" not in raw_text.lower():
                suggestions.append("🛠 Add a Projects section with tech stack and results.")
            if "certification" not in raw_text.lower():
                suggestions.append("🏅 Add free certifications from Google, Coursera or Kaggle.")
            if "internship" not in raw_text.lower() and "experience" not in raw_text.lower():
                suggestions.append("💼 Add work experience or internship details.")
            if gap_match < 50:
                suggestions.append(f"📚 Focus on learning the {len(missing)} missing skills for {target_job}.")
            if not suggestions:
                suggestions.append("🌟 Great resume! Keep updating it with new projects and skills.")

            cards = "".join(f'<div class="suggestion-card">{s}</div>' for s in suggestions)
            st.markdown(f"""
            <div class="panel">
                <div class="section-title">💡 Suggestions</div>
                {cards}
            </div>
            """, unsafe_allow_html=True)

            st.markdown("<div style='margin-top:10px'></div>", unsafe_allow_html=True)
            st.markdown('<div class="section-title" style="text-align:center">📄 Download Report</div>', unsafe_allow_html=True)
            report_path = generate_report(
                    name=name,
                    score=score,
                    jobs=jobs,
                    have=have,
                    missing=missing,
                    target_job=target_job,
                    gap_match=gap_match
                )
            c1, c2, c3 = st.columns([1, 2, 1])
            with c2:
                with open(report_path, "rb") as f:
                    st.download_button(
                        label="⬇️ Download PDF Report",
                        data=f,
                        file_name=f"{name}_Resume_Report.pdf",
                        mime="application/pdf"
                    )

        

        # ════════════════════════════════════════
        # ROW 5 — Live Job Listings
        # ════════════════════════════════════════
        st.markdown("<div style='margin-top:10px'></div>", unsafe_allow_html=True)
        st.markdown('<div class="section-title">🌐 Live Job Listings</div>', unsafe_allow_html=True)

        # Get top predicted job title
        top_job = jobs[0]["job_title"]

        with st.spinner(f"Fetching live {top_job} jobs..."):
            live_jobs = fetch_live_jobs(top_job, location="India")
        if live_jobs:
            col_a, col_b, col_c = st.columns(3)
            cols = [col_a, col_b, col_c]
            for i, job in enumerate(live_jobs[:3]):
                with cols[i]:
                    st.markdown(f"""
                    <div class="live-job-card">
                        <div class="live-job-title">{job['title']}</div>
                        <div class="live-job-company">🏢 {job['company']}</div>
                        <div class="live-job-meta">
                            📍 {job['location']}<br>
                            💼 {job['type']}<br>
                            📅 Posted: {job['posted']}
                        </div>
                        <a href="{job['apply_link']}" target="_blank" class="live-job-btn">
                            Apply Now →
                        </a>
                    </div>
                    """, unsafe_allow_html=True)
        else:
            st.warning("Could not fetch live jobs. Check your API key or internet connection.")