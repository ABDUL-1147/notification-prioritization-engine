from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from .database import Base

class NotificationEvent(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    event_type = Column(String, index=True)
    message = Column(Text)
    source = Column(String)
    priority_hint = Column(String, nullable=True)
    channel = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)
    decision = Column(String)
    explanation = Column(Text)

class NotificationHistory(Base):
    __tablename__ = "history"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    event_type = Column(String, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
