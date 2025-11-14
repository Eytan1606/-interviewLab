from fastapi import Depends, APIRouter, HTTPException
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from app.utils.deps import get_db
from app.schemas.user import UserOut
from app.schemas.auth import Token, LoginRequest, RegisterRequest
from app.models.user import User
from app.core.security import create_access_token

router = APIRouter(prefix="/api/auth", tags=["auth"])
pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.post("/register", response_model=UserOut)
def register(request: RegisterRequest, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == request.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed_password = pwd.hash(request.password[:72])
    user = User(email=request.email, hashed_password=hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@router.post("/login", response_model=Token)
def login(body: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == body.email).first()
    if not user or not pwd.verify(body.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    token = create_access_token(subject=user.email)
    return Token(access_token=token)
