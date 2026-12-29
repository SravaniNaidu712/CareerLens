# CareerLens – AI-Powered Career Guidance System

CareerLens is an AI-powered career guidance application that helps users identify suitable job roles based on their resumes, analyze skill gaps, and prepare for interviews through AI-generated questions and feedback.

The application uses Python, Streamlit, and Groq AI to provide personalized career guidance and interview preparation.

## Features

- **Resume Analysis:** Upload resumes in PDF or DOCX format and extract relevant information.
- **Job Role Recommendations:** Suggest suitable career paths based on the skills identified in the resume.
- **Skill Gap Analysis:** Identify missing skills required for selected job roles.
- **AI-Powered Mock Interviews:** Generate interview questions based on the selected job role and skill areas.
- **Interview Evaluation:** Evaluate user responses and provide scores and improvement feedback.
- **Learning Recommendations:** Suggest relevant learning resources to help users improve their skills.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit, HTML, CSS |
| AI Integration | Groq API |
| Libraries | Pandas (if used), PyPDF, python-docx, python-dotenv |
| Data Format | CSV |
| Development Environment | VS Code, Jupyter Notebook |

## Project Structure

```text
CareerLens/
│
├── app.py
├── style.css
├── requirements.txt
├── README.md
├── .gitignore
│
├── modules/
│   ├── groq_client.py
│   ├── interview.py
│   ├── job_recommender.py
│   ├── learning_recommendations.py
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   └── skill_gap.py
│
└── data/
    └── job_roles.csv
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/SravaniNaidu712/CareerLens.git
```

### 2. Navigate to the Project Folder

```bash
cd CareerLens
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Groq API Key

Create a `.env` file in the main project folder and add:

```text
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own API key. Never upload your `.env` file to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## How CareerLens Works

1. Upload a resume in PDF or DOCX format.
2. Extract relevant skills from the resume.
3. Explore recommended job roles.
4. Select a suitable job role.
5. Analyze the skill gaps.
6. Participate in an AI-powered mock interview.
7. Receive interview scores, feedback, and learning recommendations.

## Future Enhancements

- Support for additional job roles and industry-specific skills.
- Enhanced resume analysis.
- More personalized interview preparation.
- Additional learning resource integrations.

## Author

**Sravani Naidu**

GitHub: [SravaniNaidu712](https://github.com/SravaniNaidu712)

---

*CareerLens – Turning skills into career opportunities.*
