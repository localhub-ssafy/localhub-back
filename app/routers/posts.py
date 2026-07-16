import math
from typing import Annotated, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import Float, cast, func, or_, select
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.post import Post
from app.schemas.post import (
    PostCreate,
    PostListResponse,
    PostPasswordVerify,
    PostResponse,
    PostUpdate,
)

router = APIRouter(
    prefix="/posts",
    tags=["커뮤니티"],
)

DbSession = Annotated[Session, Depends(get_db)]


@router.post(
    "",
    response_model=PostResponse,
    status_code=status.HTTP_201_CREATED,
    summary="후기 작성",
)
def create_post(payload: PostCreate, db: DbSession) -> Post:
    db_post = Post(
        category=payload.category,
        title=payload.title,
        content=payload.content,
        password=payload.password,  # 평문 비밀번호 단순 저장
        rating=payload.rating,
        festival_id=payload.festival_id,
    )
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post


@router.get(
    "",
    response_model=PostListResponse,
    summary="후기 목록 조회 및 검색/필터링",
)
def get_posts(
    db: DbSession,
    category: Optional[str] = Query(None, description="카테고리 필터"),
    festival_id: Optional[int] = Query(None, description="축제 ID 필터"),
    q: Optional[str] = Query(None, description="제목 또는 내용 검색어"),
    page: int = Query(1, ge=1, description="페이지 번호"),
    size: int = Query(10, ge=1, le=100, description="페이지 크기"),
) -> PostListResponse:
    filters = []

    if category:
        filters.append(Post.category == category)

    if festival_id is not None:
        filters.append(Post.festival_id == festival_id)

    if q:
        keyword = f"%{q.strip()}%"
        filters.append(
            or_(
                Post.title.ilike(keyword),
                Post.content.ilike(keyword),
            )
        )

    count_stmt = select(func.count(Post.id))
    if filters:
        count_stmt = count_stmt.where(*filters)

    total = db.scalar(count_stmt) or 0

    stmt = select(Post)

    if filters:
        stmt = stmt.where(*filters)

    stmt = (
        stmt.order_by(Post.id.desc())
        .offset((page - 1) * size)
        .limit(size)
    )

    posts = list(db.scalars(stmt).all())
    total_pages = math.ceil(total / size) if total > 0 else 0

    return PostListResponse(
        items=posts,
        page=page,
        size=size,
        total=total,
        total_pages=total_pages,
    )

@router.get(
    "/festival/{festival_id}/rating-summary",
    summary="축제별 평균 별점 조회",
)
def get_festival_rating_summary(
    festival_id: int,
    db: DbSession,
) -> dict:
    stmt = select(
        func.avg(
            cast(Post.rating, Float)
        ).label("average_rating"),
        func.count(Post.rating).label("rating_count"),
    ).where(
        Post.festival_id == festival_id,
        Post.rating.is_not(None),
    )

    result = db.execute(stmt).one()

    average_rating = result.average_rating
    rating_count = result.rating_count or 0

    return {
        "festival_id": festival_id,
        "average_rating": (
            round(float(average_rating), 1)
            if average_rating is not None
            else None
        ),
        "rating_count": rating_count,
    }

@router.get(
    "/{post_id}",
    response_model=PostResponse,
    summary="후기 상세 보기",
)
def get_post(post_id: int, db: DbSession) -> Post:
    db_post = db.scalar(select(Post).where(Post.id == post_id))
    if not db_post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="게시글을 찾을 수 없습니다.",
        )

    # 조회수 (view_count) 1 증가 비즈니스 로직 적용
    db_post.view_count += 1
    db.commit()
    db.refresh(db_post)
    return db_post


@router.patch(
    "/{post_id}",
    response_model=PostResponse,
    summary="후기 수정",
)
def update_post(
    post_id: int,
    payload: PostUpdate,
    password: str = Query(..., description="등록시 입력했던 비밀번호"),
    db: DbSession = None,
) -> Post:
    db_post = db.scalar(select(Post).where(Post.id == post_id))
    if not db_post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="게시글을 찾을 수 없습니다.",
        )

    # 평문 패스워드 일치 판단
    if db_post.password != password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="비밀번호가 일치하지 않습니다.",
        )

    # 정보 업데이트
    update_data = payload.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_post, key, value)

    db.commit()
    db.refresh(db_post)
    return db_post


@router.delete(
    "/{post_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="후기 삭제",
)
def delete_post(
    post_id: int,
    verification: PostPasswordVerify,
    db: DbSession,
) -> None:
    db_post = db.scalar(select(Post).where(Post.id == post_id))
    if not db_post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="게시글을 찾을 수 없습니다.",
        )

    if db_post.password != verification.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="비밀번호가 일치하지 않습니다.",
        )

    db.delete(db_post)
    db.commit()