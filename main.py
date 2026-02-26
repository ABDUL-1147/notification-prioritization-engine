from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import Base, engine, SessionLocal
from .models import NotificationEvent, NotificationHistory
from .schemas import NotificationInput
from .decision_engine import decide

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Notification Prioritization Engine")
@app.get("/")
def home():
    return {"message": "Notification Prioritization Engine is running"}
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/notify")
def process_notification(event: NotificationInput, db: Session = Depends(get_db)):

    decision, explanation = decide(event, db)

    db_event = NotificationEvent(
        user_id=event.user_id,
        event_type=event.event_type,
        message=event.message,
        source=event.source,
        priority_hint=event.priority_hint,
        channel=event.channel,
        decision=decision,
        explanation=explanation,
    )

    db.add(db_event)

    if decision == "Now":
        history = NotificationHistory(
            user_id=event.user_id,
            event_type=event.event_type,
        )
        db.add(history)

    db.commit()

    return {
        "decision": decision,
        "explanation": explanation
    }

@app.get("/metrics")
def get_metrics(db: Session = Depends(get_db)):

    total = db.query(NotificationEvent).count()
    now = db.query(NotificationEvent).filter(NotificationEvent.decision == "Now").count()
    later = db.query(NotificationEvent).filter(NotificationEvent.decision == "Later").count()
    never = db.query(NotificationEvent).filter(NotificationEvent.decision == "Never").count()

    return {
        "total_events": total,
        "sent_now": now,
        "deferred": later,
        "suppressed": never,
    }
