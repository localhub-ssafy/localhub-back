import calendar
import math
from datetime import date
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.festival import Festival
from app.schemas.festival import (
    FestivalListResponse,
    FestivalResponse,
)


router = APIRouter(
    prefix="/festivals",
    tags=["축제"],
)


DbSession = Annotated[
    Session,
    Depends(get_db)
]


# =====================================================
# 축제 목록 조회
# GET /api/v1/festivals
# =====================================================

@router.get(
    "",
    response_model=FestivalListResponse,
    summary="축제 목록 조회",
)
def get_festivals(

    db: DbSession,

    q: Annotated[
        str | None,
        Query(
            min_length=1,
            max_length=100,
            description="축제명 또는 주소 검색어",
        ),
    ] = None,


    start_year: Annotated[
        int | None,
        Query(
            description="축제 시작 연도 (예: 2026)"
        ),
    ] = None,


    start_month: Annotated[
        int | None,
        Query(
            ge=1,
            le=12,
            description="축제 시작 월 (예: 10)"
        ),
    ] = None,


    start_day: Annotated[
        int | None,
        Query(
            ge=1,
            le=31,
            description="축제 시작 일 (예: 3)"
        ),
    ] = None,


    area_code: Annotated[
        str | None,
        Query(
            description="지역 코드"
        ),
    ] = None,


    sigungu_code: Annotated[
        str | None,
        Query(
            description="시군구 코드"
        ),
    ] = None,


    page: Annotated[
        int,
        Query(
            ge=1,
            description="페이지 번호",
        ),
    ] = 1,


    size: Annotated[
        int,
        Query(
            ge=1,
            le=100,
            description="페이지 크기",
        ),
    ] = 20,


) -> FestivalListResponse:


    filters = []


    # ----------------------------
    # 검색어
    # ----------------------------

    if q:

        keyword = f"%{q.strip()}%"

        filters.append(
            or_(
                Festival.title.ilike(keyword),
                Festival.address1.ilike(keyword),
                Festival.address2.ilike(keyword),
            )
        )



    # ----------------------------
    # 지역
    # ----------------------------

    if area_code:

        filters.append(
            Festival.area_code == area_code
        )


    if sigungu_code:

        filters.append(
            Festival.sigungu_code == sigungu_code
        )



    # ----------------------------
    # 날짜 검색
    # SQLite DATE 대응
    # ----------------------------

    if start_year:

        filters.append(
            Festival.event_start_date >= date(
                start_year,
                1,
                1,
            )
        )

        filters.append(
            Festival.event_start_date < date(
                start_year + 1,
                1,
                1,
            )
        )



    if start_month:


        if not start_year:

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="월 검색은 연도와 함께 입력해주세요.",
            )


        filters.append(
            Festival.event_start_date >= date(
                start_year,
                start_month,
                1,
            )
        )


        if start_month == 12:

            next_month = date(
                start_year + 1,
                1,
                1,
            )

        else:

            next_month = date(
                start_year,
                start_month + 1,
                1,
            )


        filters.append(
            Festival.event_start_date < next_month
        )



    if start_day:

        if not start_year or not start_month:

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="일 검색은 연도와 월이 필요합니다.",
            )


        search_date = date(
            start_year,
            start_month,
            start_day,
        )


        filters.append(
            Festival.event_start_date <= search_date
        )


        filters.append(
            Festival.event_end_date >= search_date
        )



    # ----------------------------
    # 전체 개수
    # ----------------------------

    count_statement = select(
        func.count(Festival.id)
    )


    if filters:

        count_statement = count_statement.where(
            *filters
        )


    total = db.scalar(
        count_statement
    ) or 0



    # ----------------------------
    # 목록 조회
    # ----------------------------

    statement = (
        select(Festival)
        .order_by(
            Festival.source_modified_at.desc(),
            Festival.id.desc(),
        )
        .offset(
            (page - 1) * size
        )
        .limit(size)
    )


    if filters:

        statement = statement.where(
            *filters
        )



    festivals = list(
        db.scalars(statement).all()
    )



    total_pages = (
        math.ceil(total / size)
        if total > 0
        else 0
    )



    items = []



    for festival in festivals:


        items.append(
            FestivalResponse(

                id=festival.id,

                content_id=festival.content_id,

                content_type_id=festival.content_type_id,


                title=festival.title,

                description=festival.description,


                event_start_date=festival.event_start_date,

                event_end_date=festival.event_end_date,


                address1=festival.address1,

                address2=festival.address2,


                area_code=festival.area_code,

                sigungu_code=festival.sigungu_code,


                telephone=festival.telephone,

                zipcode=festival.zipcode,


                longitude=festival.longitude,

                latitude=festival.latitude,

                map_level=festival.map_level,


                category1=festival.category1,

                category2=festival.category2,

                category3=festival.category3,


                classification1=festival.classification1,

                classification2=festival.classification2,

                classification3=festival.classification3,


                image_url=festival.image_url,

                thumbnail_url=festival.thumbnail_url,


                copyright_code=festival.copyright_code,


                legal_region_code=festival.legal_region_code,

                legal_sigungu_code=festival.legal_sigungu_code,


                source_created_at=festival.source_created_at,

                source_modified_at=festival.source_modified_at,


                created_at=festival.created_at,

                updated_at=festival.updated_at,
            )
        )



    return FestivalListResponse(

        items=items,

        page=page,

        size=size,

        total=total,

        total_pages=total_pages,

    )



# =====================================================
# 일별 진행 축제 개수
# GET /api/v1/festivals/daily-count
# =====================================================

@router.get(
    "/daily-count",
    summary="일별 진행 중인 축제 수 조회",
)
def get_daily_festival_counts(

    db: DbSession,

    year: int = Query(
        ...,
        description="조회 연도"
    ),

    month: int = Query(
        ...,
        description="조회 월"
    ),

):

    _, last_day = calendar.monthrange(
        year,
        month,
    )


    festivals = list(
        db.scalars(
            select(Festival)
            .where(
                Festival.event_start_date.isnot(None),
                Festival.event_end_date.isnot(None),
            )
        ).all()
    )


    result = {}


    for day in range(1, last_day + 1):

        current = date(
            year,
            month,
            day,
        )


        count = 0


        for festival in festivals:

            if (
                festival.event_start_date
                <= current
                <= festival.event_end_date
            ):
                count += 1



        result[
            f"{year}-{month:02d}-{day:02d}"
        ] = count



    return result



# =====================================================
# 전체 축제 개수
# GET /api/v1/festivals/count
# =====================================================

@router.get(
    "/count",
    summary="등록된 전체 축제 수",
)
def get_festival_count(
    db: DbSession,
):

    total = db.scalar(
        select(func.count(Festival.id))
    ) or 0


    return {
        "total": total
    }



# =====================================================
# 축제 상세
# GET /api/v1/festivals/{content_id}
# =====================================================

@router.get(
    "/{content_id}",
    response_model=FestivalResponse,
    summary="축제 상세 조회",
)
def get_festival(

    content_id: str,

    db: DbSession,

):

    festival = db.scalar(
        select(Festival)
        .where(
            Festival.content_id == content_id
        )
    )


    if festival is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="축제 정보를 찾을 수 없습니다.",
        )


    return festival