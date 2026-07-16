from datetime import datetime, timezone

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


def utc_now():
    return datetime.now(timezone.utc)


class Post(Base):

    __tablename__ = "posts"


    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )


    category: Mapped[str] = mapped_column(
        String(300),
        nullable=False,
    )


    title: Mapped[str] = mapped_column(
        String(300),
        nullable=False,
    )


    content: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )


    password: Mapped[str] = mapped_column(
        String(300),
        nullable=False,
    )


    rating: Mapped[str | None] = mapped_column(
        String(300),
        nullable=True,
    )


    view_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )


    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=utc_now,
    )


    updated_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        onupdate=utc_now,
    )


    festival_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "festivals.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )


    festival = relationship(
        "Festival",
        back_populates="posts",
    )