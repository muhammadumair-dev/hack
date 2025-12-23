from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Dict, Optional
from datetime import datetime
import uuid

from src.schemas.exercises import Exercise, ExerciseSubmission, ExerciseResult, Quiz, QuizSubmission, QuizResult
from src.models.user import User
from src.utils.auth import get_current_user

router = APIRouter()

# Sample exercises and quizzes for each chapter
CHAPTER_EXERCISES = {
    "1": [  # Introduction to Physical AI
        {
            "id": "ex1_1",
            "chapter_id": "1",
            "type": "multiple_choice",
            "question": "What is a key characteristic of Physical AI?",
            "options": [
                "Operates only in virtual environments",
                "Embodied in physical systems",
                "Requires no sensors",
                "Functions without real-time constraints"
            ],
            "correct_answer": 1,  # Index of correct option
            "difficulty": "beginner",
            "explanation": "Physical AI is characterized by its embodiment in physical systems, which interact with the real world."
        },
        {
            "id": "ex1_2",
            "chapter_id": "1",
            "type": "short_answer",
            "question": "List two key characteristics of Physical AI mentioned in the chapter.",
            "difficulty": "beginner",
            "explanation": "Physical AI emphasizes embodiment, real-time operation, multi-modal integration, and safety in human environments."
        }
    ],
    "2": [  # Humanoid Robot Anatomy & Design
        {
            "id": "ex2_1",
            "chapter_id": "2",
            "type": "multiple_choice",
            "question": "What is a key design principle for humanoid robots?",
            "options": [
                "Minimal degrees of freedom",
                "Anthropomorphic design for human environment compatibility",
                "Heavy materials for stability",
                "Asymmetrical structure"
            ],
            "correct_answer": 1,
            "difficulty": "intermediate",
            "explanation": "Humanoid robots use anthropomorphic design to operate effectively in human-designed environments."
        },
        {
            "id": "ex2_2",
            "chapter_id": "2",
            "type": "short_answer",
            "question": "Explain the importance of center of mass management in humanoid robot design.",
            "difficulty": "intermediate",
            "explanation": "Center of mass management is crucial for stability and balance during locomotion and manipulation tasks."
        }
    ],
    "3": [  # Sensors and Perception Systems
        {
            "id": "ex3_1",
            "chapter_id": "3",
            "type": "multiple_choice",
            "question": "Which sensor type is used for proprioceptive feedback?",
            "options": [
                "Cameras",
                "Accelerometers",
                "Joint encoders",
                "Microphones"
            ],
            "correct_answer": 2,
            "difficulty": "intermediate",
            "explanation": "Proprioceptive sensors like joint encoders provide information about the robot's own body state."
        }
    ],
    "4": [  # Control Systems and Locomotion
        {
            "id": "ex4_1",
            "chapter_id": "4",
            "type": "multiple_choice",
            "question": "What does ZMP stand for in bipedal locomotion?",
            "options": [
                "Zero Moment Point",
                "Zero Motion Pattern",
                "Zed Motor Position",
                "Zero Momentum Principle"
            ],
            "correct_answer": 0,
            "difficulty": "advanced",
            "explanation": "Zero Moment Point is a key concept in bipedal walking for maintaining balance."
        }
    ],
    "5": [  # Machine Learning for Physical Systems
        {
            "id": "ex5_1",
            "chapter_id": "5",
            "type": "multiple_choice",
            "question": "What is a key challenge for machine learning in physical systems?",
            "options": [
                "Too much available data",
                "Real-time constraints and safety requirements",
                "Lack of computational resources",
                "No need for adaptation"
            ],
            "correct_answer": 1,
            "difficulty": "advanced",
            "explanation": "Physical systems have strict real-time constraints and safety requirements that make learning more challenging."
        }
    ],
    "6": [  # Human-Robot Interaction
        {
            "id": "ex6_1",
            "chapter_id": "6",
            "type": "multiple_choice",
            "question": "What does proxemics refer to in human-robot interaction?",
            "options": [
                "Robot movement speed",
                "Spatial relationships and personal space",
                "Communication protocols",
                "Power management"
            ],
            "correct_answer": 1,
            "difficulty": "intermediate",
            "explanation": "Proxemics refers to the study of spatial relationships and how humans use personal space."
        }
    ]
}

# In-memory storage for exercise submissions (in production, this would be in a database)
EXERCISE_SUBMISSIONS = {}

@router.get("/exercises/chapter/{chapter_id}")
async def get_exercises_for_chapter(chapter_id: str):
    """Get all exercises for a specific chapter"""
    if chapter_id not in CHAPTER_EXERCISES:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Exercises for chapter {chapter_id} not found"
        )

    return {
        "chapter_id": chapter_id,
        "exercises": CHAPTER_EXERCISES[chapter_id]
    }

@router.get("/exercises/{exercise_id}")
async def get_exercise(exercise_id: str):
    """Get a specific exercise by ID"""
    for chapter_exercises in CHAPTER_EXERCISES.values():
        for exercise in chapter_exercises:
            if exercise["id"] == exercise_id:
                return exercise

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Exercise with ID {exercise_id} not found"
    )

@router.post("/exercises/{exercise_id}/submit")
async def submit_exercise(
    exercise_id: str,
    submission: ExerciseSubmission,
    current_user: User = Depends(get_current_user)
):
    """Submit an answer to an exercise"""
    # Find the exercise
    exercise = None
    for chapter_exercises in CHAPTER_EXERCISES.values():
        for ex in chapter_exercises:
            if ex["id"] == exercise_id:
                exercise = ex
                break
        if exercise:
            break

    if not exercise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Exercise with ID {exercise_id} not found"
        )

    # Evaluate the submission
    is_correct = False
    feedback = exercise.get("explanation", "Well done!")

    if exercise["type"] == "multiple_choice":
        is_correct = submission.answer == exercise["correct_answer"]
        if not is_correct:
            feedback = f"Incorrect. {exercise['explanation']}"
    elif exercise["type"] == "short_answer":
        # For short answer, we'd typically use AI to evaluate, but for now we'll just provide feedback
        is_correct = True  # Mark as correct for now
        feedback = f"Thank you for your response. {exercise['explanation']}"

    # Store the submission
    submission_id = str(uuid.uuid4())
    submission_record = {
        "id": submission_id,
        "user_id": current_user.id,
        "exercise_id": exercise_id,
        "chapter_id": exercise["chapter_id"],
        "answer": submission.answer,
        "is_correct": is_correct,
        "feedback": feedback,
        "timestamp": datetime.utcnow(),
        "score": 1 if is_correct else 0
    }

    if current_user.id not in EXERCISE_SUBMISSIONS:
        EXERCISE_SUBMISSIONS[current_user.id] = []
    EXERCISE_SUBMISSIONS[current_user.id].append(submission_record)

    # Update user progress
    from src.api.progress import USER_PROGRESS
    if current_user.id in USER_PROGRESS:
        chapter_id = exercise["chapter_id"]
        if chapter_id in USER_PROGRESS[current_user.id]["chapter_progress"]:
            chapter_progress = USER_PROGRESS[current_user.id]["chapter_progress"][chapter_id]
            chapter_progress["exercises_completed"] = min(
                chapter_progress["exercises_completed"] + 1,
                chapter_progress["total_exercises"]
            )

    return ExerciseResult(
        submission_id=submission_id,
        exercise_id=exercise_id,
        is_correct=is_correct,
        feedback=feedback,
        score=1 if is_correct else 0,
        explanation=exercise.get("explanation", "")
    )

@router.get("/exercises/user/{user_id}/submissions")
async def get_user_exercise_submissions(user_id: str, current_user: User = Depends(get_current_user)):
    """Get all exercise submissions for a user"""
    if current_user.id != user_id and not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this user's submissions"
        )

    user_submissions = EXERCISE_SUBMISSIONS.get(user_id, [])
    return {
        "user_id": user_id,
        "submissions": user_submissions
    }

@router.get("/exercises/user/{user_id}/chapter/{chapter_id}/progress")
async def get_chapter_exercise_progress(user_id: str, chapter_id: str, current_user: User = Depends(get_current_user)):
    """Get exercise progress for a specific user and chapter"""
    if current_user.id != user_id and not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this user's progress"
        )

    # Count total exercises for the chapter
    total_exercises = len(CHAPTER_EXERCISES.get(chapter_id, []))

    # Count completed exercises for this user in this chapter
    user_submissions = EXERCISE_SUBMISSIONS.get(user_id, [])
    completed_exercises = len([
        sub for sub in user_submissions
        if sub["chapter_id"] == chapter_id
    ])

    # Calculate score
    chapter_submissions = [sub for sub in user_submissions if sub["chapter_id"] == chapter_id]
    total_score = sum(sub["score"] for sub in chapter_submissions)
    max_possible_score = len(chapter_submissions)

    return {
        "user_id": user_id,
        "chapter_id": chapter_id,
        "total_exercises": total_exercises,
        "completed_exercises": completed_exercises,
        "remaining_exercises": total_exercises - completed_exercises,
        "total_score": total_score,
        "max_possible_score": max_possible_score,
        "score_percentage": (total_score / max_possible_score * 100) if max_possible_score > 0 else 0
    }