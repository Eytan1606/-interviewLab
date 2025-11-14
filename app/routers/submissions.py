from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.utils.deps import get_db, get_current_active_user
from app.models.submission import Submission
from app.models.question import Question
from app.models.user import User
from app.schemas.submission import SubmissionCreate

router = APIRouter(prefix="/api/submissions", tags=["submissions"])

@router.post("/")
def submit_code(body: SubmissionCreate, db: Session = Depends(get_db), user: User = Depends(get_current_active_user)):
    q = db.query(Question).filter(Question.slug == body.question_slug).first()
    if not q:
        raise HTTPException(status_code=404, detail="Question not found")
    sub = Submission(
        user_id=user.id,
        question_id=q.id,
        language=body.language,
        code=body.code,
        verdict="pending"
    )
    db.add(sub)
    db.commit()
    db.refresh(sub)
    return {"id": sub.id, "verdict": sub.verdict}
# חייב לבדוק את החיבור לשרת כי זה קורס 
