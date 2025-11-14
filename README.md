# InterviewLab

_A full-stack practice platform for technical interviews – built end-to-end by a software engineering student._

---

## 🚀 Overview

**InterviewLab** is a full-stack web application that lets developers practice coding interview questions in a way that feels closer to a real product than a single LeetCode tab.

The platform includes:

- User registration & login  
- A questions catalog with detailed problem statements and starter code  
- A submissions flow that stores each attempt in a database  
- A modern React + TypeScript frontend talking to a FastAPI backend  

This project is my way to practice **real-world backend & full-stack engineering**: authentication, data modeling, API design, containers, and a production-style frontend.

---

## ✨ Key Features

- 🔐 **Authentication & Authorization**
  - JWT-based login / register flow
  - Protected API routes for authenticated users

- 🧩 **Questions Catalog**
  - List of coding interview questions
  - Per-question page with:
    - Title, description (Markdown)
    - Difficulty
    - Starter code for the chosen language

- 📝 **Submission Flow**
  - Write code directly in the browser
  - Send submissions to the backend
  - Each attempt is stored in PostgreSQL with:
    - User
    - Question
    - Language
    - Code
    - Verdict (currently `pending` – ready for future evaluation engine)

- 🧱 **Modern Full-Stack Stack**
  - FastAPI + SQLAlchemy + PostgreSQL on the backend
  - React + TypeScript + Vite on the frontend
  - Docker / docker-compose for easy local setup

- 🧪 **Seed Data**
  - Automatic creation of:
    - Admin user (configurable)
    - Sample coding question with starter code

---

## 🧬 Tech Stack

**Backend**

- Python, FastAPI
- SQLAlchemy 2.0 style ORM
- PostgreSQL
- JWT auth (`python-jose`)
- Password hashing (`passlib[bcrypt]`)

**Frontend**

- React 18
- TypeScript
- Vite
- Axios

**Infrastructure**

- Docker & docker-compose
- Environment-based configuration

---

## 🏗 Architecture at a Glance

High-level structure:

```text
backend/
  app/
    main.py             # FastAPI application, router mounting, startup logic
    config.py           # Settings (DB URL, JWT config, admin seed user)
    security.py         # JWT creation, password hashing utilities
    db/
      base.py           # SQLAlchemy Base
      session.py        # Engine + SessionLocal
    models/
      user.py           # User model (email, hashed_password, is_admin)
      question.py       # Question model (title, slug, body_md, starter_code, ...)
      submission.py     # Submission model (user, question, code, verdict, ...)
    routers/
      auth.py           # /api/auth/register, /api/auth/login
      users.py          # /api/users/me
      questions.py      # /api/questions, /api/questions/{slug}
      submissions.py    # /api/submissions
    utils/
      deps.py           # get_db, get_current_user, get_current_active_user
      seed.py           # Seed admin + sample question

frontend/
  index.html
  package.json
  tsconfig.json
  vite.config.ts
  src/
    main.tsx           # React root, React Router setup
    App.tsx            # Layout + navigation
    api.ts             # Axios instance
    errors.ts          # Error helpers
    Login.tsx
    Register.tsx
    Questions.tsx      # Question list page
    QuestionView.tsx   # Single question + submission form

docker-compose.yml     # backend, frontend, postgres services
Dockerfile             # backend container build
