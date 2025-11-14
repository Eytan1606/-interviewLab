from pydantic import BaseModel

class SubmissionCreate(BaseModel):
    question_slug: str
    language: str
    code: str
