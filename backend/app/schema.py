from datetime import date, datetime

from pydantic import BaseModel, Field


class AttemptIn(BaseModel):
    prompt: str = Field(min_length=1, max_length=280)
    name: str = Field(min_length=1, max_length=32)
    sid: str = Field(min_length=8, max_length=64)


class AttemptOut(BaseModel):
    n: int
    prompt: str
    tokens: int
    reply: str
    correct: bool
    left: int
    best: int | None = None


class QuestionOut(BaseModel):
    id: int
    day: date
    text: str
    tries: int
    left: int
    best: int | None = None
    attempts: list[AttemptOut] = []


class Row(BaseModel):
    rank: int
    name: str
    prompt: str
    tokens: int
    created: datetime


class BoardOut(BaseModel):
    rows: list[Row]
