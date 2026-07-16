from typing import Literal

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]

    content: str = Field(
        min_length=1,
        max_length=1000,
        description="이전 사용자 또는 챗봇 메시지",
    )


class ChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=500,
        description="현재 사용자가 입력한 메시지",
    )

    # 축제 상세 페이지에서 챗봇을 열었을 경우 전달
    festival_id: int | None = Field(
        default=None,
        ge=1,
        description="현재 선택된 축제의 DB ID",
    )

    # localStorage에 저장한 최근 대화
    history: list[ChatMessage] = Field(
        default_factory=list,
        max_length=10,
        description="최근 대화 기록",
    )


class ChatResponse(BaseModel):
    reply: str