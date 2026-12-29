# ============================================================
# CAREERLENS - COMBINED LEARNING RECOMMENDATIONS
# + DYNAMIC GROQ INTERVIEW QUESTION GENERATOR
# ============================================================

"""
CareerLens combines:

📊 Resume Skill Gap
+
🏆 Interview Evaluation
+
🤖 Dynamic Groq Interview Questions

Features:
    • Resume skill-gap analysis
    • Interview skill evaluation
    • Personalized learning recommendations
    • Dynamic interview questions
    • Questions change based on previous answers
    • Prevents repeated questions
    • Adaptive difficulty
    • Adaptive topic selection
    • Business Process Modeling learning resource
    • Dashboard Design and Maintenance learning resource
"""

# ============================================================
# IMPORTS
# ============================================================

import os
import json
import re
import random

try:
    from groq import Groq
except ImportError:
    Groq = None


# ============================================================
# GROQ CONFIGURATION
# ============================================================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "llama-3.3-70b-versatile"


# ============================================================
# INITIALIZE GROQ CLIENT
# ============================================================

groq_client = None

if Groq is not None and GROQ_API_KEY:
    try:
        groq_client = Groq(
            api_key=GROQ_API_KEY
        )
    except Exception:
        groq_client = None


# ============================================================
# LEARNING RESOURCES
# ============================================================

LEARNING_RESOURCES = {

    # ========================================================
    # PYTHON
    # ========================================================

    "python": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn Python programming from beginner to advanced level.",
            "url":
                "https://www.youtube.com/results?search_query=python+programming+tutorial"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn Python programming and practical data analysis.",
            "url":
                "https://www.coursera.org/search?query=python"
        },
        {
            "platform": "🧪 Kaggle",
            "type": "Practice",
            "description":
                "Practice Python with real datasets and notebooks.",
            "url":
                "https://www.kaggle.com/learn/python"
        }
    ],


    # ========================================================
    # SQL
    # ========================================================

    "sql": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn SQL queries, joins, aggregations and databases.",
            "url":
                "https://www.youtube.com/results?search_query=SQL+for+data+analysts"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn SQL and relational database concepts.",
            "url":
                "https://www.coursera.org/search?query=sql"
        },
        {
            "platform": "🧪 Kaggle",
            "type": "Practice",
            "description":
                "Practice SQL using real datasets.",
            "url":
                "https://www.kaggle.com/learn/intro-to-sql"
        }
    ],


    # ========================================================
    # SQL JOINS
    # ========================================================

    "sql joins": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn INNER JOIN, LEFT JOIN, RIGHT JOIN and other SQL joins.",
            "url":
                "https://www.youtube.com/results?search_query=SQL+joins+tutorial"
        },
        {
            "platform": "🧪 W3Schools",
            "type": "Practice",
            "description":
                "Practice SQL JOIN concepts and examples.",
            "url":
                "https://www.w3schools.com/sql/sql_join.asp"
        }
    ],


    # ========================================================
    # SQL AGGREGATIONS
    # ========================================================

    "sql aggregations": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn GROUP BY, HAVING and SQL aggregate functions.",
            "url":
                "https://www.youtube.com/results?search_query=SQL+GROUP+BY+aggregate+functions"
        },
        {
            "platform": "🧪 W3Schools",
            "type": "Practice",
            "description":
                "Practice SQL aggregate functions and GROUP BY.",
            "url":
                "https://www.w3schools.com/sql/sql_groupby.asp"
        }
    ],


    # ========================================================
    # EXCEL
    # ========================================================

    "excel": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn Excel formulas, PivotTables and dashboards.",
            "url":
                "https://www.youtube.com/results?search_query=Excel+for+data+analysts"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn Excel for data analysis.",
            "url":
                "https://www.coursera.org/search?query=excel"
        }
    ],


    # ========================================================
    # POWER BI
    # ========================================================

    "power bi": [
        {
            "platform": "📘 Microsoft Learn",
            "type": "Official Learning",
            "description":
                "Learn Power BI from Microsoft's official training.",
            "url":
                "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/"
        },
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn Power BI dashboards and data modeling.",
            "url":
                "https://www.youtube.com/results?search_query=Power+BI+data+analyst+tutorial"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn Power BI and business intelligence.",
            "url":
                "https://www.coursera.org/search?query=power%20bi"
        }
    ],


    # ========================================================
    # DAX
    # ========================================================

    "dax": [
        {
            "platform": "📘 Microsoft Learn",
            "type": "Official Learning",
            "description":
                "Learn DAX and Power BI calculations.",
            "url":
                "https://learn.microsoft.com/en-us/dax/"
        },
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn DAX measures and calculations.",
            "url":
                "https://www.youtube.com/results?search_query=DAX+Power+BI+tutorial"
        }
    ],


    # ========================================================
    # TABLEAU
    # ========================================================

    "tableau": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn Tableau dashboards and visualizations.",
            "url":
                "https://www.youtube.com/results?search_query=Tableau+data+analyst+tutorial"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn Tableau for data visualization.",
            "url":
                "https://www.coursera.org/search?query=tableau"
        }
    ],


    # ========================================================
    # STATISTICS
    # ========================================================

    "statistics": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn statistics fundamentals for data analysis.",
            "url":
                "https://www.youtube.com/results?search_query=statistics+for+data+analysis"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn statistics for data science and analytics.",
            "url":
                "https://www.coursera.org/search?query=statistics"
        },
        {
            "platform": "🧪 Kaggle",
            "type": "Practice",
            "description":
                "Practice statistics with real datasets.",
            "url":
                "https://www.kaggle.com/learn"
        }
    ],


    # ========================================================
    # STATISTICAL ANALYSIS & OUTLIER DETECTION
    # ========================================================

    "statistical analysis & outlier detection": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn descriptive statistics, IQR, standard deviation and outlier detection.",
            "url":
                "https://www.youtube.com/results?search_query=statistics+outlier+detection+IQR"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn statistics and practical data analysis techniques.",
            "url":
                "https://www.coursera.com/search?query=statistics%20data%20analysis"
        },
        {
            "platform": "🧪 Kaggle",
            "type": "Practice",
            "description":
                "Practice statistical analysis and outlier detection using real datasets.",
            "url":
                "https://www.kaggle.com/learn"
        }
    ],


    # ========================================================
    # PANDAS
    # ========================================================

    "pandas": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn pandas for data manipulation and analysis.",
            "url":
                "https://www.youtube.com/results?search_query=pandas+python+tutorial"
        },
        {
            "platform": "📘 Pandas Documentation",
            "type": "Official Documentation",
            "description":
                "Learn pandas from the official documentation.",
            "url":
                "https://pandas.pydata.org/docs/"
        },
        {
            "platform": "🧪 Kaggle",
            "type": "Practice",
            "description":
                "Practice pandas using real datasets.",
            "url":
                "https://www.kaggle.com/learn/pandas"
        }
    ],


    # ========================================================
    # NUMPY
    # ========================================================

    "numpy": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn NumPy arrays and numerical computing.",
            "url":
                "https://www.youtube.com/results?search_query=NumPy+Python+tutorial"
        },
        {
            "platform": "📘 NumPy Documentation",
            "type": "Official Documentation",
            "description":
                "Learn NumPy from the official documentation.",
            "url":
                "https://numpy.org/doc/"
        }
    ],


    # ========================================================
    # DATA ANALYSIS
    # ========================================================

    "data analysis": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn practical data analysis techniques.",
            "url":
                "https://www.youtube.com/results?search_query=data+analysis+tutorial"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn data analysis concepts and workflows.",
            "url":
                "https://www.coursera.org/search?query=data%20analysis"
        },
        {
            "platform": "🧪 Kaggle",
            "type": "Practice",
            "description":
                "Practice data analysis using real datasets.",
            "url":
                "https://www.kaggle.com/learn"
        }
    ],


    # ========================================================
    # DATA VISUALIZATION
    # ========================================================

    "data visualization": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn effective data visualization principles.",
            "url":
                "https://www.youtube.com/results?search_query=data+visualization+tutorial"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn visualization techniques for analytics.",
            "url":
                "https://www.coursera.com/search?query=data%20visualization"
        }
    ],


    # ========================================================
    # DATA CLEANING
    # ========================================================

    "data cleaning": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn missing values, duplicates and data cleaning.",
            "url":
                "https://www.youtube.com/results?search_query=data+cleaning+tutorial"
        },
        {
            "platform": "🧪 Kaggle",
            "type": "Practice",
            "description":
                "Practice data cleaning with real datasets.",
            "url":
                "https://www.kaggle.com/learn"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn practical data cleaning and preprocessing.",
            "url":
                "https://www.coursera.com/search?query=data%20cleaning"
        }
    ],


    # ========================================================
    # BUSINESS ANALYSIS
    # ========================================================

    "business analysis": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn business analysis fundamentals.",
            "url":
                "https://www.youtube.com/results?search_query=business+analysis+tutorial"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn business analysis and requirements gathering.",
            "url":
                "https://www.coursera.com/search?query=business%20analysis"
        }
    ],


    # ========================================================
    # BUSINESS ANALYSIS FUNDAMENTALS
    # ========================================================

    "business analysis fundamentals": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn business analysis fundamentals, requirements and stakeholder management.",
            "url":
                "https://www.youtube.com/results?search_query=business+analysis+fundamentals"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn business analysis, requirements gathering and business processes.",
            "url":
                "https://www.coursera.com/search?query=business%20analysis"
        }
    ],


    # ========================================================
    # BUSINESS PROCESS MODELING
    # ========================================================

    "business process modeling": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn business process modeling, flowcharts, BPMN and process mapping.",
            "url":
                "https://www.youtube.com/results?search_query=business+process+modeling+tutorial"
        },
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn BPMN and how to represent business processes visually.",
            "url":
                "https://www.youtube.com/results?search_query=BPMN+business+process+modeling+tutorial"
        }
    ],


    # ========================================================
    # ROOT CAUSE ANALYSIS
    # ========================================================

    "root cause analysis": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn root cause analysis techniques such as 5 Whys and Fishbone analysis.",
            "url":
                "https://www.youtube.com/results?search_query=root+cause+analysis+5+whys+fishbone"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn structured problem-solving and root cause analysis techniques.",
            "url":
                "https://www.coursera.com/search?query=root%20cause%20analysis"
        }
    ],


    # ========================================================
    # DATA RECONCILIATION & AUDIT
    # ========================================================

    "data reconciliation & audit": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn data reconciliation, validation and audit techniques.",
            "url":
                "https://www.youtube.com/results?search_query=data+reconciliation+and+audit"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn data quality, validation and auditing concepts.",
            "url":
                "https://www.coursera.com/search?query=data%20quality%20audit"
        }
    ],


    # ========================================================
    # COMMUNICATION
    # ========================================================

    "communication": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Improve professional communication skills.",
            "url":
                "https://www.youtube.com/results?search_query=professional+communication+skills"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Improve communication and presentation skills.",
            "url":
                "https://www.coursera.com/search?query=communication%20skills"
        }
    ],


    # ========================================================
    # PROBLEM SOLVING
    # ========================================================

    "problem solving": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Improve analytical thinking and problem-solving skills.",
            "url":
                "https://www.youtube.com/results?search_query=analytical+problem+solving+skills"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Learn structured problem-solving and analytical reasoning.",
            "url":
                "https://www.coursera.com/search?query=problem%20solving"
        }
    ],


    # ========================================================
    # ANALYTICAL REASONING
    # ========================================================

    "analytical reasoning": [
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Develop analytical thinking and reasoning skills.",
            "url":
                "https://www.youtube.com/results?search_query=analytical+reasoning+skills"
        },
        {
            "platform": "🎓 Coursera",
            "type": "Course",
            "description":
                "Improve analytical thinking and structured decision-making.",
            "url":
                "https://www.coursera.com/search?query=analytical%20thinking"
        }
    ],


    # ========================================================
    # 🆕 DASHBOARD DESIGN AND MAINTENANCE
    # ========================================================

    "dashboard design and maintenance": [
        {
            "platform": "📘 Microsoft Learn",
            "type": "Official Learning",
            "description":
                "Learn how to design effective Power BI reports and dashboards, organize visuals, apply filters and build user-friendly analytical experiences.",
            "url":
                "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/"
        },
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn dashboard layout, visual selection, KPIs, filters, storytelling and dashboard design best practices.",
            "url":
                "https://www.youtube.com/results?search_query=dashboard+design+and+maintenance+Power+BI"
        },
        {
            "platform": "🎥 YouTube",
            "type": "Video Learning",
            "description":
                "Learn how to maintain dashboards, improve performance, update data and troubleshoot Power BI reports.",
            "url":
                "https://www.youtube.com/results?search_query=Power+BI+dashboard+maintenance+performance+optimization"
        },
        {
            "platform": "🧪 Kaggle",
            "type": "Practice",
            "description":
                "Practice data visualization and dashboard-related analytical skills using real datasets.",
            "url":
                "https://www.kaggle.com/learn"
        }
    ]
}


# ============================================================
# NORMALIZE SKILL
# ============================================================

def normalize_skill(skill):

    if not skill:
        return ""

    normalized = (
        str(skill)
        .lower()
        .strip()
        .replace("_", " ")
    )

    normalized = (
        normalized
        .replace("–", "-")
        .replace("—", "-")
        .replace("/", " ")
    )

    normalized = " ".join(
        normalized.split()
    )

    return normalized


# ============================================================
# FIND RESOURCES FOR SKILL
# ============================================================

def get_resources_for_skill(skill):

    normalized = normalize_skill(skill)

    if not normalized:
        return []


    # ========================================================
    # DIRECT MATCH
    # ========================================================

    if normalized in LEARNING_RESOURCES:
        return LEARNING_RESOURCES[
            normalized
        ]


    # ========================================================
    # 🆕 DASHBOARD DESIGN AND MAINTENANCE
    # ========================================================

    if (
        "dashboard design" in normalized
        or "dashboard maintenance" in normalized
        or "dashboard design and maintenance" in normalized
        or "dashboard designing" in normalized
        or "dashboard maintenance and design" in normalized
        or "dashboard development" in normalized
        or "dashboard management" in normalized
    ):
        return LEARNING_RESOURCES[
            "dashboard design and maintenance"
        ]


    # ========================================================
    # STATISTICAL ANALYSIS / OUTLIERS
    # ========================================================

    if (
        "statistical analysis" in normalized
        or "statistics" in normalized
        or "outlier" in normalized
        or "outlier detection" in normalized
    ):
        return LEARNING_RESOURCES[
            "statistical analysis & outlier detection"
        ]


    # ========================================================
    # ROOT CAUSE ANALYSIS
    # ========================================================

    if (
        "root cause" in normalized
        or "fishbone" in normalized
        or "5 whys" in normalized
    ):
        return LEARNING_RESOURCES[
            "root cause analysis"
        ]


    # ========================================================
    # DATA RECONCILIATION
    # ========================================================

    if (
        "reconciliation" in normalized
        or "data audit" in normalized
        or "audit" in normalized
    ):
        return LEARNING_RESOURCES[
            "data reconciliation & audit"
        ]


    # ========================================================
    # BUSINESS PROCESS MODELING
    # ========================================================

    if (
        "business process modeling" in normalized
        or "business process modelling" in normalized
        or "process modeling" in normalized
        or "process modelling" in normalized
        or "bpmn" in normalized
    ):
        return LEARNING_RESOURCES[
            "business process modeling"
        ]


    # ========================================================
    # BUSINESS ANALYSIS
    # ========================================================

    if (
        "business analysis" in normalized
        or "business analyst" in normalized
        or "requirements gathering" in normalized
        or "requirements analysis" in normalized
    ):

        if "fundamental" in normalized:
            return LEARNING_RESOURCES[
                "business analysis fundamentals"
            ]

        return LEARNING_RESOURCES[
            "business analysis"
        ]


    # ========================================================
    # POWER BI
    # ========================================================

    if (
        "power bi" in normalized
        or "powerbi" in normalized
    ):
        return LEARNING_RESOURCES[
            "power bi"
        ]


    # ========================================================
    # DAX
    # ========================================================

    if "dax" in normalized:
        return LEARNING_RESOURCES[
            "dax"
        ]


    # ========================================================
    # SQL JOINS
    # ========================================================

    if (
        "sql join" in normalized
        or "sql joins" in normalized
    ):
        return LEARNING_RESOURCES[
            "sql joins"
        ]


    # ========================================================
    # SQL AGGREGATIONS
    # ========================================================

    if (
        "sql aggregation" in normalized
        or "sql aggregate" in normalized
        or "group by" in normalized
        or "having clause" in normalized
    ):
        return LEARNING_RESOURCES[
            "sql aggregations"
        ]


    # ========================================================
    # SQL
    # ========================================================

    if (
        normalized == "sql"
        or normalized.startswith("sql ")
        or " sql" in normalized
    ):
        return LEARNING_RESOURCES[
            "sql"
        ]


    # ========================================================
    # PANDAS
    # ========================================================

    if (
        "pandas" in normalized
        or "pandas data manipulation" in normalized
    ):
        return LEARNING_RESOURCES[
            "pandas"
        ]


    # ========================================================
    # NUMPY
    # ========================================================

    if "numpy" in normalized:
        return LEARNING_RESOURCES[
            "numpy"
        ]


    # ========================================================
    # PYTHON
    # ========================================================

    if "python" in normalized:
        return LEARNING_RESOURCES[
            "python"
        ]


    # ========================================================
    # EXCEL
    # ========================================================

    if "excel" in normalized:
        return LEARNING_RESOURCES[
            "excel"
        ]


    # ========================================================
    # TABLEAU
    # ========================================================

    if "tableau" in normalized:
        return LEARNING_RESOURCES[
            "tableau"
        ]


    # ========================================================
    # DATA CLEANING
    # ========================================================

    if (
        "data cleaning" in normalized
        or "data preprocessing" in normalized
        or "missing data" in normalized
        or "missing values" in normalized
        or "data quality" in normalized
    ):
        return LEARNING_RESOURCES[
            "data cleaning"
        ]


    # ========================================================
    # DATA VISUALIZATION
    # ========================================================

    if (
        "data visualization" in normalized
        or "visualization" in normalized
        or "visualisation" in normalized
    ):
        return LEARNING_RESOURCES[
            "data visualization"
        ]


    # ========================================================
    # DATA ANALYSIS
    # ========================================================

    if (
        "data analysis" in normalized
        or "data analytics" in normalized
    ):
        return LEARNING_RESOURCES[
            "data analysis"
        ]


    # ========================================================
    # COMMUNICATION
    # ========================================================

    if (
        "communication" in normalized
        or "stakeholder communication" in normalized
        or "presentation skills" in normalized
    ):
        return LEARNING_RESOURCES[
            "communication"
        ]


    # ========================================================
    # PROBLEM SOLVING
    # ========================================================

    if (
        "problem solving" in normalized
        or "problem-solving" in normalized
    ):
        return LEARNING_RESOURCES[
            "problem solving"
        ]


    # ========================================================
    # ANALYTICAL REASONING
    # ========================================================

    if (
        "analytical reasoning" in normalized
        or "analytical thinking" in normalized
        or "analytical skills" in normalized
    ):
        return LEARNING_RESOURCES[
            "analytical reasoning"
        ]


    # ========================================================
    # GENERIC PARTIAL MATCH
    # ========================================================

    for key in LEARNING_RESOURCES:

        if (
            key in normalized
            or normalized in key
        ):
            return LEARNING_RESOURCES[
                key
            ]


    # ========================================================
    # NOTHING FOUND
    # ========================================================

    return []


# ============================================================
# COMBINE SKILL GAP + INTERVIEW
# ============================================================

def combine_learning_skills(
    skill_gap,
    interview_skills
):

    skill_gap = skill_gap or []
    interview_skills = interview_skills or []

    combined = {}


    # ========================================================
    # SKILLS FROM SKILL GAP
    # ========================================================

    for skill in skill_gap:

        if not skill:
            continue

        normalized = normalize_skill(skill)

        if not normalized:
            continue

        combined[normalized] = {
            "skill": str(skill),
            "from_skill_gap": True,
            "from_interview": False,
            "interview_reason": ""
        }


    # ========================================================
    # SKILLS FROM INTERVIEW
    # ========================================================

    for item in interview_skills:

        if isinstance(item, dict):

            skill = item.get(
                "skill",
                ""
            )

            reason = item.get(
                "reason",
                ""
            )

        else:

            skill = str(item)
            reason = ""


        if not skill:
            continue

        normalized = normalize_skill(skill)

        if not normalized:
            continue


        # ====================================================
        # ALREADY IN SKILL GAP
        # ====================================================

        if normalized in combined:

            combined[
                normalized
            ][
                "from_interview"
            ] = True

            combined[
                normalized
            ][
                "interview_reason"
            ] = reason


        # ====================================================
        # NEW INTERVIEW SKILL
        # ====================================================

        else:

            combined[normalized] = {
                "skill": skill,
                "from_skill_gap": False,
                "from_interview": True,
                "interview_reason": reason
            }


    # ========================================================
    # CREATE FINAL RECOMMENDATIONS
    # ========================================================

    recommendations = []


    for item in combined.values():

        # ====================================================
        # HIGH PRIORITY
        # ====================================================

        if (
            item["from_skill_gap"]
            and item["from_interview"]
        ):

            priority = "High"
            icon = "🔥"

            reason = (
                "This skill is missing for your "
                "target role and your interview "
                "performance also indicates that "
                "you need improvement."
            )


        # ====================================================
        # SKILL GAP ONLY
        # ====================================================

        elif item["from_skill_gap"]:

            priority = "Medium"
            icon = "🟡"

            reason = (
                "This skill is required for your "
                "target role but was not identified "
                "in your resume."
            )


        # ====================================================
        # INTERVIEW ONLY
        # ====================================================

        else:

            priority = "Medium"
            icon = "🟡"

            reason = (
                "Your interview performance indicates "
                "that this skill or concept needs "
                "further improvement."
            )


        # ====================================================
        # INTERVIEW-SPECIFIC REASON
        # ====================================================

        if (
            item["from_interview"]
            and item["interview_reason"]
        ):

            reason += (
                f" Interview feedback: "
                f"{item['interview_reason']}"
            )


        # ====================================================
        # GET LEARNING RESOURCES
        # ====================================================

        resources = get_resources_for_skill(
            item["skill"]
        )


        # ====================================================
        # CREATE RECOMMENDATION
        # ====================================================

        recommendations.append({

            "skill":
                item["skill"],

            "priority":
                priority,

            "priority_icon":
                icon,

            "reason":
                reason,

            "from_skill_gap":
                item["from_skill_gap"],

            "from_interview":
                item["from_interview"],

            "resources":
                resources,

            "has_resources":
                bool(resources)
        })


    # ========================================================
    # SORT BY PRIORITY
    # ========================================================

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    recommendations.sort(
        key=lambda x:
        priority_order.get(
            x["priority"],
            99
        )
    )

    return recommendations


# ============================================================
# COMPATIBILITY FUNCTION
# ============================================================

def get_resources_for_skills(skills):

    result = {}

    for skill in skills:

        result[skill] = (
            get_resources_for_skill(skill)
        )

    return result


# ============================================================
# DYNAMIC GROQ INTERVIEW SYSTEM
# ============================================================

# ============================================================
# INTERVIEW QUESTION CATEGORIES
# ============================================================

INTERVIEW_CATEGORIES = [

    "fundamentals",
    "conceptual understanding",
    "practical application",
    "problem solving",
    "scenario based reasoning",
    "real world application",
    "debugging",
    "data interpretation",
    "decision making",
    "project experience",
    "technical tradeoffs",
    "communication"
]


# ============================================================
# DIFFICULTY LEVELS
# ============================================================

DIFFICULTY_LEVELS = [
    "Easy",
    "Medium",
    "Hard",
    "Advanced"
]


# ============================================================
# CLEAN QUESTION
# ============================================================

def clean_question(question):

    if not question:
        return ""

    question = str(question).strip()

    question = re.sub(
        r"^\s*(question|q)\s*\d*\s*[:.)-]\s*",
        "",
        question,
        flags=re.IGNORECASE
    )

    question = question.strip(
        "\"' "
    )

    return question


# ============================================================
# NORMALIZE QUESTION
# ============================================================

def normalize_question(question):

    if not question:
        return ""

    question = str(question).lower()

    question = re.sub(
        r"[^a-z0-9\s]",
        " ",
        question
    )

    question = " ".join(
        question.split()
    )

    return question


# ============================================================
# CHECK WHETHER QUESTION WAS ALREADY ASKED
# ============================================================

def is_question_repeated(
    new_question,
    previous_questions
):

    new_normalized = normalize_question(
        new_question
    )

    if not new_normalized:
        return True

    for old_question in previous_questions:

        old_normalized = normalize_question(
            old_question
        )


        # Exact duplicate

        if new_normalized == old_normalized:
            return True


        new_words = set(
            new_normalized.split()
        )

        old_words = set(
            old_normalized.split()
        )


        if not new_words or not old_words:
            continue


        intersection = (
            new_words & old_words
        )

        union = (
            new_words | old_words
        )


        similarity = (
            len(intersection)
            / len(union)
        )


        if similarity >= 0.78:
            return True


    return False


# ============================================================
# DETERMINE PERFORMANCE FROM ANSWER
# ============================================================

def estimate_answer_quality(answer):

    """
    Lightweight local estimation.

    Groq remains responsible for the real interview evaluation.

    This is only used to decide whether the next question
    should become easier, remain similar, or become harder.
    """

    if not answer:
        return "weak"

    answer_text = str(answer).strip()

    if len(answer_text) < 25:
        return "weak"

    if len(answer_text) < 80:
        return "average"


    technical_keywords = [

        "because",
        "example",
        "approach",
        "used",
        "data",
        "result",
        "analysis",
        "solution",
        "problem",
        "project",
        "sql",
        "python",
        "power bi",
        "pandas",
        "tableau",
        "bpmn",
        "process",
        "business"
    ]


    answer_lower = answer_text.lower()


    keyword_count = sum(
        1
        for keyword in technical_keywords
        if keyword in answer_lower
    )


    if keyword_count >= 3:
        return "strong"

    if keyword_count >= 1:
        return "average"

    return "average"


# ============================================================
# DETERMINE NEXT DIFFICULTY
# ============================================================

def determine_next_difficulty(
    previous_answer,
    current_difficulty="Medium"
):

    quality = estimate_answer_quality(
        previous_answer
    )


    index = (
        DIFFICULTY_LEVELS.index(
            current_difficulty
        )
        if current_difficulty
        in DIFFICULTY_LEVELS
        else 1
    )


    if quality == "strong":
        index += 1

    elif quality == "weak":
        index -= 1


    index = max(
        0,
        min(
            index,
            len(DIFFICULTY_LEVELS) - 1
        )
    )


    return DIFFICULTY_LEVELS[index]


# ============================================================
# BUILD PREVIOUS QUESTION HISTORY
# ============================================================

def build_question_history(
    previous_questions,
    previous_answers
):

    history = []

    previous_questions = (
        previous_questions or []
    )

    previous_answers = (
        previous_answers or []
    )


    for index, question in enumerate(
        previous_questions
    ):

        answer = ""

        if index < len(previous_answers):
            answer = previous_answers[index]


        history.append({

            "question":
                str(question),

            "answer":
                str(answer)
        })


    return history


# ============================================================
# SELECT NEXT CATEGORY
# ============================================================

def select_next_category(
    previous_categories=None
):

    previous_categories = (
        previous_categories or []
    )


    available = [

        category
        for category
        in INTERVIEW_CATEGORIES
        if category
        not in previous_categories

    ]


    if not available:
        available = INTERVIEW_CATEGORIES


    return random.choice(
        available
    )


# ============================================================
# FALLBACK QUESTION GENERATOR
# ============================================================

def generate_fallback_question(
    target_role,
    skill,
    difficulty,
    category,
    previous_questions
):

    templates = [

        f"For a {target_role} role, how would you apply {skill} in a real project?",

        f"Can you explain a practical example where {skill} would be useful for a {target_role}?",

        f"What common mistakes should a {target_role} avoid when working with {skill}?",

        f"Suppose you are working on a real data project. How would you use {skill} to solve a problem?",

        f"How would you decide which approach to use when working with {skill}?",

        f"Imagine your project has an issue related to {skill}. How would you investigate and solve it?",

        f"What would you check first when using {skill} in a real-world analytics problem?",

        f"Imagine you are given a business problem involving {skill}. What steps would you take to analyze it?",

        f"How would you explain the importance of {skill} to a non-technical stakeholder?",

        f"What would you do if your first approach using {skill} did not produce the expected result?"
    ]


    shuffled = templates[:]

    random.shuffle(
        shuffled
    )


    for question in shuffled:

        question = clean_question(
            question
        )


        if not is_question_repeated(
            question,
            previous_questions
        ):

            return question


    return (
        f"Describe a new real-world scenario "
        f"where {skill} could be used by a "
        f"{target_role}."
    )


# ============================================================
# EXTRACT JSON FROM GROQ RESPONSE
# ============================================================

def extract_json_object(text):

    if not text:
        return None


    text = str(text).strip()


    # Remove markdown code fences

    text = re.sub(
        r"```json",
        "",
        text,
        flags=re.IGNORECASE
    )

    text = re.sub(
        r"```",
        "",
        text
    )


    text = text.strip()


    # Try complete JSON

    try:

        return json.loads(
            text
        )

    except Exception:

        pass


    # Try finding JSON object

    match = re.search(
        r"\{.*\}",
        text,
        flags=re.DOTALL
    )


    if match:

        try:

            return json.loads(
                match.group(0)
            )

        except Exception:

            pass


    return None


# ============================================================
# DYNAMIC GROQ QUESTION GENERATOR
# ============================================================

def generate_dynamic_interview_question(
    target_role,
    skill,
    previous_questions=None,
    previous_answers=None,
    previous_categories=None,
    difficulty="Medium"
):

    """
    Generates ONE new interview question dynamically.

    Groq receives:
        • Target role
        • Current skill
        • Previous questions
        • Previous answers
        • Previous categories
        • Current difficulty

    Therefore the model can generate a NEW question
    instead of repeatedly asking the same question.
    """

    previous_questions = (
        previous_questions or []
    )

    previous_answers = (
        previous_answers or []
    )

    previous_categories = (
        previous_categories or []
    )


    # ========================================================
    # DETERMINE NEXT DIFFICULTY
    # ========================================================

    if previous_answers:

        difficulty = determine_next_difficulty(
            previous_answers[-1],
            difficulty
        )


    # ========================================================
    # DETERMINE NEW CATEGORY
    # ========================================================

    category = select_next_category(
        previous_categories
    )


    # ========================================================
    # FALLBACK IF GROQ UNAVAILABLE
    # ========================================================

    if groq_client is None:

        return {

            "question":
                generate_fallback_question(
                    target_role,
                    skill,
                    difficulty,
                    category,
                    previous_questions
                ),

            "skill":
                skill,

            "category":
                category,

            "difficulty":
                difficulty,

            "reason":
                "Groq is unavailable, so a local fallback question was generated.",

            "source":
                "fallback"
        }


    # ========================================================
    # BUILD HISTORY
    # ========================================================

    history = build_question_history(
        previous_questions,
        previous_answers
    )


    if history:

        history_text = json.dumps(
            history,
            indent=2
        )

    else:

        history_text = "No previous questions."


    # ========================================================
    # GROQ SYSTEM PROMPT
    # ========================================================

    system_prompt = """

You are an expert technical interviewer.

You are conducting an adaptive interview for a candidate.

Your most important rule:

NEVER repeat a previous question.

Do not ask the same question with only small wording changes.

Do not simply paraphrase a previous question.

Every new question must test a different aspect of the candidate's knowledge.

You must adapt the interview based on the candidate's previous answer.

If the previous answer is strong:

    increase complexity.

If the previous answer is weak:

    test the missing concept using a different question.

If the previous answer is average:

    explore another aspect of the same skill.

Questions should feel like a real human interviewer.

Mix different question types:

- fundamentals
- conceptual understanding
- practical application
- debugging
- scenario based questions
- problem solving
- real-world situations
- project-based questions
- decision making
- tradeoffs
- data interpretation
- communication

Do NOT repeatedly ask:

"What is X?"

Instead, vary the question style.

For example:

"What is SQL JOIN?"

should not be followed by:

"Can you explain SQL JOIN?"

Instead ask:

"You have two tables with unmatched records. Which JOIN would you choose and why?"

If the candidate gave a weak answer, do NOT simply repeat the question.

Ask about another aspect that helps identify the missing knowledge.

If the candidate gave a strong answer, increase the complexity.

Return ONLY valid JSON.

JSON format:

{
    "question": "new interview question",
    "category": "question category",
    "difficulty": "Easy/Medium/Hard/Advanced",
    "reason": "why this question was selected"
}

"""


    # ========================================================
    # GROQ USER PROMPT
    # ========================================================

    user_prompt = f"""

Target role:

{target_role}

Current skill:

{skill}

Current requested difficulty:

{difficulty}

Preferred new category:

{category}

Previous interview history:

{history_text}

Previous categories:

{json.dumps(previous_categories)}

Generate ONE completely new interview question.

Requirements:

1. Do NOT repeat any previous question.

2. Do NOT paraphrase previous questions.

3. Use the previous answer to decide what should be tested next.

4. Change the question type when appropriate.

5. Keep the question relevant to the target role.

6. Test practical understanding rather than memorization whenever possible.

7. The question should be answerable by a student/job candidate.

8. Make the question different from all previously asked questions.

9. Return only JSON.

"""


    # ========================================================
    # CALL GROQ
    # ========================================================

    try:

        response = groq_client.chat.completions.create(

            model=GROQ_MODEL,

            messages=[

                {
                    "role":
                        "system",

                    "content":
                        system_prompt
                },

                {
                    "role":
                        "user",

                    "content":
                        user_prompt
                }

            ],

            temperature=0.9,

            max_tokens=500
        )


        content = (
            response
            .choices[0]
            .message
            .content
        )


        result = extract_json_object(
            content
        )


        if not result:

            raise ValueError(
                "Groq returned invalid JSON."
            )


        question = clean_question(
            result.get(
                "question",
                ""
            )
        )


        if not question:

            raise ValueError(
                "Groq did not return a question."
            )


        # ====================================================
        # DUPLICATE PROTECTION
        # ====================================================

        if is_question_repeated(
            question,
            previous_questions
        ):

            retry_prompt = f"""

The generated question was rejected because it is too similar
to a previous question.

Generate a completely different question.

Previous questions:

{json.dumps(previous_questions, indent=2)}

Rejected question:

{question}

Current skill:

{skill}

Target role:

{target_role}

Preferred category:

{category}

Current difficulty:

{difficulty}

Choose a completely different angle such as:

- scenario
- debugging
- practical application
- tradeoff
- decision making
- project experience
- data interpretation
- real-world situation

Do not paraphrase an old question.

Return only:

{{
    "question": "...",
    "category": "...",
    "difficulty": "...",
    "reason": "..."
}}

"""


            retry_response = (
                groq_client
                .chat.completions.create(

                    model=GROQ_MODEL,

                    messages=[

                        {
                            "role":
                                "system",

                            "content":
                                system_prompt
                        },

                        {
                            "role":
                                "user",

                            "content":
                                retry_prompt
                        }

                    ],

                    temperature=1.0,

                    max_tokens=500
                )
            )


            retry_content = (
                retry_response
                .choices[0]
                .message
                .content
            )


            retry_result = (
                extract_json_object(
                    retry_content
                )
            )


            if retry_result:

                retry_question = (
                    clean_question(
                        retry_result.get(
                            "question",
                            ""
                        )
                    )
                )


                if (
                    retry_question
                    and
                    not is_question_repeated(
                        retry_question,
                        previous_questions
                    )
                ):

                    question = retry_question

                    result = retry_result


        # ====================================================
        # FINAL SAFETY CHECK
        # ====================================================

        if is_question_repeated(
            question,
            previous_questions
        ):

            question = (
                generate_fallback_question(
                    target_role,
                    skill,
                    difficulty,
                    category,
                    previous_questions
                )
            )


        return {

            "question":
                question,

            "skill":
                skill,

            "category":
                result.get(
                    "category",
                    category
                ),

            "difficulty":
                result.get(
                    "difficulty",
                    difficulty
                ),

            "reason":
                result.get(
                    "reason",
                    ""
                ),

            "source":
                "groq"
        }


    # ========================================================
    # GROQ ERROR
    # ========================================================

    except Exception as error:

        fallback_question = (
            generate_fallback_question(
                target_role,
                skill,
                difficulty,
                category,
                previous_questions
            )
        )


        return {

            "question":
                fallback_question,

            "skill":
                skill,

            "category":
                category,

            "difficulty":
                difficulty,

            "reason":
                "Fallback question generated because "
                "the AI question generator was unavailable.",

            "source":
                "fallback",

            "error":
                str(error)
        }


# ============================================================
# INTERVIEW SESSION STATE
# ============================================================

def create_interview_session():

    """
    Creates a fresh interview session.

    Keep this object alive during ONE interview.
    """

    return {

        "questions": [],

        "answers": [],

        "categories": [],

        "skills": [],

        "difficulties": [],

        "question_numbers": []
    }


# ============================================================
# GET NEXT INTERVIEW QUESTION
# ============================================================

def get_next_interview_question(
    session,
    target_role,
    skill,
    difficulty="Medium"
):

    """
    Generates the next dynamic question using
    the complete interview history.
    """

    if session is None:

        session = create_interview_session()


    question_history = session.get(
        "questions",
        []
    )


    answer_history = session.get(
        "answers",
        []
    )


    category_history = session.get(
        "categories",
        []
    )


    result = generate_dynamic_interview_question(

        target_role=target_role,

        skill=skill,

        previous_questions=question_history,

        previous_answers=answer_history,

        previous_categories=category_history,

        difficulty=difficulty
    )


    # ========================================================
    # STORE QUESTION
    # ========================================================

    session.setdefault(
        "questions",
        []
    ).append(
        result["question"]
    )


    session.setdefault(
        "categories",
        []
    ).append(
        result.get(
            "category",
            ""
        )
    )


    session.setdefault(
        "skills",
        []
    ).append(
        result.get(
            "skill",
            skill
        )
    )


    session.setdefault(
        "difficulties",
        []
    ).append(
        result.get(
            "difficulty",
            difficulty
        )
    )


    session.setdefault(
        "question_numbers",
        []
    ).append(
        len(
            session["questions"]
        )
    )


    return result


# ============================================================
# SAVE INTERVIEW ANSWER
# ============================================================

def save_interview_answer(
    session,
    answer
):

    """
    Saves the candidate's answer.

    The answer becomes part of the context used
    to generate the NEXT question.
    """

    if session is None:
        return


    session.setdefault(
        "answers",
        []
    ).append(
        str(answer or "")
    )


# ============================================================
# COMPLETE INTERVIEW TURN
# ============================================================

def process_interview_turn(
    session,
    answer,
    target_role,
    skill,
    difficulty="Medium"
):

    """
    Complete one interview turn:

        1. Save current answer
        2. Analyze answer strength
        3. Generate a new question
        4. Store question
    """

    save_interview_answer(
        session,
        answer
    )


    answer_quality = (
        estimate_answer_quality(
            answer
        )
    )


    next_difficulty = (
        determine_next_difficulty(
            answer,
            difficulty
        )
    )


    next_question = (
        get_next_interview_question(
            session,
            target_role,
            skill,
            next_difficulty
        )
    )


    next_question[
        "previous_answer_quality"
    ] = answer_quality


    return next_question


# ============================================================
# GET COMPLETE INTERVIEW HISTORY
# ============================================================

def get_interview_history(session):

    if not session:
        return []


    questions = session.get(
        "questions",
        []
    )


    answers = session.get(
        "answers",
        []
    )


    categories = session.get(
        "categories",
        []
    )


    difficulties = session.get(
        "difficulties",
        []
    )


    history = []


    for index, question in enumerate(
        questions
    ):

        answer = ""

        if index < len(answers):
            answer = answers[index]


        category = ""

        if index < len(categories):
            category = categories[index]


        difficulty = ""

        if index < len(difficulties):
            difficulty = difficulties[index]


        history.append({

            "question_number":
                index + 1,

            "question":
                question,

            "answer":
                answer,

            "category":
                category,

            "difficulty":
                difficulty
        })


    return history


# ============================================================
# RESET INTERVIEW SESSION
# ============================================================

def reset_interview_session():

    """
    Start a completely new interview.

    IMPORTANT:

    Call this when the user clicks
    "Retake Interview".

    This creates a completely fresh session.
    """

    return create_interview_session()


# ============================================================
# END OF CAREERLENS MODULE
# ============================================================
