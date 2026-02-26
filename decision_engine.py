from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from .models import NotificationHistory
from .rules import (
    is_high_priority,
    is_promotional,
    is_expired,
    COOLDOWN_MINUTES,
    MAX_PER_10_MIN,
)

def check_duplicate(db: Session, event):
    recent = (
        db.query(NotificationHistory)
        .filter(
            NotificationHistory.user_id == event.user_id,
            NotificationHistory.event_type == event.event_type,
        )
        .order_by(NotificationHistory.timestamp.desc())
        .first()
    )

    if recent:
        time_diff = datetime.utcnow() - recent.timestamp
        if time_diff.seconds < COOLDOWN_MINUTES * 60:
            return True

    return False

def check_frequency(db: Session, event):
    ten_minutes_ago = datetime.utcnow() - timedelta(minutes=10)

    count = (
        db.query(NotificationHistory)
        .filter(
            NotificationHistory.user_id == event.user_id,
            NotificationHistory.timestamp > ten_minutes_ago,
        )
        .count()
    )

    return count >= MAX_PER_10_MIN

def decide(event, db: Session):
    try:
        if is_expired(event):
            return "Never", "Notification expired"

        if check_duplicate(db, event):
            return "Never", "Duplicate within cooldown period"

        if is_high_priority(event):
            return "Now", "High priority event"

        if check_frequency(db, event) and is_promotional(event):
            return "Later", "User in noisy period - promotional deferred"

        if is_promotional(event):
            return "Later", "Promotional notification"

        return "Now", "Default rule applied"

    except Exception as e:
        return "Now", f"Fail-safe triggered: {str(e)}"
