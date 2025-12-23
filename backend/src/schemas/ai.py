from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class AIQueryRequest(BaseModel):
    query: str
    user_id: Optional[str] = None

class AIResponse(BaseModel):
    response: str
    source_chapters: List[str]
    query_id: Optional[str] = None

class AIQuery(BaseModel):
    id: str
    user_id: Optional[str]
    query_text: str
    timestamp: datetime
    source_chapters: List[str]

    class Config:
        from_attributes = True

class AIQueryResponse(BaseModel):
    query: AIQuery
    response: AIResponse

    class Config:
        from_attributes = True