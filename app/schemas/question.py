from pydantic import BaseModel

class QuestionListItem(BaseModel):
    id: int
    title: str
    slug: str
    difficulty: str
    model_config = {"from_attributes": True}

class QuestionDetail(BaseModel):
    id: int
    title: str
    body_md: str
    language: str
    starter_code: str | None = None
    model_config = {"from_attributes": True}
