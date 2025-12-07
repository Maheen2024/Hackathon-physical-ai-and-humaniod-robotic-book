from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from ..database import Base


class ContentBlock(Base):
    __tablename__ = "content_blocks"

    id = Column(String, primary_key=True, index=True)
    chapter_id = Column(String, ForeignKey("chapters.id"), nullable=False)
    content = Column(Text, nullable=False)  # The actual content text
    content_type = Column(String, default="text")  # enum: 'text', 'code', 'diagram', 'exercise', 'example'
    difficulty_level = Column(String, default="beginner")  # enum: 'beginner', 'intermediate', 'advanced'
    embedding_id = Column(String)  # Reference to the vector embedding in Qdrant
    order = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())