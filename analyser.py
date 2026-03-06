def score_resume(skills, summary, projects, certs, experience):
    score = 0

    # Score based on number of skills
    score += min(len(skills) * 8, 30)

    # Score based on summary length
    if len(summary) > 200:
        score += 20
    elif len(summary) > 50:
        score += 10

    # Score based on projects
    if len(projects) > 150:
        score += 25
    elif len(projects) > 30:
        score += 12

    # Score based on certifications
    if len(certs) > 20:
        score += 15

    # Score based on experience
    if len(experience) > 100:
        score += 10

    return min(score, 100)