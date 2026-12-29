# ============================================================
# CAREERLENS - INTERVIEW SESSION MANAGEMENT
# ============================================================

"""
CareerLens Interview Session Manager

This file manages the CURRENT interview session.

It does NOT communicate with Groq.

Responsibilities:
    - Create interview session
    - Store questions
    - Store answers
    - Track current question
    - Track interview status
    - Store evaluation
    - Store target role
    - Store resume skills
"""

# ============================================================
# CONSTANTS
# ============================================================

TOTAL_INTERVIEW_QUESTIONS = 10


# ============================================================
# INITIALIZE INTERVIEW
# ============================================================

def initialize_interview(
    target_role="",
    resume_skills=None
):
    """
    Create a fresh interview session.

    Previous interview questions are not stored here.
    Permanent question history is handled by groq_client.py.
    """

    if resume_skills is None:
        resume_skills = []

    return {

        # Current interview questions
        "questions": [],

        # Answers corresponding to questions
        "answers": [],

        # Current question
        "current_question": None,

        "current_question_number": 0,

        # Interview status
        "interview_started": False,

        "interview_completed": False,

        # Evaluation
        "evaluation": None,

        # Target role
        "target_role": target_role or "",

        # Resume skills
        "resume_skills": list(resume_skills),

    }


# ============================================================
# START INTERVIEW SESSION
# ============================================================

def start_interview_session(
    target_role,
    resume_skills=None
):
    """
    Create and start a new interview session.
    """

    session = initialize_interview(
        target_role=target_role,
        resume_skills=resume_skills
    )

    session["interview_started"] = True

    return session


# ============================================================
# ADD QUESTION
# ============================================================

def add_question(
    session,
    question
):
    """
    Add a question to the current interview.
    """

    if not question:
        return False

    question = str(question).strip()

    if not question:
        return False

    session["questions"].append(question)

    # Every question gets an empty answer initially
    session["answers"].append("")

    session["current_question"] = question

    session["current_question_number"] = (
        len(session["questions"])
    )

    return True


# ============================================================
# ADD ANSWER
# ============================================================

def add_answer(
    session,
    answer
):
    """
    Save the answer for the current question.
    """

    question_number = session.get(
        "current_question_number",
        0
    )

    if question_number <= 0:
        return False

    index = question_number - 1

    if index >= len(session["answers"]):
        return False

    if answer is None:
        answer = ""

    session["answers"][index] = str(answer)

    return True


# ============================================================
# GET CURRENT QUESTION
# ============================================================

def get_current_question(session):
    """
    Return the current interview question.
    """

    questions = session.get(
        "questions",
        []
    )

    number = session.get(
        "current_question_number",
        0
    )

    if number <= 0:
        return None

    index = number - 1

    if index >= len(questions):
        return None

    return questions[index]


# ============================================================
# GET CURRENT ANSWER
# ============================================================

def get_current_answer(session):
    """
    Return the answer for the current question.
    """

    answers = session.get(
        "answers",
        []
    )

    number = session.get(
        "current_question_number",
        0
    )

    if number <= 0:
        return ""

    index = number - 1

    if index >= len(answers):
        return ""

    return answers[index]


# ============================================================
# CHECK CURRENT ANSWER
# ============================================================

def has_current_answer(session):
    """
    Check whether the current question has an answer.
    """

    answer = get_current_answer(session)

    return bool(
        answer and answer.strip()
    )


# ============================================================
# CHECK IF ALL QUESTIONS ARE ANSWERED
# ============================================================

def all_questions_answered(session):
    """
    Check whether all 10 questions have answers.
    """

    questions = session.get(
        "questions",
        []
    )

    answers = session.get(
        "answers",
        []
    )

    if len(questions) != TOTAL_INTERVIEW_QUESTIONS:
        return False

    if len(answers) != TOTAL_INTERVIEW_QUESTIONS:
        return False

    for answer in answers:

        if not answer or not str(answer).strip():
            return False

    return True


# ============================================================
# CHECK INTERVIEW COMPLETION
# ============================================================

def is_interview_complete(session):
    """
    Determine whether the interview is complete.
    """

    questions = session.get(
        "questions",
        []
    )

    answers = session.get(
        "answers",
        []
    )

    if len(questions) < TOTAL_INTERVIEW_QUESTIONS:
        return False

    if len(answers) < TOTAL_INTERVIEW_QUESTIONS:
        return False

    for answer in answers[:TOTAL_INTERVIEW_QUESTIONS]:

        if not answer or not str(answer).strip():
            return False

    return True


# ============================================================
# COMPLETE INTERVIEW
# ============================================================

def complete_interview(
    session,
    evaluation=None
):
    """
    Mark the interview as completed.
    """

    session["interview_completed"] = True

    if evaluation is not None:
        session["evaluation"] = evaluation

    return session


# ============================================================
# GET INTERVIEW DATA
# ============================================================

def get_interview_data(session):
    """
    Return questions and answers in clean format.
    """

    questions = session.get(
        "questions",
        []
    )

    answers = session.get(
        "answers",
        []
    )

    data = []

    total = min(
        len(questions),
        len(answers)
    )

    for index in range(total):

        data.append({

            "question_number": index + 1,

            "question": questions[index],

            "answer": answers[index]

        })

    return data


# ============================================================
# RESET INTERVIEW
# ============================================================

def reset_interview(session):
    """
    Reset only the current interview.

    Target role and resume skills are preserved.
    Permanent question history is NOT deleted.
    """

    target_role = session.get(
        "target_role",
        ""
    )

    resume_skills = session.get(
        "resume_skills",
        []
    )

    return initialize_interview(
        target_role=target_role,
        resume_skills=resume_skills
    )