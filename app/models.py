from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class LoginEvent(Base):
    __tablename__ = "login_events"

    id = Column(Integer, primary_key=True, index=True)
    user = Column(String, index=True)
    country = Column(String)
    device = Column(String)
    time = Column(DateTime, default=datetime.utcnow)
    mfa_attempts = Column(Integer, default=0)
