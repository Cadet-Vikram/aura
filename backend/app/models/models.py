from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    phone_number = Column(String, unique=True, index=True, nullable=False)
    role = Column(String, default="public") # public, authority
    hashed_password = Column(String, nullable=True) # Nullable for OTP users
    created_at = Column(DateTime, default=datetime.utcnow)

    reports = relationship("Report", back_populates="reporter")

class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    reporter_id = Column(Integer, ForeignKey("users.id"))
    report_type = Column(String) # MISSING, SIGHTED
    status = Column(String, default="OPEN")
    description = Column(Text, nullable=True)
    child_name = Column(String, nullable=True)
    age_approx = Column(Integer, nullable=True)
    gender = Column(String, nullable=True)
    
    # Location
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    address_text = Column(String, nullable=True)
    
    image_path = Column(String, nullable=True)
    face_embedding = Column(Text, nullable=True) # Stored as JSON string or similar for SQLite
    
    created_at = Column(DateTime, default=datetime.utcnow)

    reporter = relationship("User", back_populates="reports")
