import pandas as pd

df = pd.read_csv("data/kaggle_jobs.csv", nrows=10)

# Show first 5 rows
print("=== FIRST 5 ROWS ===")
print(df[["title", "user_skills", "skills_required"]].to_string())

print("\n=== SAMPLE user_skills ===")
print(df["user_skills"].head(5).tolist())

print("\n=== SAMPLE skills_required ===")
print(df["skills_required"].head(5).tolist())

print("\n=== SAMPLE title ===")
print(df["title"].head(5).tolist())