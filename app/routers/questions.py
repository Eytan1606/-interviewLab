from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.utils.deps import get_db
from app.models.question import Question
from app.schemas.question import QuestionListItem, QuestionDetail

router = APIRouter(prefix="/api/questions", tags=["questions"])

@router.get("/", response_model=list[QuestionListItem])
def list_questions(db: Session = Depends(get_db)):
    return db.query(Question).all()

@router.get("/{slug}", response_model=QuestionDetail)
def get_question(slug: str, db: Session = Depends(get_db)):
    q = db.query(Question).filter(Question.slug == slug).first()
    if not q:
        raise HTTPException(status_code=404, detail="Question not found")
    return q
