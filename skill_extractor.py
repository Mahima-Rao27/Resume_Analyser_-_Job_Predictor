def extract_skills(text):
    # Common AIML skills to look for
    known_skills = [
        "python", "java", "c++", "r", "sql", "machine learning",
        "deep learning", "tensorflow", "pytorch", "keras", "scikit-learn",
        "pandas", "numpy", "matplotlib", "seaborn", "opencv", "nlp",
        "natural language processing", "bert", "transformers", "huggingface",
        "computer vision", "yolo", "docker", "kubernetes", "git", "github",
        "flask", "fastapi", "aws", "gcp", "azure", "mlflow", "airflow",
        "tableau", "power bi", "excel", "statistics", "data analysis",
        "neural network", "cnn", "rnn", "lstm", "random forest", "xgboost"
    ]

    text_lower = text.lower()
    found_skills = []

    for skill in known_skills:
        if skill in text_lower:
            found_skills.append(skill)

    return found_skills