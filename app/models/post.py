"""
Post 모델 — posts 테이블
"""

from sqlalchemy import BigInteger, Column, ForeignKey, String, Text, Time
from sqlalchemy.sql import func
from app.database import Base


class Post(Base):
    # Supabase에 존재하는 실제 테이블명에 맞춤
    __tablename__ = "post"

    id = Column(BigInteger, primary_key=True)
    user_id = Column(BigInteger, ForeignKey("user.id"), nullable=False)

    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    # Supabase 테이블에서 NOT NULL이라 INSERT 시 값이 필요하다.
    # timestamp가 아니라 time 컬럼이므로 current_time을 사용한다.
    created_at = Column(Time, nullable=False, default=func.current_time())
