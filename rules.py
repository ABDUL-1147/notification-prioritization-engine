from datetime import datetime

COOLDOWN_MINUTES = 5
MAX_PER_10_MIN = 5

HIGH_PRIORITY_TYPES = ["security_alert", "payment_failed"]
PROMOTIONAL_TYPES = ["promotion", "marketing"]

def is_high_priority(event):
    return event.event_type in HIGH_PRIORITY_TYPES

def is_promotional(event):
    return event.event_type in PROMOTIONAL_TYPES

def is_expired(event):
    if event.expires_at:
        return datetime.utcnow() > event.expires_at
    return False
