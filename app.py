# ============================================================
# CAREERLENS - MAIN STREAMLIT APPLICATION
# ============================================================

import streamlit as st
from pathlib import Path
import html

from modules.resume_parser import extract_resume_text
from modules.skill_extractor import extract_skills

from modules.groq_client import (
    generate_interview_question,
    evaluate_interview,
    format_evaluation
)

from modules.interview import (
    initialize_interview,
    add_question,
    TOTAL_INTERVIEW_QUESTIONS
)

from modules.learning_recommendations import (
    combine_learning_skills
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="CareerLens",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# LOAD CSS
# ============================================================

def load_css():

    css_path = Path(__file__).parent / "style.css"

    if not css_path.exists():

        st.error(
            "style.css was not found.\n\n"
            f"Expected location: {css_path}"
        )

        return

    try:

        with open(
            css_path,
            "r",
            encoding="utf-8"
        ) as f:

            css = f.read()

        # Use st.html instead of st.markdown
        # so CSS is handled as actual HTML/CSS.
        st.html(
            f"""
            <style>
            {css}
            </style>
            """
        )

    except Exception as e:

        st.error(
            f"Could not load style.css: {e}"
        )


load_css()


# ============================================================
# HELPER FUNCTION FOR HTML
# ============================================================

def render_html(content):

    """
    Render custom HTML using Streamlit's HTML renderer.

    This prevents HTML from appearing as visible text
    in the browser.
    """

    st.html(content)


# ============================================================
# SESSION STATE DEFAULTS
# ============================================================

defaults = {

    "resume_text": "",
    "skills": [],

    "recommendations": [],
    "selected_role": "",

    "matched_skills": [],
    "missing_skills": [],

    "interview_questions": [],
    "interview_answers": [],
    "current_question": 0,

    "interview_started": False,
    "interview_completed": False,
    "interview_evaluation": None,

    "learning_recommendations": [],

    "interview_session": None
}


for key, value in defaults.items():

    if key not in st.session_state:

        st.session_state[key] = value


# ============================================================
# HERO HEADER
# ============================================================

render_html(
    """
    <div class="hero-section">

        <div class="hero-icon">
            🎯
        </div>

        <div class="hero-title">
            CareerLens
        </div>

        <div class="hero-subtitle">
            Your AI-powered career assistant
        </div>

        <div class="hero-description">
            Discover your skills, find suitable career roles,
            identify skill gaps, practice AI-powered interviews,
            and receive personalized learning recommendations.
        </div>

    </div>
    """
)


# ============================================================
# RESUME ANALYSIS
# ============================================================

render_html(
    """
    <div class="section-title">
        📄 Resume Analysis
    </div>
    """
)

st.write(
    "Upload your resume in PDF or DOCX format "
    "to begin your CareerLens analysis."
)


uploaded_file = st.file_uploader(
    "Choose your resume",
    type=["pdf", "docx"],
    key="resume_uploader"
)


# ============================================================
# RESUME UPLOAD
# ============================================================

if uploaded_file is not None:

    safe_filename = html.escape(
        uploaded_file.name
    )

    render_html(
        f"""
        <div class="upload-success">
            <b>{safe_filename}</b>
            uploaded successfully!
        </div>
        """
    )

    if st.button(
        "Analyze Resume",
        key="analyze_resume",
        use_container_width=True
    ):

        with st.spinner(
            "Reading and analyzing your resume..."
        ):

            resume_text = extract_resume_text(
                uploaded_file
            )

        if resume_text:

            st.session_state.resume_text = resume_text

            st.success(
                "Resume analyzed successfully!"
            )

            with st.spinner(
                "Identifying your skills..."
            ):

                skills = extract_skills(
                    resume_text
                )

            st.session_state.skills = (
                skills if skills else []
            )


            # =================================================
            # EXTRACTED RESUME
            # =================================================

            render_html(
                """
                <div class="section-title">
                    📋 Extracted Resume Text
                </div>
                """
            )

            st.text_area(
                "Resume Content",
                resume_text,
                height=300,
                key="resume_content_display"
            )


            # =================================================
            # SKILLS
            # =================================================

            render_html(
                """
                <div class="section-title">
                    🧠 Skills Identified
                </div>
                """
            )

            if skills:

                st.write(
                    "CareerLens identified the following "
                    "skills from your resume:"
                )

                skill_columns = st.columns(3)

                for index, skill in enumerate(skills):

                    safe_skill = html.escape(
                        str(skill)
                    )

                    with skill_columns[
                        index % 3
                    ]:

                        render_html(
                            f"""
                            <div class="skill-card">
                                <span>✓</span>
                                {safe_skill}
                            </div>
                            """
                        )

            else:

                st.info(
                    "No matching skills were identified."
                )


# ============================================================
# WELCOME SCREEN
# ============================================================

if not st.session_state.skills:

    render_html(
        """
        <div class="welcome-card">

            <div class="welcome-icon">
                🚀
            </div>

            <div class="welcome-title">
                Welcome to CareerLens
            </div>

            <div class="welcome-text">
                Upload and analyze your resume to discover
                your skills, recommended career roles,
                skill gaps, interview preparation and
                personalized learning resources.
            </div>

        </div>
        """
    )


    # =========================================================
    # FEATURES
    # =========================================================

    render_html(
        """
        <div class="section-title">
            🚀 CareerLens Features
        </div>
        """
    )


    col1, col2, col3 = st.columns(3)


    with col1:

        render_html(
            """
            <div class="feature-card">

                <div class="feature-icon">
                    📄
                </div>

                <div class="feature-title">
                    Resume Analysis
                </div>

                <div class="feature-text">
                    Extract important skills and
                    strengths from your resume.
                </div>

            </div>
            """
        )


    with col2:

        render_html(
            """
            <div class="feature-card">

                <div class="feature-icon">
                    🎯
                </div>

                <div class="feature-title">
                    Job Matching
                </div>

                <div class="feature-text">
                    Discover career roles based
                    on your current skills.
                </div>

            </div>
            """
        )


    with col3:

        render_html(
            """
            <div class="feature-card">

                <div class="feature-icon">
                    🎤
                </div>

                <div class="feature-title">
                    AI Interview
                </div>

                <div class="feature-text">
                    Practice interviews and receive
                    AI-powered feedback.
                </div>

            </div>
            """
        )


    # =========================================================
    # FOOTER
    # =========================================================

    render_html(
        """
        <div class="footer">

            🎯 <b>CareerLens</b><br>

            AI-powered career guidance

        </div>
        """
    )

    st.stop()


# ============================================================
# JOB ROLE RECOMMENDATIONS
# ============================================================

st.divider()


render_html(
    """
    <div class="section-title">
        🎯 Recommended Job Roles
    </div>
    """
)


job_roles = {

    "Data Analyst": [
        "Python",
        "SQL",
        "Excel",
        "Power BI",
        "Tableau",
        "Statistics",
        "Data Analysis",
        "Data Visualization"
    ],

    "Business Analyst": [
        "SQL",
        "Excel",
        "Power BI",
        "Business Analysis",
        "Data Analysis",
        "Communication",
        "Problem Solving"
    ],

    "Power BI Developer": [
        "Power BI",
        "DAX",
        "SQL",
        "Data Modeling",
        "Power Query",
        "Data Visualization"
    ],

    "Data Scientist": [
        "Python",
        "SQL",
        "Pandas",
        "NumPy",
        "Statistics",
        "Machine Learning",
        "Data Analysis",
        "Data Visualization"
    ],

    "BI Analyst": [
        "Power BI",
        "SQL",
        "Excel",
        "DAX",
        "Data Visualization",
        "Data Analysis"
    ]
}


# ============================================================
# ROLE MATCHING
# ============================================================

user_skills_lower = [

    str(skill).lower().strip()

    for skill in st.session_state.skills

    if skill
]


role_results = []


for role, required_skills in job_roles.items():

    matched = []
    missing = []


    for required in required_skills:

        required_lower = required.lower()

        found = False


        for user_skill in user_skills_lower:

            if (
                required_lower in user_skill
                or
                user_skill in required_lower
            ):

                found = True
                break


        if found:

            matched.append(required)

        else:

            missing.append(required)


    percentage = (
        len(matched)
        /
        len(required_skills)
        *
        100
    )


    role_results.append(
        {
            "job_role": role,
            "match_percentage": round(
                percentage
            ),
            "required_skills": required_skills,
            "matched_skills": matched,
            "missing_skills": missing
        }
    )


role_results.sort(
    key=lambda x: x["match_percentage"],
    reverse=True
)


st.session_state.recommendations = role_results


# ============================================================
# ROLE CARDS
# ============================================================

role_columns = st.columns(2)


for index, result in enumerate(role_results):

    role = result["job_role"]

    percentage = result["match_percentage"]

    matched = result["matched_skills"]

    safe_role = html.escape(
        str(role)
    )


    with role_columns[
        index % 2
    ]:

        render_html(
            f"""
            <div class="role-card">

                <div class="role-name">
                    🎯 {safe_role}
                </div>

                <div class="match-score">
                    {percentage}%
                </div>

                <div class="match-label">
                    Skill Match
                </div>

            </div>
            """
        )


        st.progress(
            percentage / 100
        )


        if matched:

            st.caption(
                "Matched skills: "
                + ", ".join(matched)
            )

        else:

            st.caption(
                "No matching skills"
            )


# ============================================================
# TARGET ROLE
# ============================================================

render_html(
    """
    <div class="section-title">
        🎯 Select Your Target Role
    </div>
    """
)


role_names = [

    result["job_role"]

    for result in role_results
]


selected_role = st.selectbox(

    "Choose the role you want to prepare for:",

    role_names,

    key="target_role_selector"
)


# ============================================================
# ROLE CHANGE
# ============================================================

if (
    st.session_state.selected_role
    and
    st.session_state.selected_role
    !=
    selected_role
):

    st.session_state.interview_questions = []

    st.session_state.interview_answers = []

    st.session_state.current_question = 0

    st.session_state.interview_started = False

    st.session_state.interview_completed = False

    st.session_state.interview_evaluation = None

    st.session_state.interview_session = None

    st.session_state.learning_recommendations = []


st.session_state.selected_role = selected_role


selected_job = next(

    (
        result

        for result in role_results

        if result["job_role"] == selected_role
    ),

    None
)


# ============================================================
# SKILL GAP ANALYSIS
# ============================================================

if selected_job:

    st.divider()


    render_html(
        """
        <div class="section-title">
            📊 Skill Gap Analysis
        </div>
        """
    )


    matched_skills = selected_job[
        "matched_skills"
    ]


    missing_skills = selected_job[
        "missing_skills"
    ]


    st.session_state.matched_skills = (
        matched_skills
    )


    st.session_state.missing_skills = (
        missing_skills
    )


    col1, col2 = st.columns(2)


    # =========================================================
    # MATCHED
    # =========================================================

    with col1:

        render_html(
            """
            <div class="skill-section-header matched-header">
                ✅ Skills You Have
            </div>
            """
        )


        if matched_skills:

            for skill in matched_skills:

                safe_skill = html.escape(
                    str(skill)
                )

                render_html(
                    f"""
                    <div class="matched-skill">
                        ✓ {safe_skill}
                    </div>
                    """
                )

        else:

            st.info(
                "No matching skills found."
            )


    # =========================================================
    # MISSING
    # =========================================================

    with col2:

        render_html(
            """
            <div class="skill-section-header missing-header">
                📚 Skills to Develop
            </div>
            """
        )


        if missing_skills:

            for skill in missing_skills:

                safe_skill = html.escape(
                    str(skill)
                )

                render_html(
                    f"""
                    <div class="missing-skill">
                        + {safe_skill}
                    </div>
                    """
                )

        else:

            st.success(
                "You have all the listed skills "
                "for this role!"
            )


# ============================================================
# AI INTERVIEW PREPARATION
# ============================================================

st.divider()


render_html(
    """
    <div class="section-title">
        🎤 AI Interview Preparation
    </div>
    """
)


st.write(
    f"Practice a personalized "
    f"{TOTAL_INTERVIEW_QUESTIONS}-question interview "
    f"generated by Groq AI."
)


render_html(
    """
    <div class="interview-info">

        <b>💡 Interview Format</b>

        <p>
            Questions progress from
            <b>Basic → Moderate → Intermediate → Advanced</b>.
            Topics and question styles change dynamically,
            while previous questions are remembered to
            reduce repetition.
        </p>

    </div>
    """
)


safe_selected_role = html.escape(
    str(selected_role)
)


render_html(
    f"""
    <div class="target-role">
        🎯 Target Role:
        <b>{safe_selected_role}</b>
    </div>
    """
)


# ============================================================
# START INTERVIEW
# ============================================================

if not st.session_state.interview_started:

    if st.button(
        "🚀 Start 10-Question Interview",
        key="start_interview",
        use_container_width=True
    ):

        st.session_state.interview_questions = []

        st.session_state.interview_answers = []

        st.session_state.current_question = 0

        st.session_state.interview_completed = False

        st.session_state.interview_evaluation = None

        st.session_state.learning_recommendations = []


        interview_session = initialize_interview(

            target_role=selected_role,

            resume_skills=st.session_state.skills
        )


        interview_session[
            "interview_started"
        ] = True


        with st.spinner(
            "Generating your first interview question..."
        ):

            question = generate_interview_question(

                selected_role,

                st.session_state.skills,

                []
            )


        if question and question.strip():

            question = question.strip()


            add_question(
                interview_session,
                question
            )


            st.session_state.interview_questions = (
                interview_session[
                    "questions"
                ].copy()
            )


            st.session_state.interview_answers = (
                interview_session[
                    "answers"
                ].copy()
            )


            st.session_state.current_question = 0


            st.session_state.interview_session = (
                interview_session
            )


            st.session_state.interview_started = True


            st.rerun()


        else:

            st.error(
                "Groq returned an empty question. "
                "Please try again."
            )


# ============================================================
# INTERVIEW IN PROGRESS
# ============================================================

if (
    st.session_state.interview_started
    and
    not st.session_state.interview_completed
):

    questions = (
        st.session_state.interview_questions
    )


    answers = (
        st.session_state.interview_answers
    )


    question_index = (
        st.session_state.current_question
    )


    if not questions:

        st.error(
            "No interview question is available."
        )

        st.stop()


    if question_index >= len(questions):

        st.error(
            "Interview question could not be loaded."
        )

        st.stop()


    # =========================================================
    # PROGRESS
    # =========================================================

    render_html(
        f"""
        <div class="question-progress">

            Question {question_index + 1}

            <span>
                / {TOTAL_INTERVIEW_QUESTIONS}
            </span>

        </div>
        """
    )


    st.progress(
        (
            question_index + 1
        )
        /
        TOTAL_INTERVIEW_QUESTIONS
    )


    # =========================================================
    # QUESTION
    # =========================================================

    current_question = (
        questions[question_index]
    )


    safe_question = html.escape(
        str(current_question)
    )


    render_html(
        f"""
        <div class="question-card">

            <div class="question-number">
                QUESTION {question_index + 1}
            </div>

            <div class="question-text">
                ❓ {safe_question}
            </div>

        </div>
        """
    )


    # =========================================================
    # ANSWER
    # =========================================================

    existing_answer = ""


    if question_index < len(answers):

        existing_answer = (
            answers[question_index]
        )


    answer = st.text_area(

        "✍️ Your Answer",

        value=existing_answer,

        height=180,

        key=f"answer_box_{question_index}"
    )


    # =========================================================
    # QUESTIONS 1-9
    # =========================================================

    if (
        question_index
        <
        TOTAL_INTERVIEW_QUESTIONS - 1
    ):

        if st.button(

            "➡️ Next Question",

            key=f"next_question_{question_index}",

            use_container_width=True
        ):

            if not answer.strip():

                st.warning(
                    "Please enter your answer before "
                    "moving to the next question."
                )


            else:

                st.session_state.interview_answers[
                    question_index
                ] = answer


                if st.session_state.interview_session:

                    session_answers = (
                        st.session_state
                        .interview_session[
                            "answers"
                        ]
                    )


                    if (
                        question_index
                        <
                        len(session_answers)
                    ):

                        session_answers[
                            question_index
                        ] = answer


                with st.spinner(
                    "Generating a new interview question..."
                ):

                    next_question = (
                        generate_interview_question(

                            selected_role,

                            st.session_state.skills,

                            st.session_state
                            .interview_questions
                        )
                    )


                if (
                    next_question
                    and
                    next_question.strip()
                ):

                    next_question = (
                        next_question.strip()
                    )


                    st.session_state.interview_questions.append(
                        next_question
                    )


                    st.session_state.interview_answers.append(
                        ""
                    )


                    st.session_state.current_question += 1


                    if st.session_state.interview_session:

                        add_question(

                            st.session_state.interview_session,

                            next_question
                        )


                    st.rerun()


                else:

                    st.error(
                        "Groq could not generate "
                        "the next question. "
                        "Please try again."
                    )


    # =========================================================
    # FINAL QUESTION
    # =========================================================

    else:

        st.success(
            "You have reached the final question!"
        )


        if st.button(

            "🏆 Submit Interview",

            key="submit_interview",

            use_container_width=True
        ):

            if not answer.strip():

                st.warning(
                    "Please answer the final question "
                    "before submitting."
                )


            else:

                st.session_state.interview_answers[
                    question_index
                ] = answer


                final_questions = (
                    st.session_state
                    .interview_questions
                )


                final_answers = (
                    st.session_state
                    .interview_answers
                )


                if (
                    len(final_questions)
                    !=
                    TOTAL_INTERVIEW_QUESTIONS
                ):

                    st.error(
                        "The interview does not contain "
                        "10 questions yet."
                    )

                    st.stop()


                if any(
                    not str(a).strip()
                    for a in final_answers
                ):

                    st.warning(
                        "Please answer all 10 questions."
                    )

                    st.stop()


                with st.spinner(
                    "AI is evaluating all 10 answers..."
                ):

                    evaluation = evaluate_interview(

                        selected_role,

                        final_questions,

                        final_answers
                    )


                st.session_state.interview_evaluation = (
                    evaluation
                )


                st.session_state.interview_completed = True


                if st.session_state.interview_session:

                    st.session_state.interview_session[
                        "evaluation"
                    ] = evaluation

                    st.session_state.interview_session[
                        "interview_completed"
                    ] = True


                st.rerun()


# ============================================================
# INTERVIEW RESULTS
# ============================================================

if (
    st.session_state.interview_completed
    and
    st.session_state.interview_evaluation
):

    st.divider()


    render_html(
        """
        <div class="section-title">
            🏆 AI Interview Results
        </div>
        """
    )


    st.success(
        "Your 10-question interview has been completed!"
    )


    evaluation = (
        st.session_state.interview_evaluation
    )


    overall_score = evaluation.get(
        "overall_score",
        0
    )


    render_html(
        f"""
        <div class="score-card">

            <div class="score-label">
                OVERALL INTERVIEW SCORE
            </div>

            <div class="score-value">
                {overall_score}

                <span>
                    /10
                </span>

            </div>

        </div>
        """
    )


    formatted_evaluation = format_evaluation(
        evaluation
    )


    # Evaluation output is already formatted
    # by your existing module.
    st.markdown(
        formatted_evaluation,
        unsafe_allow_html=True
    )


# ============================================================
# PERSONALIZED LEARNING
# ============================================================

if (
    st.session_state.interview_completed
    and
    st.session_state.interview_evaluation
):

    st.divider()


    render_html(
        """
        <div class="section-title">
            📚 Personalized Learning Recommendations
        </div>
        """
    )


    st.write(
        "CareerLens combines your **Skill Gap** "
        "and **Interview Evaluation** to identify "
        "the skills you should focus on."
    )


    skill_gap_skills = (
        st.session_state.missing_skills
    )


    evaluation = (
        st.session_state.interview_evaluation
    )


    interview_skills = []


    if isinstance(
        evaluation,
        dict
    ):

        interview_skills = evaluation.get(
            "recommended_skills",
            []
        )


    try:

        combined = combine_learning_skills(

            skill_gap_skills,

            interview_skills
        )


    except Exception as e:

        st.error(
            f"Could not generate learning "
            f"recommendations: {e}"
        )

        combined = []


    st.session_state.learning_recommendations = (
        combined
    )


    if combined:

        st.success(
            "Recommendations are based on both "
            "your Skill Gap and Interview Performance."
        )


        for recommendation in combined:

            skill = recommendation.get(
                "skill",
                "Skill"
            )


            priority = recommendation.get(
                "priority",
                "Medium"
            )


            icon = recommendation.get(
                "priority_icon",
                "🟡"
            )


            reason = recommendation.get(
                "reason",
                ""
            )


            resources = recommendation.get(
                "resources",
                []
            )


            from_gap = recommendation.get(
                "from_skill_gap",
                False
            )


            from_interview = recommendation.get(
                "from_interview",
                False
            )


            safe_skill = html.escape(
                str(skill)
            )


            safe_priority = html.escape(
                str(priority)
            )


            safe_icon = html.escape(
                str(icon)
            )


            render_html(
                f"""
                <div class="learning-card">

                    <div class="learning-title">
                        {safe_icon}
                        {safe_skill}
                    </div>

                    <div class="learning-priority">
                        <b>Priority:</b>
                        {safe_priority}
                    </div>

                </div>
                """
            )


            if reason:

                st.write(
                    f"**Why:** {reason}"
                )


            sources = []


            if from_gap:

                sources.append(
                    "📊 Skill Gap"
                )


            if from_interview:

                sources.append(
                    "🏆 Interview Evaluation"
                )


            if sources:

                st.caption(
                    "Source: "
                    +
                    " + ".join(sources)
                )


            if resources:

                st.markdown(
                    "### 📚 Where to Learn"
                )


                resource_columns = st.columns(
                    min(
                        len(resources),
                        3
                    )
                )


                for index, resource in enumerate(
                    resources
                ):

                    with resource_columns[
                        index
                        %
                        len(resource_columns)
                    ]:

                        platform = resource.get(
                            "platform",
                            "Platform"
                        )


                        resource_type = resource.get(
                            "type",
                            ""
                        )


                        description = resource.get(
                            "description",
                            ""
                        )


                        url = resource.get(
                            "url",
                            ""
                        )


                        safe_platform = html.escape(
                            str(platform)
                        )


                        safe_type = html.escape(
                            str(resource_type)
                        )


                        safe_description = html.escape(
                            str(description)
                        )


                        render_html(
                            f"""
                            <div class="resource-card">

                                <div class="resource-platform">
                                    {safe_platform}
                                </div>

                                <div>
                                    {safe_type}
                                </div>

                                <p>
                                    {safe_description}
                                </p>

                            </div>
                            """
                        )


                        if url:

                            st.link_button(
                                "🔗 Learn Now",
                                url,
                                use_container_width=True
                            )


            st.divider()


    else:

        st.success(
            "Great job! No specific additional "
            "learning recommendations were identified."
        )


# ============================================================
# NEW INTERVIEW
# ============================================================

if st.session_state.interview_completed:

    st.divider()


    if st.button(

        "🔄 Start a New Interview",

        key="new_interview",

        use_container_width=True
    ):

        st.session_state.interview_questions = []

        st.session_state.interview_answers = []

        st.session_state.current_question = 0

        st.session_state.interview_started = False

        st.session_state.interview_completed = False

        st.session_state.interview_evaluation = None

        st.session_state.interview_session = None

        st.session_state.learning_recommendations = []

        st.rerun()


# ============================================================
# CAREER FEATURES
# ============================================================

st.divider()


render_html(
    """
    <div class="section-title">
        🚀 CareerLens Features
    </div>
    """
)


col1, col2, col3 = st.columns(3)


with col1:

    render_html(
        """
        <div class="feature-card">

            <div class="feature-icon">
                📄
            </div>

            <div class="feature-title">
                Resume Analysis
            </div>

            <div class="feature-text">
                Extract important skills and
                strengths from your resume.
            </div>

        </div>
        """
    )


with col2:

    render_html(
        """
        <div class="feature-card">

            <div class="feature-icon">
                🎯
            </div>

            <div class="feature-title">
                Job Matching
            </div>

            <div class="feature-text">
                Discover career roles based
                on your current skills.
            </div>

        </div>
        """
    )


with col3:

    render_html(
        """
        <div class="feature-card">

            <div class="feature-icon">
                🎤
            </div>

            <div class="feature-title">
                AI Interview
            </div>

            <div class="feature-text">
                Practice interviews and receive
                AI-powered feedback.
            </div>

        </div>
        """
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()


render_html(
    """
    <div class="footer">

        🎯 <b>CareerLens</b><br>

        AI-powered career guidance

    </div>
    """
)