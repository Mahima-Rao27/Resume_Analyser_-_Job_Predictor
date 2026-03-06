import pandas as pd
import random

# ── SKILL POOLS PER JOB ──
job_skills = {
    "AI Engineer": ["Python", "TensorFlow", "PyTorch", "Deep Learning", "Machine Learning",
                    "NLP", "Computer Vision", "Keras", "Scikit-learn", "Neural Networks",
                    "OpenCV", "Huggingface", "BERT", "GPT", "Model Deployment"],

    "Data Scientist": ["Python", "R", "Statistics", "Pandas", "NumPy", "Matplotlib",
                       "Seaborn", "SQL", "Machine Learning", "Scikit-learn",
                       "Data Analysis", "Jupyter", "Hypothesis Testing", "Excel", "Tableau"],

    "Data Analyst": ["SQL", "Excel", "Power BI", "Tableau", "Data Visualization",
                     "Python", "Statistics", "Google Analytics", "Reporting",
                     "Business Intelligence", "Pivot Tables", "Looker", "KPI", "Dashboard"],

    "Software Engineer": ["Java", "Python", "C++", "JavaScript", "React", "Node.js",
                          "Git", "REST API", "Microservices", "Spring Boot",
                          "MySQL", "MongoDB", "Docker", "Agile", "Linux"],

    "Full Stack Developer": ["React", "Node.js", "JavaScript", "HTML", "CSS",
                             "MongoDB", "MySQL", "REST API", "Git", "TypeScript",
                             "Redux", "Express.js", "AWS", "Docker", "Figma"],

    "DevOps Engineer": ["Docker", "Kubernetes", "Jenkins", "AWS", "Azure",
                        "CI/CD", "Terraform", "Linux", "Git", "Ansible",
                        "Monitoring", "Bash", "Python", "GCP", "Nginx"],

    "Cloud Architect": ["AWS", "Azure", "GCP", "Terraform", "Kubernetes",
                        "Docker", "Cloud Security", "Networking", "Serverless",
                        "Lambda", "S3", "IAM", "Load Balancing", "Microservices", "Linux"],

    "Cybersecurity Analyst": ["Network Security", "Penetration Testing", "Firewall",
                               "SIEM", "Python", "Linux", "Ethical Hacking",
                               "Vulnerability Assessment", "Cryptography", "IDS/IPS",
                               "Wireshark", "Metasploit", "SOC", "Incident Response", "CISSP"],

    "Network Engineer": ["Cisco", "Networking", "TCP/IP", "Routing", "Switching",
                         "Firewall", "VPN", "Linux", "CCNA", "DNS",
                         "DHCP", "BGP", "OSPF", "Network Monitoring", "Wireshark"],

    "UI/UX Designer": ["Figma", "Adobe XD", "Sketch", "Wireframing", "Prototyping",
                       "User Research", "HTML", "CSS", "Usability Testing",
                       "Design Systems", "Canva", "Illustrator", "Photoshop", "Zeplin", "InVision"]
}

# ── GENERATE DATASET ──
rows = []
random.seed(42)

for job_title, skills_pool in job_skills.items():
    for _ in range(500):  # 500 samples per job = 5000 total
        # Pick 3-6 random skills from that job's skill pool
        n_skills = random.randint(3, 6)
        selected = random.sample(skills_pool, n_skills)

        # Add 0-2 random skills from other jobs (noise)
        other_skills = [s for j, sl in job_skills.items()
                        if j != job_title for s in sl]
        noise = random.sample(other_skills, random.randint(0, 2))
        all_skills = selected + noise
        random.shuffle(all_skills)

        rows.append({
            "title": job_title,
            "user_skills": ";".join(all_skills)
        })

df = pd.DataFrame(rows)
df = df.sample(frac=1, random_state=42).reset_index(drop=True)
df.to_csv("data/smart_jobs.csv", index=False)

print(f"Dataset created! Total rows: {len(df)}")
print(df["title"].value_counts())
print("\nSample data:")
print(df.head(5).to_string())