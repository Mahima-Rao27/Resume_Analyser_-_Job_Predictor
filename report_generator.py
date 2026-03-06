from fpdf import FPDF

def generate_report(name, score, jobs, have, missing, target_job, gap_match):
    pdf = FPDF()
    pdf.add_page()

    # Title
    pdf.set_font("Helvetica", "B", 20)
    pdf.set_text_color(75, 0, 130)
    pdf.cell(0, 12, "AI Resume Analysis Report", ln=True, align="C")

    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 8, f"Candidate: {name}", ln=True, align="C")
    pdf.ln(6)

    # Resume Score
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 10, f"Resume Score: {score}/100", ln=True)
    pdf.ln(3)

    # Job Predictions
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, "Top Job Predictions:", ln=True)
    pdf.set_font("Helvetica", "", 11)
    for i, job in enumerate(jobs):
        pdf.cell(0, 8, f"  #{i+1} {job['job_title']} - {job['match_score']}% match", ln=True)
    pdf.ln(3)

    # Skill Gap
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, f"Skill Gap for {target_job} ({gap_match}% ready):", ln=True)

    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(0, 150, 0)
    pdf.cell(0, 8, "Skills You Have:", ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(0, 0, 0)
    for s in have:
        pdf.cell(0, 7, f"  + {s}", ln=True)

    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(200, 0, 0)
    pdf.cell(0, 8, "Skills to Learn:", ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(0, 0, 0)
    for s in missing:
        pdf.cell(0, 7, f"  - {s}", ln=True)

    # Save
    path = "Resume_Analysis_Report.pdf"
    pdf.output(path)
    return path