from datetime import datetime, date

from pydantic import BaseModel, ConfigDict, Field


class FestivalResponse(BaseModel):

    id: int

    content_id: str
    content_type_id: str

    title: str

    description: str | None = None


    # 축제 기간
    event_start_date: date | None = None
    event_end_date: date | None = None

    address1: str | None = None
    address2: str | None = None


    area_code: str | None = None
    sigungu_code: str | None = None


    telephone: str | None = None
    zipcode: str | None = None


    longitude: float | None = None
    latitude: float | None = None

    map_level: int | None = None



    category1: str | None = None
    category2: str | None = None
    category3: str | None = None


    classification1: str | None = None
    classification2: str | None = None
    classification3: str | None = None



    image_url: str | None = None
    thumbnail_url: str | None = None

    copyright_code: str | None = None



    legal_region_code: str | None = None
    legal_sigungu_code: str | None = None



    source_created_at: datetime | None = None
    source_modified_at: datetime | None = None


    created_at: datetime
    updated_at: datetime



    model_config = ConfigDict(
        from_attributes=True
    )



class FestivalListResponse(BaseModel):

    items: list[FestivalResponse]

    page: int = Field(
        ge=1
    )

    size: int = Field(
        ge=1
    )

    total: int = Field(
        ge=0
    )

    total_pages: int = Field(
        ge=0
    )