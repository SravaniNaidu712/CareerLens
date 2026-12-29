# Skills that CareerLens can identify from resumes

SKILLS = [
    "Python",
    "SQL",
    "Excel",
    "Power BI",
    "Tableau",
    "Java",
    "C",
    "C++",
    "JavaScript",
    "HTML",
    "CSS",
    "React",
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Seaborn",
    "Scikit-learn",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Analysis",
    "Data Visualization",
    "Statistics",
    "Communication",
    "Leadership",
    "Problem Solving",
    "Git",
    "GitHub",
    "AWS",
    "Azure",
]


def extract_skills(resume_text):
    """
    Extract skills mentioned in the resume text.
    """

    resume_text_lower = resume_text.lower()

    extracted_skills = []

    for skill in SKILLS:
        if skill.lower() in resume_text_lower:
            extracted_skills.append(skill)

    return extracted_skills
