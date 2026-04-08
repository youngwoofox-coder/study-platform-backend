"""
User 모델 — users 테이블을 파이썬 클래스로 정의한 것

Supabase(DB)에 이미 만들어둔 users 테이블이 있다.
SQLAlchemy가 이 클래스를 보고 "아, users 테이블은 이렇게 생겼구나"를 이해한다.

즉, DB 테이블의 '설계도'를 파이썬 코드로 옮긴 것.
"""

from sqlalchemy import BigInteger, Column, String, Text, Time
from sqlalchemy.dialects.postgresql import JSONB
from app.database import Base


class User(Base):
    """
    users 테이블 정의

    Base를 상속받으면 SQLAlchemy가 이 클래스를 DB 테이블로 인식한다.
    """

    # 이 클래스가 어떤 테이블에 매핑되는지 지정
    # 이걸 안 쓰면 SQLAlchemy가 어떤 테이블인지 모른다
    # Supabase에 존재하는 실제 테이블명에 맞춤
    __tablename__ = "user"

    # ── 컬럼 정의 ──
    # Column(타입, 옵션) 형태로 쓴다
    # 파이썬 변수명 = DB 컬럼명 (같으면 자동 매핑)

    # primary_key=True: 이 컬럼이 각 행을 구분하는 고유 번호 (PK)
    # DB에서 자동으로 1, 2, 3... 증가한다 (SERIAL)
    id = Column(BigInteger, primary_key=True)

    # Supabase 실제 스키마 기준
    password = Column(Text, nullable=False)
    profile = Column(JSONB, nullable=True)
    email = Column(Text, nullable=False)
    nickname = Column(Text, nullable=False)
    created_at = Column(Time, nullable=True)
