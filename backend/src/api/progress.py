from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Dict, Optional
from datetime import datetime
import uuid

from src.schemas.progress import UserProgress, ChapterProgress, ProgressUpdate
from src.models.user import User
from src.utils.auth import get_current_user

router = APIRouter()

# In-memory storage for user progress (in production, this would be in a database)
USER_PROGRESS = {}

@router.get("/progress/{user_id}", response_model=UserProgress)
async def get_user_progress(user_id: str, current_user: User = Depends(get_current_user)):
    """Get progress for a specific user"""
    if current_user.id != user_id and not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this user's progress"
        )

    if user_id not in USER_PROGRESS:
        # Initialize user progress if not exists
        USER_PROGRESS[user_id] = {
            "user_id": user_id,
            "total_chapters": 6,  # Based on our textbook chapters
            "completed_chapters": [],
            "in_progress_chapters": [],
            "chapter_progress": {},
            "last_accessed": datetime.utcnow(),
            "created_at": datetime.utcnow()
        }

    user_progress = USER_PROGRESS[user_id]

    # Calculate completion percentage
    total_chapters = user_progress["total_chapters"]
    completed_count = len(user_progress["completed_chapters"])
    completion_percentage = (completed_count / total_chapters) * 100 if total_chapters > 0 else 0

    # Format chapter progress
    formatted_chapters = []
    for chapter_id, progress_data in user_progress["chapter_progress"].items():
        formatted_chapters.append(ChapterProgress(
            chapter_id=chapter_id,
            completed=progress_data.get("completed", False),
            progress_percentage=progress_data.get("progress_percentage", 0),
            time_spent=progress_data.get("time_spent", 0),
            last_accessed=progress_data.get("last_accessed"),
            exercises_completed=progress_data.get("exercises_completed", 0),
            total_exercises=progress_data.get("total_exercises", 0)
        ))

    return UserProgress(
        user_id=user_progress["user_id"],
        total_chapters=user_progress["total_chapters"],
        completed_chapters=user_progress["completed_chapters"],
        in_progress_chapters=user_progress["in_progress_chapters"],
        completion_percentage=completion_percentage,
        chapter_progress=formatted_chapters,
        last_accessed=user_progress["last_accessed"],
        created_at=user_progress["created_at"]
    )

@router.post("/progress/{user_id}/chapter/{chapter_id}")
async def update_chapter_progress(
    user_id: str,
    chapter_id: str,
    progress_update: ProgressUpdate,
    current_user: User = Depends(get_current_user)
):
    """Update progress for a specific chapter"""
    if current_user.id != user_id and not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this user's progress"
        )

    # Validate chapter ID
    valid_chapters = ["1", "2", "3", "4", "5", "6"]  # Based on our textbook
    if chapter_id not in valid_chapters:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Chapter with ID {chapter_id} not found"
        )

    # Initialize user progress if not exists
    if user_id not in USER_PROGRESS:
        USER_PROGRESS[user_id] = {
            "user_id": user_id,
            "total_chapters": 6,
            "completed_chapters": [],
            "in_progress_chapters": [],
            "chapter_progress": {},
            "last_accessed": datetime.utcnow(),
            "created_at": datetime.utcnow()
        }

    user_data = USER_PROGRESS[user_id]

    # Update chapter progress
    if chapter_id not in user_data["chapter_progress"]:
        user_data["chapter_progress"][chapter_id] = {
            "completed": False,
            "progress_percentage": 0,
            "time_spent": 0,
            "last_accessed": datetime.utcnow(),
            "exercises_completed": 0,
            "total_exercises": 5  # Default number of exercises per chapter
        }

    chapter_data = user_data["chapter_progress"][chapter_id]

    # Update progress based on the request
    if progress_update.progress_percentage is not None:
        chapter_data["progress_percentage"] = progress_update.progress_percentage

    if progress_update.time_spent is not None:
        chapter_data["time_spent"] = progress_update.time_spent

    if progress_update.exercises_completed is not None:
        chapter_data["exercises_completed"] = progress_update.exercises_completed

    if progress_update.completed is not None:
        chapter_data["completed"] = progress_update.completed
        chapter_data["last_accessed"] = datetime.utcnow()

        # Update user's overall progress
        if progress_update.completed and chapter_id not in user_data["completed_chapters"]:
            user_data["completed_chapters"].append(chapter_id)
            # Remove from in-progress if it was there
            if chapter_id in user_data["in_progress_chapters"]:
                user_data["in_progress_chapters"].remove(chapter_id)
        elif not progress_update.completed and chapter_id in user_data["completed_chapters"]:
            user_data["completed_chapters"].remove(chapter_id)
            if chapter_id not in user_data["in_progress_chapters"]:
                user_data["in_progress_chapters"].append(chapter_id)

    user_data["last_accessed"] = datetime.utcnow()

    return {
        "message": "Progress updated successfully",
        "chapter_id": chapter_id,
        "user_id": user_id,
        "progress": chapter_data
    }

@router.get("/progress/{user_id}/leaderboard")
async def get_leaderboard(user_id: str, current_user: User = Depends(get_current_user)):
    """Get leaderboard ranking for the user"""
    if current_user.id != user_id and not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view leaderboard for this user"
        )

    # Calculate all user completion percentages
    user_completions = []
    for uid, progress in USER_PROGRESS.items():
        total = progress.get("total_chapters", 1)
        completed = len(progress.get("completed_chapters", []))
        percentage = (completed / total) * 100 if total > 0 else 0
        user_completions.append({
            "user_id": uid,
            "completion_percentage": percentage,
            "completed_chapters": completed,
            "total_chapters": total
        })

    # Sort by completion percentage (descending)
    user_completions.sort(key=lambda x: x["completion_percentage"], reverse=True)

    # Find user's rank
    user_rank = None
    for i, user_data in enumerate(user_completions):
        if user_data["user_id"] == user_id:
            user_rank = i + 1
            break

    return {
        "user_rank": user_rank,
        "total_users": len(user_completions),
        "leaderboard": user_completions[:10]  # Top 10 users
    }