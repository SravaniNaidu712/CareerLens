# ============================================================
# CAREERLENS - DYNAMIC RANDOM INTERVIEW SYSTEM
# ============================================================

import os
import json
import re
import random

from dotenv import load_dotenv
from groq import Groq


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY is missing. "
        "Please check your .env file."
    )


# ============================================================
# GROQ CLIENT
# ============================================================

client = Groq(
    api_key=api_key
)

MODEL_NAME = "openai/gpt-oss-20b"


# ============================================================
# QUESTION HISTORY FILE
# ============================================================

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

QUESTION_HISTORY_FILE = os.path.join(
    PROJECT_ROOT,
    "interview_question_history.json"
)


# ============================================================
# CREATE QUESTION HISTORY FILE
# ============================================================

def ensure_question_history_file():

    try:

        os.makedirs(
            PROJECT_ROOT,
            exist_ok=True
        )

        if not os.path.exists(
            QUESTION_HISTORY_FILE
        ):

            with open(
                QUESTION_HISTORY_FILE,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    {},
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            print(
                "✅ Created interview question history file:"
            )

            print(
                QUESTION_HISTORY_FILE
            )

    except Exception as e:

        print(
            "❌ Could not create "
            "interview_question_history.json:"
        )

        print(e)


# ============================================================
# CREATE FILE IMMEDIATELY
# ============================================================

ensure_question_history_file()


# ============================================================
# LOAD QUESTION HISTORY
# ============================================================

def load_question_history():

    ensure_question_history_file()

    try:

        with open(
            QUESTION_HISTORY_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        if isinstance(data, dict):
            return data

        return {}

    except json.JSONDecodeError:

        print(
            "⚠️ Question history JSON was invalid."
        )

        try:

            with open(
                QUESTION_HISTORY_FILE,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    {},
                    file,
                    indent=4,
                    ensure_ascii=False
                )

        except Exception as e:

            print(
                f"Could not reset history file: {e}"
            )

        return {}

    except Exception as e:

        print(
            f"❌ Question history loading error: {e}"
        )

        return {}


# ============================================================
# SAVE QUESTION HISTORY
# ============================================================

def save_question_history(history):

    try:

        os.makedirs(
            PROJECT_ROOT,
            exist_ok=True
        )

        with open(
            QUESTION_HISTORY_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                history,
                file,
                indent=4,
                ensure_ascii=False
            )

        print(
            "✅ Question history saved."
        )

        return True

    except Exception as e:

        print(
            f"❌ Question history saving error: {e}"
        )

        return False


# ============================================================
# NORMALIZE ROLE
# ============================================================

def normalize_role(role):

    if not role:
        return ""

    role = str(
        role
    ).lower().strip()

    role = role.replace(
        "_",
        " "
    )

    role = role.replace(
        "-",
        " "
    )

    role = " ".join(
        role.split()
    )

    return role


# ============================================================
# NORMALIZE QUESTION
# ============================================================

def normalize_question(question):

    if not question:
        return ""

    question = str(
        question
    ).lower().strip()

    # Remove question labels
    question = re.sub(
        r"^(question|q)\s*\d*\s*[:.)-]?\s*",
        "",
        question
    )

    # Remove punctuation
    question = re.sub(
        r"[^\w\s]",
        "",
        question
    )

    # Normalize spaces
    question = " ".join(
        question.split()
    )

    return question


# ============================================================
# QUESTION SIMILARITY
# ============================================================

def question_similarity(
    question1,
    question2
):

    q1 = normalize_question(
        question1
    )

    q2 = normalize_question(
        question2
    )

    if not q1 or not q2:
        return 0.0

    words1 = set(
        q1.split()
    )

    words2 = set(
        q2.split()
    )

    if not words1 or not words2:
        return 0.0

    intersection = words1.intersection(
        words2
    )

    union = words1.union(
        words2
    )

    if not union:
        return 0.0

    return (
        len(intersection)
        /
        len(union)
    )


# ============================================================
# CHECK DUPLICATE QUESTION
# ============================================================

def is_duplicate_question(
    question,
    previous_questions,
    similarity_threshold=0.55
):

    normalized_new = normalize_question(
        question
    )

    if not normalized_new:
        return True

    for previous in previous_questions:

        normalized_previous = (
            normalize_question(
                previous
            )
        )

        # Exact duplicate
        if (
            normalized_new
            ==
            normalized_previous
        ):
            return True

        similarity = question_similarity(
            question,
            previous
        )

        if similarity >= similarity_threshold:
            return True

    return False


# ============================================================
# ADD QUESTION TO HISTORY
# ============================================================

def add_question_to_history(
    target_role,
    question
):

    if not target_role or not question:
        return False

    history = load_question_history()

    role_key = normalize_role(
        target_role
    )

    if not role_key:
        return False

    if role_key not in history:
        history[role_key] = []

    # Save only unique questions
    if not is_duplicate_question(
        question,
        history[role_key],
        similarity_threshold=0.55
    ):

        history[role_key].append(
            question.strip()
        )

        return save_question_history(
            history
        )

    return True


# ============================================================
# GET ROLE QUESTION HISTORY
# ============================================================

def get_role_question_history(
    target_role
):

    history = load_question_history()

    role_key = normalize_role(
        target_role
    )

    return history.get(
        role_key,
        []
    )


# ============================================================
# INITIALIZE INTERVIEW
# ============================================================

def initialize_interview(
    target_role=None,
    resume_skills=None
):

    previous_questions = []

    if target_role:

        previous_questions = (
            get_role_question_history(
                target_role
            )
        )

    return {

        "questions": [],

        "answers": [],

        "current_question": None,

        "current_question_number": 0,

        "interview_started": False,

        "interview_completed": False,

        "evaluation": None,

        "previous_questions":
            previous_questions.copy(),

        "used_questions":
            previous_questions.copy(),

        "target_role":
            target_role or "",

        "resume_skills":
            resume_skills or []

    }


# ============================================================
# CLEAN AI QUESTION
# ============================================================

def clean_question(text):

    if not text:
        return ""

    text = str(
        text
    ).strip()

    # Remove code blocks
    text = re.sub(
        r"^```.*?\n",
        "",
        text,
        flags=re.DOTALL
    )

    text = text.replace(
        "```",
        ""
    ).strip()

    # Remove labels
    text = re.sub(
        r"^(question|q)\s*\d*\s*[:.)-]?\s*",
        "",
        text,
        flags=re.IGNORECASE
    )

    # Remove surrounding quotes
    if (
        len(text) >= 2
        and text[0] in "\"'"
        and text[-1] == text[0]
    ):

        text = text[1:-1]

    return text.strip()


# ============================================================
# VALIDATE QUESTION
# ============================================================

def is_valid_question(question):

    if not question:
        return False

    question = question.strip()

    # Length
    if len(question) < 30:
        return False

    if len(question) > 300:
        return False

    # Must end with question mark
    if not question.endswith("?"):
        return False

    # Exactly one question mark
    if question.count("?") != 1:
        return False

    # Question should not contain multiple tasks
    words = question.lower().split()

    if not words:
        return False

    # Incomplete endings
    incomplete_endings = [
        "and",
        "or",
        "how",
        "what",
        "why",
        "which",
        "the",
        "to",
        "for",
        "with",
        "is",
        "are",
        "can",
        "of"
    ]

    last_word = (
        question
        .lower()
        .rstrip(" .?!")
        .split()[-1]
    )

    if last_word in incomplete_endings:
        return False

    return True


# ============================================================
# BUILD PREVIOUS QUESTION TEXT
# ============================================================

def build_previous_question_text(
    previous_questions,
    max_questions=100
):

    if not previous_questions:
        return "None"

    selected_questions = (
        previous_questions[-max_questions:]
    )

    return "\n".join(
        [
            f"{index + 1}. {question}"
            for index, question
            in enumerate(
                selected_questions
            )
        ]
    )


# ============================================================
# RANDOM TOPIC STRATEGIES
# ============================================================

def get_topic_strategy(
    question_number
):

    strategies = [

        "Focus on a fundamental technical concept.",

        "Focus on a practical workplace situation.",

        "Focus on troubleshooting a data problem.",

        "Focus on interpreting analytical results.",

        "Focus on a realistic business scenario.",

        "Focus on choosing between two techniques.",

        "Focus on data quality or validation.",

        "Focus on explaining a technical concept simply.",

        "Focus on decision-making using data.",

        "Focus on applying a skill to a realistic workplace task.",

        "Focus on improving an analytical workflow.",

        "Focus on communicating findings to a non-technical stakeholder.",

        "Focus on investigating an unexpected result.",

        "Focus on choosing an appropriate tool or approach.",

        "Focus on solving a realistic entry-level job problem.",

        "Focus on debugging or finding the cause of an issue.",

        "Focus on interpreting a dashboard or report.",

        "Focus on comparing different analytical approaches.",

        "Focus on handling an ambiguous business requirement.",

        "Focus on validating whether an analytical result is trustworthy."

    ]

    return random.choice(
        strategies
    )


# ============================================================
# DIFFICULTY
# ============================================================

def get_difficulty(
    question_number
):

    if question_number <= 2:

        return (
            "Basic",
            """
Ask a simple entry-level question.
Focus on fundamental concepts.
The candidate should be able to answer clearly.
"""
        )

    elif question_number <= 5:

        return (
            "Moderate",
            """
Ask a moderate beginner-friendly question.
Use practical concepts and simple workplace situations.
"""
        )

    elif question_number <= 8:

        return (
            "Intermediate",
            """
Ask an intermediate practical question.
Use a realistic workplace scenario.
Require some reasoning.
"""
        )

    else:

        return (
            "Advanced",
            """
Ask an advanced but entry-level-job-appropriate question.
Use reasoning, troubleshooting, interpretation,
or a practical workplace scenario.
"""
        )


# ============================================================
# GENERATE INTERVIEW QUESTION
# ============================================================

def generate_interview_question(
    target_role,
    resume_skills,
    previous_questions=None
):

    if previous_questions is None:
        previous_questions = []

    # --------------------------------------------------------
    # LOAD PERMANENT HISTORY
    # --------------------------------------------------------

    stored_questions = (
        get_role_question_history(
            target_role
        )
    )

    # --------------------------------------------------------
    # COMBINE PERMANENT + CURRENT INTERVIEW QUESTIONS
    # --------------------------------------------------------

    all_previous_questions = []

    combined_history = (
        stored_questions
        +
        previous_questions
    )

    for question in combined_history:

        if not is_duplicate_question(
            question,
            all_previous_questions,
            similarity_threshold=0.90
        ):

            all_previous_questions.append(
                question
            )

    # --------------------------------------------------------
    # QUESTION NUMBER
    # --------------------------------------------------------

    question_number = (
        len(previous_questions) + 1
    )

    if question_number > 10:
        question_number = 10

    # --------------------------------------------------------
    # DIFFICULTY
    # --------------------------------------------------------

    difficulty, difficulty_instruction = (
        get_difficulty(
            question_number
        )
    )

    # --------------------------------------------------------
    # RANDOM TOPIC
    # --------------------------------------------------------

    topic_strategy = (
        get_topic_strategy(
            question_number
        )
    )

    # --------------------------------------------------------
    # PREVIOUS QUESTIONS
    # --------------------------------------------------------

    previous_text = (
        build_previous_question_text(
            all_previous_questions
        )
    )

    # --------------------------------------------------------
    # RESUME SKILLS
    # --------------------------------------------------------

    if resume_skills:

        skills_text = ", ".join(
            [
                str(skill)
                for skill in resume_skills
                if skill
            ]
        )

    else:

        skills_text = (
            "No specific resume skills provided."
        )

    # --------------------------------------------------------
    # RANDOM SEED INSTRUCTION
    # --------------------------------------------------------

    random_styles = [

        "conceptual",

        "scenario-based",

        "troubleshooting",

        "practical",

        "business-oriented",

        "comparison",

        "interpretation",

        "decision-making",

        "data-quality",

        "communication",

        "problem-solving"

    ]

    selected_style = random.choice(
        random_styles
    )

    # ========================================================
    # PROMPT
    # ========================================================

    prompt = f"""

You are a professional technical interviewer.

You are conducting a FRESH interview for an
entry-level candidate.

TARGET ROLE:
{target_role}

CANDIDATE RESUME SKILLS:
{skills_text}

QUESTION NUMBER:
{question_number} of 10

DIFFICULTY:
{difficulty}

{difficulty_instruction}

RANDOM QUESTION STYLE:
{selected_style}

RANDOM TOPIC DIRECTION:
{topic_strategy}

PREVIOUS QUESTIONS:
{previous_text}

IMPORTANT GOAL:

Generate a completely NEW interview question.

The question must feel different from questions
asked in previous interviews.

DO NOT:

- repeat a previous question
- paraphrase a previous question
- ask the same concept with different wording
- repeatedly ask about the same skill
- repeatedly use "What is..."
- copy the structure of previous questions
- combine multiple questions
- ask unrelated questions

Instead:

- randomly choose a relevant topic
- randomly vary the question style
- use the candidate's resume skills when appropriate
- use the target role
- vary between technical, practical, scenario,
  troubleshooting, interpretation and business questions
- prefer realistic workplace situations
- make the question suitable for an entry-level candidate
- test a concept that has not already been tested
- make every retake feel different

RULES:

1. Generate exactly ONE question.
2. Return ONLY the question.
3. End with '?'.
4. Ask only ONE thing.
5. Do not combine multiple tasks.
6. Do not provide an answer.
7. Do not provide an explanation.
8. Do not use markdown.
9. Keep it concise.
10. Use the target role.
11. Use resume skills where appropriate.
12. Avoid all previous concepts.
13. Vary question structure.
14. Vary question style.
15. Vary the technical topic.
16. Do not repeatedly ask "What is".
17. Do not test a previously tested concept.
18. Make the question useful for interview preparation.

"""


    # ========================================================
    # MULTIPLE ATTEMPTS
    # ========================================================

    for attempt in range(7):

        try:

            response = (
                client.chat.completions.create(

                    model=MODEL_NAME,

                    messages=[

                        {
                            "role": "system",

                            "content": """
You are a professional technical interviewer.

Your job is to generate unique,
high-quality interview questions.

Never repeat previous questions.

Never paraphrase previous questions.

Never test the same concept twice.

Return exactly one question.
"""
                        },

                        {
                            "role": "user",

                            "content": prompt
                        }

                    ],

                    temperature=1.0,

                    max_tokens=150

                )
            )

            question = (
                response
                .choices[0]
                .message
                .content
            )

            question = clean_question(
                question
            )

            # ------------------------------------------------
            # VALIDATE
            # ------------------------------------------------

            if not is_valid_question(
                question
            ):

                print(
                    "⚠️ Generated question failed validation."
                )

                continue

            # ------------------------------------------------
            # DUPLICATE CHECK
            # ------------------------------------------------

            if is_duplicate_question(
                question,
                all_previous_questions,
                similarity_threshold=0.55
            ):

                print(
                    "⚠️ Generated question was too similar."
                )

                prompt += """

IMPORTANT:
The generated question was rejected.

Generate a completely different question.

Change:
- topic
- concept
- wording
- question structure
- question style

Do not rephrase an existing question.
"""

                continue

            # ------------------------------------------------
            # SAVE PERMANENTLY
            # ------------------------------------------------

            saved = add_question_to_history(
                target_role,
                question
            )

            if saved:

                print(
                    f"✅ New question saved for role: "
                    f"{target_role}"
                )

            return question

        except Exception as e:

            print(
                f"❌ Groq question generation error: {e}"
            )

    # ========================================================
    # FALLBACK
    # ========================================================

    return get_dynamic_fallback_question(
        target_role,
        question_number,
        all_previous_questions
    )


# ============================================================
# FALLBACK QUESTIONS
# ============================================================

def get_dynamic_fallback_question(
    target_role,
    question_number,
    previous_questions
):

    fallback_questions = [

        f"How would you explain the main responsibility of a {target_role} to someone unfamiliar with the role?",

        "Why is data cleaning important before performing analysis?",

        "How would you handle missing values in a dataset?",

        "How would you identify duplicate records in a dataset?",

        "How would you check whether a dataset is suitable for analysis?",

        "How would you identify an unusual value in a dataset?",

        "How would you decide which chart is appropriate for comparing categories?",

        "How would you explain an unexpected trend in a dataset to a manager?",

        "How would you investigate a sudden decrease in sales shown on a dashboard?",

        "If two reports show different revenue values, how would you investigate the difference?",

        "How would you verify that an analytical result is reliable?",

        "What could cause a dashboard to display an incorrect business metric?",

        "How would you investigate a sudden change in a key performance indicator?",

        "How would you determine whether an outlier is a data error or a genuine observation?",

        "How would you approach analyzing a dataset when the business requirement is unclear?",

        "How would you explain a technical analytical finding to a non-technical stakeholder?",

        "How would you decide which data visualization would best communicate a business trend?",

        "How would you investigate a dashboard that suddenly stopped showing updated data?",

        "How would you validate data before presenting an important report to management?",

        "How would you approach a data analysis task when the available dataset contains inconsistent values?"

    ]

    # Randomize fallback order
    random.shuffle(
        fallback_questions
    )

    for fallback in fallback_questions:

        if not is_duplicate_question(
            fallback,
            previous_questions,
            similarity_threshold=0.55
        ):

            add_question_to_history(
                target_role,
                fallback
            )

            return fallback

    # --------------------------------------------------------
    # Last resort
    # --------------------------------------------------------

    emergency_questions = [

        f"How would you approach a new analytical task as a {target_role}?",

        f"What would you check first when starting an unfamiliar task as a {target_role}?",

        f"How would you organize your approach to a new problem as a {target_role}?"

    ]

    random.shuffle(
        emergency_questions
    )

    for emergency_question in emergency_questions:

        if not is_duplicate_question(
            emergency_question,
            previous_questions,
            similarity_threshold=0.40
        ):

            add_question_to_history(
                target_role,
                emergency_question
            )

            return emergency_question

    return (
        f"How would you approach a new "
        f"analytical task as a {target_role}?"
    )


# ============================================================
# START INTERVIEW
# ============================================================

def start_interview(
    target_role,
    resume_skills
):

    session = initialize_interview(
        target_role,
        resume_skills
    )

    session["interview_started"] = True

    question = generate_interview_question(
        target_role,
        resume_skills,
        session["questions"]
    )

    session["questions"].append(
        question
    )

    session["answers"].append(
        ""
    )

    session["current_question"] = (
        question
    )

    session["current_question_number"] = 1

    return session


# ============================================================
# GENERATE NEXT QUESTION
# ============================================================

def generate_next_question(
    session,
    target_role,
    resume_skills
):

    previous_questions = (
        session.get(
            "questions",
            []
        )
    )

    question = generate_interview_question(
        target_role,
        resume_skills,
        previous_questions
    )

    session["questions"].append(
        question
    )

    session["answers"].append(
        ""
    )

    session["current_question"] = (
        question
    )

    session["current_question_number"] = (
        len(session["questions"])
    )

    return question


# ============================================================
# ADD ANSWER
# ============================================================

def add_interview_answer(
    session,
    answer
):

    if answer is None:
        answer = ""

    session["answers"].append(
        str(answer)
    )


# ============================================================
# CHECK COMPLETION
# ============================================================

def is_interview_complete(
    session
):

    questions = session.get(
        "questions",
        []
    )

    answers = session.get(
        "answers",
        []
    )

    if len(questions) < 10:
        return False

    if len(answers) < 10:
        return False

    return all(
        str(answer).strip()
        for answer in answers[:10]
    )


# ============================================================
# EVALUATE INTERVIEW
# ============================================================

def evaluate_interview(
    target_role,
    questions,
    answers
):

    qa_data = []

    total = min(
        len(questions),
        len(answers)
    )

    for i in range(total):

        qa_data.append({

            "question":
                questions[i],

            "answer":
                answers[i]

        })

    prompt = f"""

You are an expert interviewer evaluating
an entry-level {target_role} candidate.

Questions and answers:

{json.dumps(
    qa_data,
    indent=2,
    ensure_ascii=False
)}

For every question provide:

- score out of 10
- short feedback
- skill/topic that needs improvement

Then provide:

- overall score out of 10
- strengths
- areas to improve
- interview summary
- recommended skills

Return ONLY valid JSON.

Use exactly this structure:

{{
    "question_results": [
        {{
            "question_number": 1,
            "score": 0,
            "feedback": "",
            "skill_gap": ""
        }}
    ],
    "overall_score": 0,
    "strengths": [],
    "areas_to_improve": [],
    "interview_summary": "",
    "recommended_skills": []
}}

Rules:

1. Score every answer independently.
2. Do not give every answer the same score.
3. Consider correctness.
4. Consider practical understanding.
5. Consider clarity.
6. Identify actual skill gaps.
7. Do not invent information.
8. Base feedback only on the candidate's answers.
9. Keep scores realistic.
10. Return valid JSON only.
"""

    try:

        response = (
            client.chat.completions.create(

                model=MODEL_NAME,

                messages=[

                    {
                        "role": "system",

                        "content":
                        "You are an expert interview evaluator. Return only valid JSON."
                    },

                    {
                        "role": "user",

                        "content": prompt
                    }

                ],

                temperature=0.2,

                max_tokens=3000

            )
        )

        result = (
            response
            .choices[0]
            .message
            .content
            .strip()
        )

        # Remove markdown code fences
        result = re.sub(
            r"```json",
            "",
            result,
            flags=re.IGNORECASE
        )

        result = result.replace(
            "```",
            ""
        ).strip()

        evaluation = json.loads(
            result
        )

        return evaluation

    except Exception as e:

        print(
            f"❌ Interview evaluation error: {e}"
        )

        return {

            "question_results": [],

            "overall_score": 0,

            "strengths": [],

            "areas_to_improve": [],

            "interview_summary":
                "The interview could not be evaluated.",

            "recommended_skills": []

        }


# ============================================================
# FORMAT EVALUATION
# ============================================================

def format_evaluation(
    evaluation
):

    if not evaluation:

        return (
            "⚠️ No evaluation available."
        )

    output = ""

    question_results = (
        evaluation.get(
            "question_results",
            []
        )
    )

    for result in question_results:

        number = result.get(
            "question_number",
            0
        )

        score = result.get(
            "score",
            0
        )

        feedback = result.get(
            "feedback",
            ""
        )

        skill_gap = result.get(
            "skill_gap",
            ""
        )

        output += (
            f"**QUESTION {number} SCORE:** "
            f"{score}/10\n\n"
        )

        output += (
            f"**FEEDBACK:** "
            f"{feedback}\n\n"
        )

        if skill_gap:

            output += (
                f"**SKILL TO IMPROVE:** "
                f"{skill_gap}\n\n"
            )

    overall_score = (
        evaluation.get(
            "overall_score",
            0
        )
    )

    output += "---\n\n"

    output += (
        f"## 🏆 OVERALL SCORE: "
        f"{overall_score}/10\n\n"
    )

    strengths = (
        evaluation.get(
            "strengths",
            []
        )
    )

    if strengths:

        output += (
            "### 💪 STRENGTHS\n\n"
        )

        for item in strengths:

            output += (
                f"- {item}\n"
            )

        output += "\n"

    improvements = (
        evaluation.get(
            "areas_to_improve",
            []
        )
    )

    if improvements:

        output += (
            "### 📈 AREAS TO IMPROVE\n\n"
        )

        for item in improvements:

            output += (
                f"- {item}\n"
            )

        output += "\n"

    summary = (
        evaluation.get(
            "interview_summary",
            ""
        )
    )

    if summary:

        output += (
            "### 📝 INTERVIEW SUMMARY\n\n"
        )

        output += (
            summary + "\n\n"
        )

    recommended = (
        evaluation.get(
            "recommended_skills",
            []
        )
    )

    if recommended:

        output += (
            "### 🎯 RECOMMENDED SKILLS\n\n"
        )

        for skill in recommended:

            output += (
                f"- {skill}\n"
            )

    return output


# ============================================================
# GET COMPLETE HISTORY
# ============================================================

def get_interview_history():

    return load_question_history()


# ============================================================
# CLEAR ROLE HISTORY
# ============================================================

def clear_role_question_history(
    target_role
):

    history = load_question_history()

    role_key = normalize_role(
        target_role
    )

    if role_key in history:

        del history[role_key]

        save_question_history(
            history
        )

        return True

    return False


# ============================================================
# CLEAR ALL HISTORY
# ============================================================

def clear_all_question_history():

    try:

        if os.path.exists(
            QUESTION_HISTORY_FILE
        ):

            os.remove(
                QUESTION_HISTORY_FILE
            )

        ensure_question_history_file()

        return True

    except Exception as e:

        print(
            f"❌ Could not clear question history: {e}"
        )

        return False


# ============================================================
# DEBUG FUNCTION
# ============================================================

def get_question_history_file_path():

    return QUESTION_HISTORY_FILE
