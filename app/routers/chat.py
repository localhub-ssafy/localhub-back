import logging
from typing import Annotated

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import (
    ChatServiceError,
    answer_chat,
)


logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/chat",
    tags=["챗봇"],
)


DbSession = Annotated[
    Session,
    Depends(get_db),
]


@router.post(
    "",
    response_model=ChatResponse,
    summary="광주·전라 지역 축제 안내 챗봇",
)
def chatbot_interaction(
    payload: ChatRequest,
    db: DbSession,
) -> ChatResponse:
    try:
        return answer_chat(
            db=db,
            payload=payload,
        )

    except ChatServiceError as exc:
        logger.exception(
            "챗봇 응답 생성 실패"
        )

        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=str(exc),
        ) from exc

    except Exception as exc:
        logger.exception(
            "챗봇 처리 중 예상하지 못한 오류"
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="챗봇 처리 중 오류가 발생했습니다.",
        ) from exc