from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
from ..database import get_db
from ..services.chapter_service import ChapterService

router = APIRouter()


@router.get("/{chapter_id}")
def get_chapter(
    chapter_id: str,
    skill_level: Optional[str] = Query(None, description="Override user's skill level for content personalization"),
    db: Session = Depends(get_db)
):
    """Get a specific chapter with personalized content"""
    try:
        service = ChapterService(db)
        chapter = service.get_chapter_with_personalization(chapter_id, skill_level)

        if not chapter:
            raise HTTPException(status_code=404, detail="Chapter not found")

        # Return chapter data with personalization
        return {
            "id": chapter.id,
            "module_id": chapter.module_id,
            "title": chapter.title,
            "slug": chapter.slug,
            "content": chapter.content,
            "difficulty_level": chapter.difficulty_level,
            "hardware_requirements": chapter.hardware_requirements,
            "learning_objectives": chapter.learning_objectives,
            "order": chapter.order,
            "created_at": chapter.created_at,
            "updated_at": chapter.updated_at
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))