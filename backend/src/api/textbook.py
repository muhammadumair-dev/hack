from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from src.database import get_db
from src.schemas.textbook import TextbookChapter, TextbookChapterList, ChapterSummary
from src.models.user import User
from src.utils.auth import get_current_user

router = APIRouter()

# In-memory storage for textbook chapters (in production, this would be in a database)
TEXTBOOK_CHAPTERS = [
    {
        "id": "1",
        "title": "Introduction to Physical AI",
        "content": "# Introduction to Physical AI\n\n## Overview\n\nPhysical AI represents a paradigm shift in artificial intelligence, where intelligence is not merely computational but embodied in physical systems. This field combines principles from robotics, machine learning, control theory, and cognitive science to create systems that can interact with the physical world in meaningful ways.\n\n### Key Characteristics\n\n- Embodiment: Physical form and interaction with real world\n- Real-time operation: Continuous decision making\n- Multi-modal integration: Multiple sensory inputs\n- Safety and reliability: Operation in human environments\n\n### Historical Context\n\nThe concept of Physical AI emerged from the need to bridge the gap between traditional AI algorithms and real-world applications. Unlike classical AI that operates in virtual environments, Physical AI must handle uncertainty, noise, and the complexities of the physical world.",
        "order": 1,
        "metadata": {"difficulty": "beginner", "duration": "30 min"}
    },
    {
        "id": "2",
        "title": "Humanoid Robot Anatomy & Design",
        "content": "# Humanoid Robot Anatomy & Design\n\n## Overview\n\nHumanoid robots are designed to mimic human form and function, enabling them to operate effectively in human-designed environments. This chapter explores the mechanical design principles, structural considerations, and component selection that go into creating effective humanoid robots.\n\n### Design Principles\n\n- Anthropomorphic design for human environment compatibility\n- Degrees of freedom for range of motion\n- Center of mass management for stability\n- Modular design for maintenance and upgrades\n\n### Mechanical Components\n\nThe primary components include the head with sensory systems, torso with actuation systems, arms with dexterous manipulation capabilities, and legs for locomotion. Each component must be carefully engineered for weight, strength, and power efficiency.",
        "order": 2,
        "metadata": {"difficulty": "intermediate", "duration": "45 min"}
    },
    {
        "id": "3",
        "title": "Sensors and Perception Systems",
        "content": "# Sensors and Perception Systems\n\n## Overview\n\nSensory systems form the foundation of physical AI, enabling robots to perceive and understand their environment. This chapter covers various sensor types, data fusion techniques, and perception algorithms.\n\n### Sensor Types\n\n- Vision systems: Cameras, depth sensors, thermal imaging\n- Tactile sensors: Force/torque sensors, tactile skins\n- Inertial measurement: Accelerometers, gyroscopes, IMUs\n- Proprioceptive sensors: Joint encoders, motor current sensors\n\n### Data Fusion\n\nSensor fusion combines multiple sensory inputs to create a coherent understanding of the environment. Techniques include Kalman filtering, particle filters, and neural network-based fusion methods.",
        "order": 3,
        "metadata": {"difficulty": "intermediate", "duration": "50 min"}
    },
    {
        "id": "4",
        "title": "Control Systems and Locomotion",
        "content": "# Control Systems and Locomotion\n\n## Overview\n\nControl systems enable robots to move and interact with their environment effectively. This chapter covers fundamental control theory as applied to physical systems and specific locomotion strategies.\n\n### Control Strategies\n\n- Feedback control: PID, state-space methods\n- Model-based control: Inverse dynamics, operational space control\n- Adaptive control: Learning from environmental changes\n- Robust control: Handling model uncertainties\n\n### Locomotion Patterns\n\nBipedal walking requires careful balance control, gait planning, and disturbance rejection. Key concepts include Zero Moment Point (ZMP), Capture Point, and dynamic balance maintenance.",
        "order": 4,
        "metadata": {"difficulty": "advanced", "duration": "60 min"}
    },
    {
        "id": "5",
        "title": "Machine Learning for Physical Systems",
        "content": "# Machine Learning for Physical Systems\n\n## Overview\n\nMachine learning in physical systems differs significantly from traditional ML applications due to real-time constraints, safety requirements, and the need for sample-efficient learning.\n\n### Learning Paradigms\n\n- Reinforcement learning for control policies\n- Imitation learning from human demonstrations\n- Transfer learning between simulation and reality\n- Online learning for adaptation to new environments\n\n### Safety Considerations\n\nLearning systems in physical environments must ensure safety during exploration. Techniques include safe exploration, formal verification of learned policies, and human-in-the-loop learning.",
        "order": 5,
        "metadata": {"difficulty": "advanced", "duration": "55 min"}
    },
    {
        "id": "6",
        "title": "Human-Robot Interaction",
        "content": "# Human-Robot Interaction\n\n## Overview\n\nEffective human-robot interaction is crucial for humanoid robots operating in human environments. This chapter covers communication modalities, social robotics principles, and safety considerations.\n\n### Communication Modalities\n\n- Natural language processing for verbal interaction\n- Gesture recognition and generation\n- Emotional recognition and expression\n- Proxemics and spatial awareness\n\n### Social Robotics\n\nSocial robots must understand and respond appropriately to human social cues. This includes understanding context, maintaining appropriate social distance, and exhibiting socially acceptable behaviors.",
        "order": 6,
        "metadata": {"difficulty": "intermediate", "duration": "40 min"}
    }
]

@router.get("/chapters", response_model=TextbookChapterList)
async def get_all_chapters():
    """Get all textbook chapter summaries"""
    chapters = []
    for chapter in sorted(TEXTBOOK_CHAPTERS, key=lambda x: x["order"]):
        chapters.append(ChapterSummary(
            id=chapter["id"],
            title=chapter["title"],
            order=chapter["order"]
        ))
    return TextbookChapterList(chapters=chapters)

@router.get("/chapters/{chapter_id}", response_model=TextbookChapter)
async def get_chapter(chapter_id: str):
    """Get a specific textbook chapter by ID"""
    for chapter in TEXTBOOK_CHAPTERS:
        if chapter["id"] == chapter_id:
            return TextbookChapter(
                id=chapter["id"],
                title=chapter["title"],
                content=chapter["content"],
                order=chapter["order"],
                metadata=chapter.get("metadata")
            )

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Chapter with ID {chapter_id} not found"
    )

@router.get("/search")
async def search_chapters(query: str):
    """Search textbook content"""
    # Simple search implementation (in production, use full-text search)
    results = []
    for chapter in TEXTBOOK_CHAPTERS:
        if query.lower() in chapter["title"].lower() or query.lower() in chapter["content"].lower():
            results.append({
                "id": chapter["id"],
                "title": chapter["title"],
                "order": chapter["order"],
                "preview": chapter["content"][:200] + "..." if len(chapter["content"]) > 200 else chapter["content"]
            })

    return {"results": results}