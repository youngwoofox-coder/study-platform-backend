"""
StudyRoom 모델 — study_rooms 테이블
"""

from sqlalchemy import Column, Integer, String, DateTime, BigInteger, Time
from sqlalchemy.sql import func
from app.database import Base


class StudyRoom(Base):
    # Supabase에 존재하는 실제 테이블명에 맞춤
    __tablename__ = "study_room"

    id = Column(BigInteger, primary_key=True)
    room_name = Column(String, nullable=False)
    min_people = Column(BigInteger, nullable=True)
    max_people = Column(BigInteger, nullable=True)
    created_at = Column(Time, nullable=True)
