from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from ..database import Base


class Chapter(Base):
    __tablename__ = "chapters"

    id = Column(String, primary_key=True, index=True)
    module_id = Column(String, ForeignKey("modules.id"), nullable=False)
    title = Column(String, nullable=False)
    slug = Column(String, unique=True, nullable=False, index=True)
    content = Column(Text)  # The chapter content in Markdown format
    difficulty_level = Column(String, default="beginner")  # enum: 'beginner', 'intermediate', 'advanced'
    hardware_requirements = Column(String)  # JSON object specifying required hardware/simulators
    learning_objectives = Column(String)  # JSON array of learning objectives for the chapter
    order = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())