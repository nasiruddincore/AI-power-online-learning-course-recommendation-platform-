🎓 AI power+(online-learning-course-recommendation-platform)

🚀 AI power+(online-learning-course-recommendation-platform) — A full-stack Online Learning Management System (LMS) and Hybrid Course Recommendation Platform combining Next.js, NestJS, Prisma, PostgreSQL, Redis, Meilisearch, FastAPI, and a multi-color Streamlit Simulation Studio.

📋 Table of Contents

📌 Extended Project Description

✨ Key Features

🏗️ System Architecture & Data Flow

🛠️ Tech Stack

📂 Folder Structure

💻 Windows PowerShell Setup & Execution Guide

🔌 Core API & Recommender Endpoints

🧪 Virtual Simulation & Verification Walkthrough

📸 Screenshots & Proof Checklist

🔒 Security Best Practices

🎓 Learning Outcomes

📌 Extended Project Description

The AI power+(online-learning-course-recommendation-platform) (Online Learning & Course Recommendation Platform) is an industry-oriented full-stack EdTech and learning intelligence system built to solve "choice paralysis" and low completion rates across modern digital learning portals. Learners navigating large course catalogs often struggle to identify which courses match their current skills, career goals, and learning history. This platform bridges structured Learning Management System (LMS) workflows—such as JWT-secured authentication, course enrollment, lesson playback, 90% watch-progress tracking, and automated checkpoint quizzes—with personalized course discovery across home feeds, "Because you watched / Similar courses" panels, and role-based skill-gap roadmaps.

Engineered with a clean, decoupled microservices architecture, the system pairs a NestJS + Prisma + PostgreSQL core transactional API (supported by Redis and Meilisearch for fast filtered catalog discovery) with a dedicated Python FastAPI hybrid recommendation engine combining TF-IDF content similarity, weighted user-course interaction co-occurrence (VIEW, WISHLIST, ENROLL, START_LESSON, FINISH_LESSON, QUIZ_PASS, RATE), and target-vs-current skill-gap scoring. Alongside a Next.js + Tailwind CSS learner web interface, the repository includes a multi-color Streamlit Course Recommendation & Simulation Studio (apps/streamlit/app.py) for testing multiple student profiles, inspecting skill gaps, simulating learner events, and verifying recommendation outputs locally via Windows PowerShell or Docker Compose.

✨ Key Features

🔐 JWT Authentication & Role Support: Secure user registration and login (STUDENT, INSTRUCTOR, ADMIN) with bcryptjs password hashing, helmet security headers, and ValidationPipe DTO guards.

🧠 Hybrid Recommendation Engine (FastAPI):

For You Feed (/recommend/user): Blends TF-IDF content similarity (0.65) with weighted interaction co-occurrence (0.35) and cold-start popularity fallbacks.

Similar Courses (/recommend/similar): Computes cosine similarity across course titles, subtitles, descriptions, tags, and skills plus co-enrollment signals.

Skill-Gap Analyzer (/recommend/skillgap): Compares user_skills vs target_skills, highlights missing competencies, and prioritizes courses covering those exact gaps.

📈 Enrollments, Lesson Progress & Quizzes: Tracks seconds watched per lesson, auto-completes lessons at >= 90% watch threshold, grades checkpoint MCQs against passPct (70%), and marks enrollments COMPLETED.

🎨 Multi-Color Streamlit Simulation Studio: Interactive multi-tab dashboard with gradient hero banners, color-coded KPI cards, 5+ pre-configured learner profiles (student-demo-1 to student-frontend-5 + custom IDs), skill-gap pills, and a live event simulator that syncs directly to FastAPI /_load.

🔍 Search & Indexing Ready: Normalized Prisma schema with composite unique constraints and Meilisearch/Redis integration via Docker Compose.

🏗️ System Architecture & Data Flow

┌───────────────────────────┐      ┌─────────────────────────────────────┐
│   Next.js Web App (:3000) │      │  Streamlit Simulation Studio (:8501)│
│  Catalog • Player • Recs  │      │  For You • Similar • Skill-Gap Lab  │
└─────────────┬─────────────┘      └──────────────────┬──────────────────┘
              │                                       │
              ▼                                       ▼
┌───────────────────────────┐      ┌─────────────────────────────────────┐
│    NestJS LMS API (:3001) │─────▶│   FastAPI Recommender (:8000)       │
│  Auth • Enroll • Progress │      │  TF-IDF • Co-occurrence • Skill-Gap │
│  Quizzes • Interactions   │      └─────────────────────────────────────┘
└──────┬─────────────┬──────┘
       │             │
       ▼             ▼
┌─────────────┐ ┌──────────────┐
│ PostgreSQL  │ │ Redis &      │
│ (Prisma ORM)│ │ Meilisearch  │
└─────────────┘ └──────────────┘


🛠️ Tech Stack

Layer

Technologies

Frontend & Simulation UI

Next.js 15, React 19, TypeScript, Tailwind CSS, Streamlit

Core LMS Backend

Node.js, NestJS 10, Prisma ORM, JWT, bcryptjs, class-validator, helmet

Recommender Microservice

Python 3.11+, FastAPI, Uvicorn, Pandas, NumPy, Scikit-Learn (TfidfVectorizer, cosine_similarity)

Data, Cache & Search

PostgreSQL 16, Redis 7, Meilisearch v1.12

DevOps & Containerization

Docker, Docker Compose, Windows PowerShell

📂 Folder Structure

online-learning-course-recommendation-platform/
├── apps/
│   ├── api/                        # NestJS + Prisma + PostgreSQL Core LMS API
│   │   ├── prisma/
│   │   │   ├── schema.prisma       # Normalized models (User, Course, Lesson, Enrollment, Progress, Quiz, Interaction)
│   │   │   └── seed.ts             # Seed script for instructor, student, skills, courses & quizzes
│   │   ├── src/
│   │   │   ├── auth/               # AuthController, AuthService, AuthModule, JwtAuthGuard
│   │   │   ├── enrollments/        # EnrollmentsController (enroll, 90% lesson progress, quiz grading)
│   │   │   ├── prisma/             # PrismaService lifecycle management
│   │   │   ├── app.controller.ts   # Health check endpoint
│   │   │   ├── app.module.ts       # Root NestJS module
│   │   │   └── main.ts             # Bootstrap with Helmet, CORS, CookieParser & ValidationPipe
│   │   ├── nest-cli.json
│   │   ├── package.json
│   │   └── tsconfig.json
│   ├── reco/                       # Python FastAPI Hybrid Recommendation Service
│   │   ├── app.py                  # /health, /_load, /recommend/user, /recommend/similar, /recommend/skillgap
│   │   └── requirements.txt
│   ├── streamlit/                  # Multi-Color Streamlit Recommender & Simulation Studio
│   │   ├── app.py                  # Interactive UI with multi-student profiles, skill-gap cards & event simulator
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   └── web/                        # Next.js Learner Frontend
│       └── package.json
├── infra/
│   ├── docker-compose.yml          # PostgreSQL, Redis, Meilisearch, API, Reco, Web & Streamlit
│   └── .env.example                # Safe environment variable template
├── .gitignore
└── README.md


💻 Windows PowerShell Setup & Execution Guide

Note for Windows Users: Always wrap paths containing spaces in double quotes ("..."), and use python -m ... when launching Python tools (pip, uvicorn, streamlit) to avoid Windows Application Control blocks on virtual environment .exe shims.

1. Navigate to Project Root & Configure Environment

Set-Location "F:\IIT DELHI-1\IIP Project- Fullstack development-2026\online-learning-course-recommendation-platform"

if (-not (Test-Path ".\infra\.env")) {
  Copy-Item ".\infra\.env.example" ".\infra\.env"
}


2. Terminal 1 — Start Databases & NestJS Core LMS API (:3001)

Set-Location "F:\IIT DELHI-1\IIP Project- Fullstack development-2026\online-learning-course-recommendation-platform"
docker compose -f ".\infra\docker-compose.yml" up -d db redis meili

Set-Location ".\apps\api"
$env:DATABASE_URL = "postgresql://postgres:password@localhost:5432/lms_db?schema=public"
npm install
npx prisma generate
npx prisma db push
npx ts-node .\prisma\seed.ts
npm run start:dev


3. Terminal 2 — Start FastAPI Hybrid Recommender (:8000)

Set-Location "F:\IIT DELHI-1\IIP Project- Fullstack development-2026\online-learning-course-recommendation-platform\apps\reco"
python -m pip install -r requirements.txt
python -m uvicorn app:app --reload --port 8000


4. Terminal 3 — Start Multi-Color Streamlit Simulation Studio (:8501)

Set-Location "F:\IIT DELHI-1\IIP Project- Fullstack development-2026\online-learning-course-recommendation-platform\apps\streamlit"
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.port 8501


5. Terminal 4 — Start Next.js Web Frontend (:3000)

Set-Location "F:\IIT DELHI-1\IIP Project- Fullstack development-2026\online-learning-course-recommendation-platform\apps\web"
npm install
npm run dev


🌐 Local Service URLs

Streamlit Recommendation & Simulation Studio: http://localhost:8501

FastAPI Recommender & Swagger Docs: http://localhost:8000/docs

NestJS Core LMS API: http://localhost:3001/health

Next.js Learner Web App: http://localhost:3000

Meilisearch Engine: http://localhost:7700

🔌 Core API & Recommender Endpoints

NestJS LMS API (http://localhost:3001)

Method

Endpoint

Auth

Description

GET

/health

Public

API health status check

POST

/auth/register

Public

Register a new user with optional targetSkills

POST

/auth/login

Public

Authenticate user and issue signed JWT token

GET

/enrollments/me

JWT

Retrieve current learner's enrollments, skills, lessons & progress

POST

/enrollments/:courseId

JWT

Enroll learner in a course and log ENROLL interaction

POST

/enrollments/:courseId/progress

JWT

Record secondsWatched; auto-completes lesson at >= 90%

POST

/enrollments/:courseId/quiz

JWT

Grade MCQ answers and mark enrollment COMPLETED on pass

FastAPI Hybrid Recommender (http://localhost:8000)

Method

Endpoint

Description

GET

/health

Check loaded course and interaction event counts

POST

/_load

Ingest courses & interaction events and fit TF-IDF cosine matrix

GET

/recommend/user?user_id=...&k=12

Hybrid personalized recommendations (content + co-occurrence)

GET

/recommend/similar?course_id=...&k=8

Similar courses ("Because you watched...")

POST

/recommend/skillgap

Compare user_skills vs target_skills and rank gap-closing courses

🧪 Virtual Simulation & Verification Walkthrough

Sync Catalog & Events: Open http://localhost:8501, click Push Catalog & Events to /_load in the sidebar to populate the FastAPI TF-IDF and co-occurrence matrices.

Switch Learner Profiles: Test multiple built-in student IDs (student-demo-1, student-ml-2, student-backend-3, student-devops-4, student-frontend-5, or any custom ID) and observe how personalized feeds and skill gaps adapt dynamically.

Simulate Learner Events: In the Courses & Event Simulator tab, log ENROLL, FINISH_LESSON, or QUIZ_PASS events for a student ID and re-fetch their For You Feed to verify real-time adaptation.

Verify Backend API Flow: Log in as seeded student student@lms.local (Password123!) via POST http://localhost:3001/auth/login, enroll in course-reco-systems, report >= 90% watch duration, and pass the checkpoint quiz.

📸 Screenshots & Proof Checklist

Store captured verification screenshots in docs/screenshots/:

[ ] streamlit_for_you_feed.png — Multi-color Streamlit Studio showing gradient KPI cards and personalized course cards.

[ ] streamlit_similar_courses.png — Reference course card and ranked similar course recommendations.

[ ] streamlit_skill_gap.png — Covered vs missing target skill badges and gap-closing course recommendations.

[ ] fastapi_swagger_docs.png — FastAPI /docs showing /_load, /recommend/user, /recommend/similar, and /recommend/skillgap.

[ ] nestjs_api_running.png — Terminal output showing API running on http://localhost:3001 with 0 errors.

🔒 Security Best Practices

Never commit .env files containing real database passwords, JWT_SECRET, or MEILI_MASTER_KEY values.

Always commit infra/.env.example as a safe configuration template and keep .env listed in .gitignore.

🎓 Learning Outcomes

Designing a decoupled multi-service EdTech architecture separating transactional NestJS/PostgreSQL APIs from a Python FastAPI ML recommender.

Implementing hybrid recommendation pipelines combining TF-IDF NLP similarity, weighted event co-occurrence, cold-start fallbacks, and skill-gap analysis.

Building interactive data & simulation interfaces in Streamlit alongside type-safe TypeScript backends with Prisma ORM.
