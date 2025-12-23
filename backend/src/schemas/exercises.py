from pydantic import BaseModel
from typing import List, Optional, Union
from datetime import datetime

class Exercise(BaseModel):
    id: str
    chapter_id: str
    type: str  # multiple_choice, short_answer, coding
    question: str
    options: Optional[List[str]] = None  # For multiple choice
    correct_answer: Optional[Union[int, str]] = None  # Index for MC, actual answer for others
    difficulty: str  # beginner, intermediate, advanced
    explanation: Optional[str] = None

class ExerciseSubmission(BaseModel):
    answer: Union[int, str]  # int for multiple choice, str for short answer

class ExerciseResult(BaseModel):
    submission_id: str
    exercise_id: str
    is_correct: bool
    feedback: str
    score: int
    explanation: Optional[str] = None

class Quiz(BaseModel):
    id: str
    title: str
    chapter_id: str
    exercises: List[Exercise]
    time_limit: Optional[int] = None  # in minutes
    passing_score: int = 70  # percentage

class QuizSubmission(BaseModel):
    answers: List[Union[int, str]]  # List of answers corresponding to exercises

class QuizResult(BaseModel):
    submission_id: str
    quiz_id: str
    score: int
    percentage: float
    passed: bool
    feedback: str
    time_taken: Optional[int] = None  # in seconds