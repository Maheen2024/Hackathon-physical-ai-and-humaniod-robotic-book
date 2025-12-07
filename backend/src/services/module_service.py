from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.module import Module
from ..models.chapter import Chapter
from uuid import uuid4


class ModuleService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_modules(self) -> List[Module]:
        """Get all modules"""
        return self.db.query(Module).order_by(Module.order).all()

    def get_module_by_id(self, module_id: str) -> Optional[Module]:
        """Get a specific module by ID"""
        return self.db.query(Module).filter(Module.id == module_id).first()

    def get_module_with_chapters(self, module_id: str) -> Optional[dict]:
        """Get a module with all its chapters"""
        module = self.db.query(Module).filter(Module.id == module_id).first()
        if not module:
            return None

        chapters = self.db.query(Chapter).filter(
            Chapter.module_id == module_id
        ).order_by(Chapter.order).all()

        return {
            "module": module,
            "chapters": chapters
        }

    def create_module(self, title: str, slug: str, description: str = None, order: int = 0) -> Module:
        """Create a new module"""
        module = Module(
            id=str(uuid4()),
            title=title,
            slug=slug,
            description=description,
            order=order
        )
        self.db.add(module)
        self.db.commit()
        self.db.refresh(module)
        return module

    def update_module(self, module_id: str, **kwargs) -> Optional[Module]:
        """Update a module"""
        module = self.db.query(Module).filter(Module.id == module_id).first()
        if not module:
            return None

        for key, value in kwargs.items():
            setattr(module, key, value)

        self.db.commit()
        self.db.refresh(module)
        return module

    def delete_module(self, module_id: str) -> bool:
        """Delete a module"""
        module = self.db.query(Module).filter(Module.id == module_id).first()
        if not module:
            return False

        self.db.delete(module)
        self.db.commit()
        return True