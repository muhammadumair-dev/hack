from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class ChapterProgress(BaseModel):
    chapter_id: str
    completed: bool
    progress_percentage: int
    time_spent: int  # in seconds
    last_accessed: Optional[datetime] = None
    exercises_completed: int
    total_exercises: int

class UserProgress(BaseModel):
    user_id: str
    total_chapters: int
    completed_chapters: List[str]
    in_progress_chapters: List[str]
    completion_percentage: float
    chapter_progress: List[ChapterProgress]
    last_accessed: Optional[datetime] = None
    created_at: Optional[datetime] = None

class ProgressUpdate(BaseModel):
    completed: Optional[bool] = None
    progress_percentage: Optional[int] = None
    time_spent: Optional[int] = None
    exercises_completed: Optional[int] = None
    total_exercises: Optional[int] = None