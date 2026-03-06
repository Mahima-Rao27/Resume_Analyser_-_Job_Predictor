JOB_SKILLS = {
    "AI Engineer": ["python", "tensorflow", "pytorch", "deep learning",
                    "machine learning", "nlp", "computer vision",
                    "keras", "scikit-learn", "huggingface"],

    "Data Scientist": ["python", "r", "statistics", "pandas", "numpy",
                       "matplotlib", "sql", "machine learning",
                       "scikit-learn", "jupyter"],

    "Data Analyst": ["sql", "excel", "power bi", "tableau",
                     "data visualization", "python", "statistics",
                     "reporting", "business intelligence", "dashboard"],

    "Software Engineer": ["java", "python", "c++", "javascript", "react",
                          "node.js", "git", "rest api", "mysql",
                          "docker"],

    "Full Stack Developer": ["react", "node.js", "javascript", "html",
                             "css", "mongodb", "mysql", "rest api",
                             "git", "typescript"],

    "DevOps Engineer": ["docker", "kubernetes", "jenkins", "aws",
                        "azure", "ci/cd", "terraform", "linux",
                        "git", "ansible"],

    "Cloud Architect": ["aws", "azure", "gcp", "terraform", "kubernetes",
                        "docker", "cloud security", "networking",
                        "serverless", "linux"],

    "Cybersecurity Analyst": ["network security", "penetration testing",
                               "firewall", "python", "linux",
                               "ethical hacking", "cryptography",
                               "wireshark", "soc", "incident response"],

    "Network Engineer": ["cisco", "networking", "tcp/ip", "routing",
                         "switching", "firewall", "vpn", "linux",
                         "ccna", "dns"],

    "UI/UX Designer": ["figma", "adobe xd", "wireframing", "prototyping",
                       "user research", "html", "css",
                       "usability testing", "canva", "illustrator"],

    "Machine Learning Engineer": ["python", "machine learning", "tensorflow",
                                   "scikit-learn", "deep learning", "sql",
                                   "git", "docker", "statistics"],

    "Prompt Engineer": ["llm", "gpt", "langchain", "python", "rag",
                        "prompt", "openai", "fine tuning", "huggingface"],

    "MLOps Engineer": ["docker", "kubernetes", "mlflow", "aws",
                       "python", "fastapi", "ci/cd", "airflow"],

    "Data Engineer": ["python", "sql", "spark", "airflow", "etl",
                      "kafka", "aws", "bigquery"]
}

def get_skill_gap(user_skills, target_job):
    required = JOB_SKILLS.get(target_job, [])
    user_lower = [s.lower() for s in user_skills]

    have = [s for s in required if s in user_lower]
    missing = [s for s in required if s not in user_lower]

    match_pct = round((len(have) / len(required)) * 100) if required else 0

    return have, missing, match_pct