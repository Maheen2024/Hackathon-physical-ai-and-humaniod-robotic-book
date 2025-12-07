from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from ..database import Base


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(String, primary_key=True, index=True)
    session_id = Column(String, ForeignKey("chat_sessions.id"), nullable=False)
    sender_type = Column(String, nullable=False)  # enum: 'user', 'ai'
    content = Column(Text, nullable=False)  # The message content
    context = Column(String)  # JSON object containing context information (e.g., selected text, chapter reference)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    relevant_content_ids = Column(String)  # JSON array of content block IDs used to generate AI response