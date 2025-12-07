from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from ..database import Base


class Translation(Base):
    __tablename__ = "translations"

    id = Column(String, primary_key=True, index=True)
    content_block_id = Column(String, ForeignKey("content_blocks.id"), nullable=False)
    language_code = Column(String, nullable=False)  # Language code (e.g., 'ur', 'es')
    translated_content = Column(Text, nullable=False)  # The translated content
    status = Column(String, default="pending")  # enum: 'pending', 'translated', 'reviewed'
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())