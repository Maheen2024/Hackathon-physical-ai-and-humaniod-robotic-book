from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.chapter import Chapter
from uuid import uuid4


class ChapterService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_chapters(self) -> List[Chapter]:
        """Get all chapters"""
        return self.db.query(Chapter).order_by(Chapter.order).all()

    def get_chapter_by_id(self, chapter_id: str) -> Optional[Chapter]:
        """Get a specific chapter by ID"""
        return self.db.query(Chapter).filter(Chapter.id == chapter_id).first()

    def get_chapters_by_module(self, module_id: str) -> List[Chapter]:
        """Get all chapters for a specific module"""
        return self.db.query(Chapter).filter(
            Chapter.module_id == module_id
        ).order_by(Chapter.order).all()

    def get_chapter_with_personalization(self, chapter_id: str, skill_level: str = None) -> Optional[Chapter]:
        """Get a chapter with personalization based on skill level"""
        chapter = self.db.query(Chapter).filter(Chapter.id == chapter_id).first()

        # In a real implementation, this would return different content based on skill level
        # For now, we return the chapter as is
        if chapter and skill_level:
            # Apply personalization logic here based on skill_level
            # This would involve returning different content variations
            pass

        return chapter

    def create_chapter(self, module_id: str, title: str, slug: str, content: str = None,
                      difficulty_level: str = "beginner", hardware_requirements: str = None,
                      learning_objectives: str = None, order: int = 0) -> Chapter:
        """Create a new chapter"""
        chapter = Chapter(
            id=str(uuid4()),
            module_id=module_id,
            title=title,
            slug=slug,
            content=content,
            difficulty_level=difficulty_level,
            hardware_requirements=hardware_requirements,
            learning_objectives=learning_objectives,
            order=order
        )
        self.db.add(chapter)
        self.db.commit()
        self.db.refresh(chapter)
        return chapter

    def update_chapter(self, chapter_id: str, **kwargs) -> Optional[Chapter]:
        """Update a chapter"""
        chapter = self.db.query(Chapter).filter(Chapter.id == chapter_id).first()
        if not chapter:
            return None

        for key, value in kwargs.items():
            setattr(chapter, key, value)

        self.db.commit()
        self.db.refresh(chapter)
        return chapter

    def delete_chapter(self, chapter_id: str) -> bool:
        """Delete a chapter"""
        chapter = self.db.query(Chapter).filter(Chapter.id == chapter_id).first()
        if not chapter:
            return False

        self.db.delete(chapter)
        self.db.commit()
        return True