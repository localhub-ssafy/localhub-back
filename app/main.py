from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.db.database import Base, engine
from app.models.festival import Festival  # noqa: F401
from app.models.post import Post          # 모델 추가 등록
from app.routers import chat, festivals, posts, extra


@asynccontextmanager
async def lifespan(app: FastAPI):
    # SQLite 테이블 자가 생성
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="광주·전라 지역 축제 및 커뮤니티 API",
    lifespan=lifespan,
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API 명세 및 버전 표준에 맞게 라우터 일괄 Include 처리
app.include_router(
    festivals.router,
    prefix="/api/v1",
)
app.include_router(
    posts.router,
    prefix="/api/v1",
)
app.include_router(
    extra.router,
    prefix="/api/v1",
)
app.include_router(
    chat.router,
    prefix="/api/v1",
)


@app.get(
    "/health",
    tags=["서버"],
    summary="서버 상태 확인",
)
def health_check() -> dict[str, str]:
    return {
        "status": "ok",
        "service": settings.app_name,
    }