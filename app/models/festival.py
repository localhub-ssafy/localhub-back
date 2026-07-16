from datetime import datetime, timezone, date

from sqlalchemy import (
    Date,
    DateTime,
    Float,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Festival(Base):
    __tablename__ = "festivals"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    content_id: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        unique=True,
        index=True,
    )

    content_type_id: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
    )

    title: Mapped[str] = mapped_column(
        String(300),
        nullable=False,
        index=True,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )


    # JSON YYYYMMDD → DB DATE 저장
    event_start_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    event_end_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )


    address1: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    address2: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    zipcode: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )

    telephone: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )


    longitude: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    latitude: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    map_level: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )


    # 지역 코드
    area_code: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        index=True,
    )

    sigungu_code: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        index=True,
    )


    # 카테고리
    category1: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    category2: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    category3: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )


    # 분류 코드
    classification1: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    classification2: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    classification3: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )


    # 이미지
    image_url: Mapped[str | None] = mapped_column(
        String(2000),
        nullable=True,
    )

    thumbnail_url: Mapped[str | None] = mapped_column(
        String(2000),
        nullable=True,
    )


    # 저작권
    copyright_code: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )


    # 법정동 코드
    legal_region_code: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )

    legal_sigungu_code: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )


    # 원본 데이터 생성/수정 시간
    source_created_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    source_modified_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )


    # DB 관리 시간
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=utc_now,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=utc_now,
        onupdate=utc_now,
    )


    # Festival 1 : N Post
    posts = relationship(
        "Post",
        back_populates="festival",
    )