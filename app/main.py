from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import SessionLocal, engine
from app.models import Base, LoginEvent as DBLoginEvent

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="IAM Risk Engine")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Pydantic model for login input
class LoginEvent(BaseModel):
    user: str
    country: str
    device: str
    mfa_attempts: int = 0
    time: str = None

# POST /login endpoint
@app.post("/login")
def login(event: LoginEvent, db: Session = Depends(get_db)):
    db_event = DBLoginEvent(
        user=event.user,
        country=event.country,
        device=event.device,
        mfa_attempts=event.mfa_attempts,
        time=datetime.strptime(event.time, "%H:%M:%S") if event.time else datetime.utcnow()
    )
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return {"status": "success", "event_id": db_event.id}

# GET /events endpoint
@app.get("/events")
def get_events(db: Session = Depends(get_db)):
    events = db.query(DBLoginEvent).all()
    return {"events": [
        {
            "id": e.id,
            "user": e.user,
            "country": e.country,
            "device": e.device,
            "time": e.time.strftime("%Y-%m-%d %H:%M:%S"),
            "mfa_attempts": e.mfa_attempts
        } for e in events
    ]}
