def calculate_skill_gap(user_skills, required_skills):
    """
    Compare the user's skills with the skills required
    for the selected job role.
    """

    # Convert both lists to lowercase for comparison
    user_skills_lower = {
        skill.strip().lower()
        for skill in user_skills
    }

    required_skills_lower = {
        skill.strip().lower()
        for skill in required_skills
    }

    # Skills the user already has
    matched_skills = [
        skill for skill in required_skills
        if skill.strip().lower() in user_skills_lower
    ]

    # Skills the user is missing
    missing_skills = [
        skill for skill in required_skills
        if skill.strip().lower() not in user_skills_lower
    ]

    return matched_skills, missing_skills
