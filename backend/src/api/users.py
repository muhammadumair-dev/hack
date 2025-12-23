from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from src.database import get_db
from src.models.user import User
from src.schemas.user import UserResponse, UserUpdate
from src.utils.auth import get_current_user

router = APIRouter()

@router.get("/preferences", response_model=UserResponse)
async def get_user_preferences(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get current user's preferences"""
    return UserResponse(
        id=current_user.id,
        email=current_user.email,
        preferences=current_user.preferences
    )

@router.put("/preferences", response_model=UserResponse)
async def update_user_preferences(
    user_update: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update current user's preferences"""
    # Update preferences in database
    if user_update.preferences is not None:
        import json
        current_user.preferences = json.dumps(user_update.preferences)

    db.commit()
    db.refresh(current_user)

    return UserResponse(
        id=current_user.id,
        email=current_user.email,
        preferences=current_user.preferences
    )