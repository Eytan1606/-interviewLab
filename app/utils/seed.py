from sqlalchemy.orm import Session
from passlib.context import CryptContext
from app.models.user import User
from app.models.question import Question

pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")

def seed(db: Session, admin_email: str, admin_password: str) -> None:
    # admin user
    admin = db.query(User).filter(User.email == admin_email).first()
    if not admin:
        admin = User(email=admin_email, hashed_password=pwd.hash(admin_password), is_admin=True)
        db.add(admin)

    # demo question
    q = db.query(Question).filter(Question.slug == "two-sum").first()
    if not q:
        db.add(Question(
            title="Two Sum",
            slug="two-sum",
            difficulty="easy",
            language="python",
            body_md="Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.",
            starter_code="""
def two_sum(nums: list[int], target: int) -> list[int]:
    # Write your solution here
    pass
""".strip()
        ))
    db.commit()
