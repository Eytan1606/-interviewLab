from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, Text
from app.db.base import Base

class Question(Base):
    __tablename__ = "questions"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    difficulty: Mapped[str] = mapped_column(String(50), default="easy")
    language: Mapped[str] = mapped_column(String(50), default="python")
    body_md: Mapped[str] = mapped_column(Text, default="")
    starter_code: Mapped[str | None] = mapped_column(Text, nullable=True)
