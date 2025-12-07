from sqlalchemy import Column, Integer, String, DateTime, Boolean, JSON
from sqlalchemy.sql import func
from ..database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    skill_level = Column(String, default="beginner")  # enum: 'beginner', 'intermediate', 'advanced'
    hardware_profile = Column(JSON, default={})  # JSON object containing user's hardware capabilities
    language_preference = Column(String, default="en")  # Preferred language code (e.g., 'en', 'ur')
    learning_progress = Column(JSON, default={})  # JSON object tracking progress per module/chapter
    auth_provider = Column(String)  # Authentication provider (e.g., 'email', 'google', 'github')
    is_active = Column(Boolean, default=True)