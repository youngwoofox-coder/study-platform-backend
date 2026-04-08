"""
Room 스키마 — 스터디룸 응답 형태

Phase 1에서는 목록 조회만 한다.
스터디룸은 관리자가 Supabase에서 직접 넣어두는 방식.
"""

from datetime import time
from pydantic import BaseModel


class RoomResponse(BaseModel):
    """스터디룸 응답"""
    id: int
    room_name: str
    min_people: int | None = None
    max_people: int | None = None
    created_at: time | None = None
