# Notification Prioritization Engine

## Features
- Now / Later / Never classification
- Duplicate prevention (5-min cooldown)
- Alert fatigue control (max 5 per 10 min)
- Promotional deferral
- Expiry handling
- Explainable decisions
- Metrics endpoint
- Fail-safe logic

## Run Locally

pip install -r requirements.txt
uvicorn app.main:app --reload

Open:
http://127.0.0.1:8000/docs
