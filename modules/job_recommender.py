import pandas as pd


def load_job_roles():
    """Load job roles and their required skills."""

    return pd.read_csv("data/job_roles.csv")


def calculate_match_score(user_skills, required_skills):
    """Calculate how closely the user's skills match a job role."""

    if not required_skills:
        return 0

    matched_skills = set(user_skills) & set(required_skills)

    score = (len(matched_skills) / len(required_skills)) * 100

    return round(score, 2)


def recommend_job_roles(user_skills):
    """Recommend job roles based on the user's skills."""

    job_roles = load_job_roles()

    recommendations = []

    for _, row in job_roles.iterrows():

        required_skills = [
            skill.strip()
            for skill in row["required_skills"].split(",")
        ]

        score = calculate_match_score(
            user_skills,
            required_skills
        )

        recommendations.append({
            "job_role": row["job_role"],
            "match_score": score,
            "required_skills": required_skills
        })

    recommendations.sort(
        key=lambda x: x["match_score"],
        reverse=True
    )

    return recommendations
