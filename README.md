# 🚀 PathFinder — AI Career-to-Learning Navigator

> **From Career Goal → Skill Gap → Personalized Learning Roadmap → Career Readiness**

PathFinder is an AI-powered career and learning navigation platform designed to help students and early-career professionals identify suitable career paths, understand their skill gaps, and follow a personalized, dependency-aware learning roadmap.

Instead of providing a generic list of courses, PathFinder analyzes the learner's current skills against the requirements of a target career and recommends **what to learn, in what order, and why**.

---

## 🎯 Problem Statement

Students and early-career learners commonly face three major challenges:

* ❓ **Which career should I choose?**
* 📉 **What skills am I missing for my target career?**
* 🧭 **What should I learn first, and what should I learn next?**

Existing platforms often provide courses or career information independently, but they do not provide a complete journey from **career selection to skill-gap analysis and structured learning progression**.

PathFinder solves this problem by bringing these capabilities together into one intelligent platform.

---

# 💡 Our Solution

PathFinder creates a personalized career-to-learning journey for every learner.

The platform:

1. Helps users explore career opportunities.
2. Allows users to select a target career.
3. Evaluates their existing skills.
4. Identifies missing skills.
5. Understands prerequisites between skills.
6. Builds a dependency-aware learning path.
7. Prioritizes the most important skills.
8. Recommends resources and projects.
9. Provides assessments.
10. Dynamically updates the learner's roadmap.
11. Calculates career readiness.
12. Tracks learning progress and milestones.
13. Provides career and job insights.

---

# 🔄 Complete Workflow

```text
                    ┌───────────────────┐
                    │      Learner      │
                    └─────────┬─────────┘
                              │
                              ▼
                    ┌───────────────────┐
                    │   Sign Up/Login   │
                    └─────────┬─────────┘
                              │
                              ▼
                    ┌───────────────────┐
                    │    Onboarding     │
                    │                   │
                    │ • Career Goal     │
                    │ • Current Skills  │
                    │ • Learning Pace   │
                    └─────────┬─────────┘
                              │
                              ▼
                    ┌───────────────────┐
                    │ Skill Gap Analysis│
                    └─────────┬─────────┘
                              │
                              ▼
                    ┌───────────────────┐
                    │ Dependency Engine │
                    │       (DAG)       │
                    └─────────┬─────────┘
                              │
                              ▼
                    ┌───────────────────┐
                    │ Priority-Based    │
                    │ Learning Order    │
                    └─────────┬─────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │ Personalized Roadmap    │
                 │                         │
                 │ • Skills                │
                 │ • Resources             │
                 │ • Projects              │
                 │ • Assessments           │
                 └────────────┬────────────┘
                              │
                              ▼
                    ┌───────────────────┐
                    │    Assessment     │
                    └─────────┬─────────┘
                              │
                              ▼
                    ┌───────────────────┐
                    │ Update Skill Level │
                    └─────────┬─────────┘
                              │
                              ▼
                    ┌───────────────────┐
                    │ Recalculate Gaps  │
                    └─────────┬─────────┘
                              │
                              ▼
                    ┌───────────────────┐
                    │ Updated Roadmap   │
                    │ + Readiness Score │
                    └───────────────────┘
```

---

# ⭐ Key Features

## 1. 🎯 Career Discovery

Users can explore different career paths and understand:

* Required skills
* Expected proficiency levels
* Career requirements
* Learning expectations
* Related opportunities

---

## 2. 🧠 Skill Assessment

Users provide their current skill levels.

Example:

```text
Python              ████████░░  80%
Machine Learning    █████░░░░░  50%
Deep Learning       ███░░░░░░░  30%
Cloud                ██░░░░░░░░  20%
```

The platform compares these skills with the requirements of the selected career.

---

## 3. 📊 Skill Gap Analysis

PathFinder identifies the difference between:

```text
Required Skill Level
          -
Current Skill Level
          =
Skill Gap
```

For example:

```text
Career: AI Engineer

Python
Required: 5
Current:  4
Gap:      1

Machine Learning
Required: 5
Current:  2
Gap:      3

Deep Learning
Required: 4
Current:  1
Gap:      3
```

This allows the learner to focus on the skills that matter most.

---

# 4. 🕸️ Dependency-Aware Learning

One of PathFinder's important features is its **skill dependency engine**.

Advanced skills often require foundational skills.

For example:

```text
Python
   │
   ▼
Data Structures
   │
   ▼
Machine Learning
   │
   ▼
Deep Learning
   │
   ▼
Generative AI
   │
   ▼
RAG / AI Applications
```

PathFinder uses a **Directed Acyclic Graph (DAG)** to represent these relationships.

This prevents recommendations such as:

```text
❌ Learn RAG before Python
❌ Learn Deep Learning before Machine Learning
```

Instead, the system generates:

```text
Python
  ↓
Data Structures
  ↓
Machine Learning
  ↓
Deep Learning
  ↓
Generative AI
  ↓
RAG
```

---

# 5. ⚡ Skill Prioritization

Not every missing skill has the same importance.

PathFinder considers factors such as:

* Skill gap
* Required proficiency
* Skill difficulty
* Dependency depth
* Career relevance
* Prerequisites

The system then creates a prioritized learning sequence.

```text
Priority Score
      ↓
High Priority
      ↓
Medium Priority
      ↓
Low Priority
```

This helps learners avoid wasting time on less important skills.

---

# 6. 📚 Personalized Learning Roadmap

The platform generates a roadmap based on the learner's individual profile.

A roadmap may look like:

```text
Phase 1 — Foundations
 ├── Python
 ├── Git
 └── Data Structures

Phase 2 — Core AI
 ├── Statistics
 ├── Machine Learning
 └── Model Evaluation

Phase 3 — Advanced AI
 ├── Deep Learning
 ├── NLP
 └── Generative AI

Phase 4 — Practical Skills
 ├── APIs
 ├── RAG
 ├── Deployment
 └── Cloud

Phase 5 — Career Readiness
 ├── Projects
 ├── Assessments
 ├── Resume
 └── Job Preparation
```

---

# 7. 🧪 Adaptive Assessments

After completing learning activities, users can take assessments.

The assessment result is used to update their skill level.

```text
Assessment
     ↓
Performance Analysis
     ↓
Update Skill Level
     ↓
Recalculate Skill Gap
     ↓
Rebuild Learning Path
     ↓
Updated Roadmap
```

This means the roadmap is **adaptive rather than static**.

---

# 8. 📈 Career Readiness Score

PathFinder calculates a readiness score based on the learner's progress toward the selected career.

Example:

```text
Career Readiness

████████████████░░░░  78%

Skills Completed:     16 / 21
Projects Completed:    4 / 6
Assessments Passed:    8 / 10
```

The score gives learners a simple way to understand their current position.

---

# 9. 🏆 Progress & Milestones

Users can track:

* Completed skills
* Current learning phase
* Projects
* Assessments
* Learning streaks
* Milestones
* Career readiness

---

# 10. 💼 Jobs & Career Opportunities

PathFinder also provides job-related information connected to the learner's target career.

Users can explore opportunities based on their career direction and skill development.

---

# 11. 🤖 AI Assistant

The platform includes an AI-assistant experience that can help learners navigate their career and learning journey.

The assistant can be used for questions such as:

```text
"What should I learn next?"

"Why is Machine Learning before Deep Learning?"

"How close am I to becoming an AI Engineer?"

"What project should I build?"

"What skills am I missing?"
```

---

# 🏗️ System Architecture

```text
┌───────────────────────────────────────────┐
│                FRONTEND                   │
│                                           │
│ React + Vite                              │
│                                           │
│ • Dashboard                               │
│ • Career Discovery                        │
│ • Skill Gap                               │
│ • Learning Roadmap                        │
│ • Assessments                             │
│ • Jobs                                    │
│ • Progress                                │
│ • AI Assistant                            │
│ • Profile                                 │
└────────────────────┬──────────────────────┘
                     │
                     │ HTTP / Axios
                     ▼
┌───────────────────────────────────────────┐
│                BACKEND                    │
│                                           │
│ FastAPI                                   │
│                                           │
│ • Career API                              │
│ • Learner API                             │
│ • Assessment API                          │
│ • Roadmap API                             │
│ • Assistant API                           │
└────────────────────┬──────────────────────┘
                     │
                     ▼
┌───────────────────────────────────────────┐
│          RECOMMENDATION ENGINE            │
│                                           │
│ • Skill Gap Engine                        │
│ • DAG Dependency Engine                   │
│ • Adaptive Assessment Engine              │
│ • Readiness Engine                        │
│ • Recommendation Engine                   │
│ • Career Engine                            │
└────────────────────┬──────────────────────┘
                     │
                     ▼
┌───────────────────────────────────────────┐
│               DATA LAYER                  │
│                                           │
│ JSON                                      │
│                                           │
│ • Careers                                 │
│ • Skills                                  │
│ • Projects                                │
│ • Resources                               │
│ • Assessments                             │
└───────────────────────────────────────────┘
```

---

# 🛠️ Technology Stack

## Frontend

| Technology    | Purpose                        |
| ------------- | ------------------------------ |
| React 19      | User interface                 |
| Vite          | Development/build tool         |
| React Router  | Application routing            |
| Axios         | API communication              |
| Framer Motion | Animations                     |
| Recharts      | Data visualization             |
| Lucide React  | UI icons                       |
| React Flow    | Dependency graph visualization |
| jsPDF         | PDF generation                 |

## Backend

| Technology    | Purpose                     |
| ------------- | --------------------------- |
| Python        | Backend programming         |
| FastAPI       | REST API framework          |
| Pydantic      | Data validation             |
| NetworkX      | Graph/dependency processing |
| Uvicorn       | ASGI server                 |
| python-dotenv | Environment configuration   |

## Data

The current prototype uses JSON files for:

```text
Careers
Skills
Projects
Learning Resources
Assessments
```

---

# 📁 Project Structure

```text
PathFinder/
│
├── backend/
│   │
│   ├── data/
│   │   ├── assessments.json
│   │   ├── careers.json
│   │   ├── projects.json
│   │   ├── resources.json
│   │   └── skills.json
│   │
│   ├── models/
│   │   └── schemas.py
│   │
│   ├── routers/
│   │   ├── assessment.py
│   │   ├── assistant.py
│   │   ├── career.py
│   │   ├── learner.py
│   │   └── roadmap.py
│   │
│   ├── services/
│   │   ├── adaptive_engine.py
│   │   ├── ai_services.py
│   │   ├── career_engine.py
│   │   ├── dag_engine.py
│   │   ├── data_engine.py
│   │   ├── readiness_engine.py
│   │   ├── recommendation.py
│   │   └── skill_gap.py
│   │
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   │
│   ├── src/
│   │   ├── components/
│   │   ├── data/
│   │   ├── layouts/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── utils/
│   │   ├── App.jsx
│   │   └── main.jsx
│   │
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
├── CHANGES.md
├── README.md
└── .gitignore
```

---

# ⚙️ Installation & Setup

## Prerequisites

Make sure you have installed:

* Node.js 18+
* Python 3.10+
* Git

---

## 1. Clone the Repository

```bash
git clone https://github.com/VadlaLaxmi26/PathFinder.git
```

Enter the project:

```bash
cd PathFinder
```

---

# 🖥️ Frontend Setup

Navigate to the frontend:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open:

```text
http://localhost:5173
```

---

# 🐍 Backend Setup

Open another terminal.

Navigate to:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### macOS/Linux

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the backend:

```bash
uvicorn main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

---

# 🔌 API Endpoints

| Method | Endpoint             | Description                                |
| ------ | -------------------- | ------------------------------------------ |
| GET    | `/`                  | Backend status                             |
| GET    | `/health`            | Health check                               |
| POST   | `/skill-gap`         | Analyze learner skill gaps                 |
| POST   | `/roadmap`           | Generate personalized roadmap              |
| POST   | `/assessment/submit` | Submit assessment and update learning path |

---

# 📊 Example Skill Gap Request

```json
{
  "career": "ai_engineer",
  "skills": {
    "python": 3,
    "machine_learning": 2,
    "deep_learning": 1
  }
}
```

The backend compares the learner's current proficiency with the selected career requirements.

---

# 🧮 Skill Gap Logic

Conceptually:

```text
Skill Gap = Required Level - Current Level
```

For example:

```text
Required Python = 5
Current Python  = 3

Skill Gap = 5 - 3
          = 2
```

The recommendation engine then considers the learner's dependencies and priorities to decide what should be learned.

---

# 🕸️ DAG-Based Recommendation

The dependency engine ensures that prerequisite skills are completed before dependent skills.

Example:

```text
Python
   ↓
Data Structures
   ↓
Machine Learning
   ↓
Deep Learning
   ↓
Generative AI
   ↓
RAG
```

The system can:

* Build a dependency graph
* Detect invalid/cyclic dependencies
* Calculate dependency depth
* Prioritize skills
* Generate a topological learning order

---

# 🔁 Adaptive Learning

PathFinder continuously improves the roadmap based on assessment results.

```text
Initial Skill Profile
        ↓
Skill Gap Analysis
        ↓
Learning Roadmap
        ↓
Learning
        ↓
Assessment
        ↓
Performance
        ↓
Skill Level Update
        ↓
New Skill Gap
        ↓
Updated Roadmap
```

This allows the learner's journey to change as their skills improve.

---

# 🔐 Authentication

The current prototype provides login/signup functionality using browser-local storage.

> ⚠️ This implementation is intended for demonstration/prototype purposes and should not be considered production-grade authentication.

For production deployment, authentication should be upgraded to include:

* Secure password hashing
* JWT/session authentication
* Database-backed users
* Role-based access control
* Secure token handling
* HTTPS

---

# 🔒 Security

Do not commit sensitive information such as:

```text
.env
API keys
Passwords
Access tokens
Private credentials
```

Use environment variables for secrets.

Example:

```text
.env
```

and make sure `.env` is included in `.gitignore`.

---

# 🚀 Future Enhancements

PathFinder can be extended with:

### AI & Personalization

* Advanced LLM-based career recommendations
* AI resume analysis
* Automatic skill extraction from resumes
* Personalized project generation
* AI interview preparation
* Personalized study schedules

### Data

* PostgreSQL/MongoDB database
* Real-time job APIs
* Real course APIs
* Real learning-resource integrations

### Platform

* Cloud deployment
* Production authentication
* Admin dashboard
* Analytics
* Notifications
* Mobile application

### Career Intelligence

* Resume-to-career matching
* Job-description skill extraction
* Career demand analysis
* Salary insights
* Industry trend analysis

---

# 🎥 Demo Flow

The recommended product demonstration flow is:

```text
1. Landing Page
       ↓
2. Sign Up / Login
       ↓
3. Career Selection
       ↓
4. Skill Onboarding
       ↓
5. Dashboard
       ↓
6. Skill Gap Analysis
       ↓
7. Dependency-Based Roadmap
       ↓
8. Learning Resources
       ↓
9. Projects
       ↓
10. Assessment
       ↓
11. Adaptive Roadmap
       ↓
12. Readiness Score
       ↓
13. Progress & Milestones
       ↓
14. Jobs
       ↓
15. AI Assistant
```

---

# 🌟 Why PathFinder?

Traditional career platforms often answer:

> **"What career should I choose?"**

Learning platforms often answer:

> **"What courses can I take?"**

PathFinder aims to answer the complete question:

> **"Where am I now, where do I want to go, what skills am I missing, what should I learn first, what should I learn next, and how close am I to becoming career-ready?"**

---

# 🏆 Project Impact

PathFinder can help learners:

* Make informed career decisions
* Identify their most important skill gaps
* Avoid learning topics in the wrong order
* Reduce learning-path confusion
* Focus on high-impact skills
* Build practical projects
* Measure progress
* Continuously adapt their learning journey
* Become more career-ready

---

# 📜 License

This project is currently intended as an educational/prototype project.

Add an appropriate open-source license before distributing the project publicly if required.

---

# 👩‍💻 Author

**PathFinder Team**

### AI Career-to-Learning Navigator

Built to bridge the gap between:

```text
Career Discovery
       +
Skill Assessment
       +
Skill Gap Analysis
       +
Dependency-Aware Learning
       +
Adaptive Assessment
       +
Career Readiness
```

**PathFinder — Find your career. Close your gaps. Build your future. 🚀**
