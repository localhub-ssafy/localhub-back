from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.festival import Festival
from app.models.post import Post
from app.schemas.extra import (
    DataSourceInfo,
    HomeSummaryResponse,
)
from app.schemas.festival import FestivalResponse


router = APIRouter(
    prefix="",
    tags=["공통 기능 및 지도"],
)


DbSession = Annotated[
    Session,
    Depends(get_db)
]



# ==================================================
# 메인 통계
# GET /api/v1/home/summary
# ==================================================

@router.get(
    "/home/summary",
    response_model=HomeSummaryResponse,
    summary="메인 홈 화면 대시보드 요약 통계",
)
def get_home_summary(
    db: DbSession,
) -> HomeSummaryResponse:

    festival_count = db.scalar(
        select(func.count(Festival.id))
    ) or 0


    post_count = db.scalar(
        select(func.count(Post.id))
    ) or 0


    region_count = db.scalar(
        select(
            func.count(
                func.distinct(
                    Festival.sigungu_code
                )
            )
        )
    ) or 0


    return HomeSummaryResponse(
        festival_count=festival_count,
        post_count=post_count,
        region_count=region_count,
    )



# ==================================================
# 데이터 출처
# GET /api/v1/data-sources
# ==================================================

@router.get(
    "/data-sources",
    response_model=DataSourceInfo,
    summary="활용 데이터 출처 정보",
)
def get_data_source_info() -> DataSourceInfo:

    return DataSourceInfo(
        provider="한국관광공사 (TourAPI 4.0)",
        dataset_name="국문 관광정보 서비스",
        license_type="공공누리 제3유형 (출처 표시 + 변경 금지)",
        license_url="https://www.kogl.or.kr/info/licenseTypeView.do?licenseType=3",
        origin_url="https://www.data.go.kr/data/15101578/openapi.do",
    )



# ==================================================
# 지역 목록
# GET /api/v1/regions
# ==================================================

@router.get(
    "/regions",
    summary="등록된 지역 코드 목록",
)
def get_regions_list(
    db: DbSession,
) -> list[dict[str, str]]:

    stmt = (
        select(
            Festival.area_code,
            Festival.sigungu_code,
        )
        .distinct()
    )


    results = db.execute(stmt).all()


    return [
        {
            "area_code": r.area_code,
            "sigungu_code": r.sigungu_code,
        }
        for r in results
        if r.area_code
    ]



# ==================================================
# 지역 개수
# GET /api/v1/regions/count
# ==================================================

@router.get(
    "/regions/count",
    summary="등록된 지역 수",
)
def get_regions_count(
    db: DbSession,
) -> dict[str, int]:

    total_regions = db.scalar(
        select(
            func.count(
                func.distinct(
                    Festival.sigungu_code
                )
            )
        )
    ) or 0


    return {
        "total": total_regions
    }



# ==================================================
# 지도 마커 조회
# GET /api/v1/locations
#
# 카카오 지도 영역 기반 검색
# ==================================================

@router.get(
    "/locations",
    response_model=list[FestivalResponse],
    summary="지도 영역 내 축제 마커 조회",
)
def get_locations_for_map(
    db: DbSession,

    sw_lat: float | None = Query(
        None,
        description="남서쪽 위도"
    ),

    sw_lng: float | None = Query(
        None,
        description="남서쪽 경도"
    ),

    ne_lat: float | None = Query(
        None,
        description="북동쪽 위도"
    ),

    ne_lng: float | None = Query(
        None,
        description="북동쪽 경도"
    ),

) -> list[Festival]:

    filters = [
        Festival.latitude.isnot(None),
        Festival.longitude.isnot(None),
    ]


    # 지도 영역 위도 범위
    if (
        sw_lat is not None
        and ne_lat is not None
    ):
        filters.append(
            Festival.latitude.between(
                sw_lat,
                ne_lat,
            )
        )


    # 지도 영역 경도 범위
    if (
        sw_lng is not None
        and ne_lng is not None
    ):
        filters.append(
            Festival.longitude.between(
                sw_lng,
                ne_lng,
            )
        )


    stmt = (
        select(Festival)
        .where(*filters)
        .order_by(
            Festival.source_modified_at.desc(),
            Festival.id.desc(),
        )
    )


    return list(
        db.scalars(stmt).all()
    )



# ==================================================
# 지도 마커 상세
# GET /api/v1/locations/{location_id}
# ==================================================

@router.get(
    "/locations/{location_id}",
    response_model=FestivalResponse,
    summary="지도 마커 상세 조회",
)
def get_location_detail(
    location_id: int,
    db: DbSession,
) -> Festival:


    festival = db.scalar(
        select(Festival)
        .where(
            Festival.id == location_id
        )
    )


    if not festival:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="해당 장소 정보를 찾을 수 없습니다.",
        )


    return festival