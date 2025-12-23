from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class TextbookChapterBase(BaseModel):
    title: str
    content: str
    order: int

class TextbookChapterCreate(TextbookChapterBase):
    pass

class TextbookChapterUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    order: Optional[int] = None

class TextbookChapter(TextbookChapterBase):
    id: str
    metadata: Optional[dict] = None

    class Config:
        from_attributes = True

class ChapterSummary(BaseModel):
    id: str
    title: str
    order: int

    class Config:
        from_attributes = True

class TextbookChapterList(BaseModel):
    chapters: List[ChapterSummary]