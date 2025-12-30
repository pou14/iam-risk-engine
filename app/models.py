from sqlalchemy import Column, Integer, String, Float, DateTime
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

class UserProfile(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True)
    user = Column(String, unique=True, index=True)
    avg_login_hour = Column(Float)      # Average login time in hours
    countries = Column(String)          # CSV of known countries
    devices = Column(String)            # CSV of known devices
    avg_mfa_attempts = Column(Float)