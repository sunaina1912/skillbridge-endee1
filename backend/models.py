from pydantic import BaseModel, Field
from typing import List, Optional

class QueryRequest(BaseModel):
    question: str = Field(..., min_length=5)
    persona: str = Field(default="general")

class Source(BaseModel):
    title: str
    persona: Optional[str]
    stage: Optional[str]
    score: Optional[float]
    chunk: str

class QueryResponse(BaseModel):
    answer: str
    sources: List[Source]