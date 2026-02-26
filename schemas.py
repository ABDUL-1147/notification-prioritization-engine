from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class NotificationInput(BaseModel):
    user_id: str
    event_type: str
    message: str
    source: str
    priority_hint: Optional[str] = None
    channel: str
    timestamp: Optional[datetime] = None
    expires_at: Optional[datetime] = None
