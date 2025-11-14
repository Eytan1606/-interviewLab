from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from app.db.base import Base
from app.db.session import engine, SessionLocal
from app.utils.seed import seed
from app.core.config import settings
from app.routers import auth, users, questions, submissions

app = FastAPI(title="InterviewLab API", version="0.1.0")

# CORS (proxy from Vite or direct)
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://frontend:5173",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    # Create tables and seed minimal data
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        seed(db, settings.admin_email, settings.admin_password)

@app.get("/healthz")
def healthz():
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    return {"status": "ok"}

# Routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(questions.router)
app.include_router(submissions.router)
