from pydantic import BaseModel
from typing import Optional



# --- 메인 홈 통계 정보 ---
class HomeSummaryResponse(BaseModel):
    festival_count: int
    post_count: int
    region_count: int


# --- 데이터 출처 라이선스 정보 ---
class DataSourceInfo(BaseModel):
    provider: str
    dataset_name: str
    license_type: str
    license_url: str
    origin_url: str