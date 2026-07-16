from datetime import datetime
from pydantic import BaseModel, Field
from typing import Optional


class PostBase(BaseModel):
    category: str = Field(..., description="게시판 카테고리 (축제, 공연, 행사, 화장실 등)")
    title: str = Field(..., min_length=1, max_length=150, description="글 제목")
    content: str = Field(..., description="글 내용")
    rating: Optional[str] = Field(None, description="별점")
    festival_id: Optional[int] = Field(None, description="관련 축제 고유 ID")


class PostCreate(PostBase):
    password: str = Field(..., min_length=4, description="수정/삭제용 평문 비밀번호")


class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    rating: Optional[str] = None
    category: Optional[str] = None


class PostPasswordVerify(BaseModel):
    password: str = Field(..., description="비밀번호 확인")


class PostResponse(PostBase):
    id: int
    view_count: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class PostListResponse(BaseModel):
    items: list[PostResponse]
    page: int
    size: int
    total: int
    total_pages: int