from pydantic import BaseModel, Field



class HRQuestion(BaseModel):
    question: str = Field(
        min_length=2,
        max_length=2000
    )
    conversation_id: str | None = None


class HRAnswer(BaseModel):
    answer: str
    conversation_id: str

class HRQuestion(BaseModel):
    question: str = Field(min_length=2, max_length=2000)
    employee_id: str = Field(min_length=2, max_length=100)
    conversation_id: str | None = None


class HRAnswer(BaseModel):
    answer: str
    conversation_id: str