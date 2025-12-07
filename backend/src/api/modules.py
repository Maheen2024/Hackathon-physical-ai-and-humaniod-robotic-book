from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.module import Module
from ..services.module_service import ModuleService

router = APIRouter()


@router.get("/", response_model=List[dict])
def get_modules(
    db: Session = Depends(get_db)
):
    """Get all modules"""
    try:
        service = ModuleService(db)
        modules = service.get_all_modules()

        # Convert to dict format for response
        result = []
        for module in modules:
            result.append({
                "id": module.id,
                "title": module.title,
                "slug": module.slug,
                "description": module.description,
                "order": module.order,
                "created_at": module.created_at,
                "updated_at": module.updated_at
            })

        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{module_id}", response_model=dict)
def get_module(
    module_id: str,
    db: Session = Depends(get_db)
):
    """Get a specific module and its chapters"""
    try:
        service = ModuleService(db)
        result = service.get_module_with_chapters(module_id)

        if not result:
            raise HTTPException(status_code=404, detail="Module not found")

        module = result["module"]
        chapters = result["chapters"]

        return {
            "id": module.id,
            "title": module.title,
            "slug": module.slug,
            "description": module.description,
            "order": module.order,
            "created_at": module.created_at,
            "updated_at": module.updated_at,
            "chapters": [
                {
                    "id": chapter.id,
                    "title": chapter.title,
                    "slug": chapter.slug,
                    "difficulty_level": chapter.difficulty_level,
                    "order": chapter.order,
                    "created_at": chapter.created_at,
                    "updated_at": chapter.updated_at
                } for chapter in chapters
            ]
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))