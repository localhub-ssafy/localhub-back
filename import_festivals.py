import argparse
import json
from datetime import datetime, date
from pathlib import Path
from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.database import Base, SessionLocal, engine
from app.models.festival import Festival
from app.models.post import Post


def empty_to_none(value: Any):
    """
    빈 문자열을 None으로 변환
    """
    if value is None:
        return None

    if isinstance(value, str):
        value = value.strip()

        if value == "":
            return None

    return value



def parse_float(value: Any) -> float | None:
    """
    문자열 좌표값을 float 변환
    """

    value = empty_to_none(value)

    if value is None:
        return None

    try:
        return float(value)

    except ValueError:
        return None



def parse_int(value: Any) -> int | None:
    """
    문자열 숫자를 int 변환
    """

    value = empty_to_none(value)

    if value is None:
        return None

    try:
        return int(value)

    except ValueError:
        return None



def parse_event_date(value: str | None) -> date | None:
    """
    YYYYMMDD → DATE 변환

    예:
    20260924
    ↓
    2026-09-24
    """

    value = empty_to_none(value)

    if value is None:
        return None

    try:
        return datetime.strptime(
            value,
            "%Y%m%d",
        ).date()

    except ValueError:
        return None



def parse_source_datetime(
    value: str | None,
) -> datetime | None:
    """
    YYYYMMDDHHMMSS → datetime 변환
    """

    value = empty_to_none(value)

    if value is None:
        return None

    try:
        return datetime.strptime(
            value,
            "%Y%m%d%H%M%S",
        )

    except ValueError:
        return None



def build_festival_data(
    item: dict[str, Any],
) -> dict[str, Any]:

    content_id = empty_to_none(
        item.get("contentid")
    )

    title = empty_to_none(
        item.get("title")
    )

    content_type_id = empty_to_none(
        item.get("contenttypeid")
    )


    if not content_id:
        raise ValueError(
            "contentid가 없는 데이터입니다."
        )


    if not title:
        raise ValueError(
            f"title이 없는 데이터입니다. "
            f"contentid={content_id}"
        )


    if not content_type_id:
        raise ValueError(
            f"contenttypeid가 없는 데이터입니다. "
            f"contentid={content_id}"
        )


    return {

        # 기본 정보
        "content_id": content_id,

        "content_type_id": content_type_id,

        "title": title,


        # 추가된 설명 데이터
        "description": empty_to_none(
            item.get("description")
        ),


        # 날짜 DATE 변환
        "event_start_date": parse_event_date(
            item.get("eventStartDate")
        ),

        "event_end_date": parse_event_date(
            item.get("eventEndDate")
        ),



        # 주소
        "address1": empty_to_none(
            item.get("addr1")
        ),

        "address2": empty_to_none(
            item.get("addr2")
        ),


        # 지역 코드
        "area_code": empty_to_none(
            item.get("areacode")
        ),

        "sigungu_code": empty_to_none(
            item.get("sigungucode")
        ),



        # 전화 / 우편번호
        "telephone": empty_to_none(
            item.get("tel")
        ),

        "zipcode": empty_to_none(
            item.get("zipcode")
        ),



        # 위치 정보
        "longitude": parse_float(
            item.get("mapx")
        ),

        "latitude": parse_float(
            item.get("mapy")
        ),

        "map_level": parse_int(
            item.get("mlevel")
        ),



        # 카테고리
        "category1": empty_to_none(
            item.get("cat1")
        ),

        "category2": empty_to_none(
            item.get("cat2")
        ),

        "category3": empty_to_none(
            item.get("cat3")
        ),



        # 분류
        "classification1": empty_to_none(
            item.get("lclsSystm1")
        ),

        "classification2": empty_to_none(
            item.get("lclsSystm2")
        ),

        "classification3": empty_to_none(
            item.get("lclsSystm3")
        ),



        # 이미지
        "image_url": empty_to_none(
            item.get("firstimage")
        ),

        "thumbnail_url": empty_to_none(
            item.get("firstimage2")
        ),



        # 저작권
        "copyright_code": empty_to_none(
            item.get("cpyrhtDivCd")
        ),



        # 법정동 코드
        "legal_region_code": empty_to_none(
            item.get("lDongRegnCd")
        ),

        "legal_sigungu_code": empty_to_none(
            item.get("lDongSignguCd")
        ),



        # 원본 데이터 생성/수정일
        "source_created_at": parse_source_datetime(
            item.get("createdtime")
        ),

        "source_modified_at": parse_source_datetime(
            item.get("modifiedtime")
        ),
    }




def import_festivals(
    json_path: str,
    reset: bool = False,
):

    Base.metadata.create_all(
        bind=engine
    )


    db: Session = SessionLocal()


    try:

        if reset:

            print(
                "기존 축제 데이터 삭제"
            )

            db.query(
                Festival
            ).delete()

            db.commit()



        with open(
            json_path,
            "r",
            encoding="utf-8",
        ) as file:

            data = json.load(file)



        total = 0
        created = 0
        skipped = 0



        for block in data:

            items = block.get(
                "items",
                []
            )


            for item in items:

                total += 1


                festival_data = build_festival_data(
                    item
                )


                exists = db.execute(
                    select(Festival)
                    .where(
                        Festival.content_id
                        ==
                        festival_data["content_id"]
                    )
                ).scalar_one_or_none()



                if exists:

                    skipped += 1

                    continue



                festival = Festival(
                    **festival_data
                )


                db.add(
                    festival
                )


                created += 1



        db.commit()


        print(
            "=============================="
        )

        print(
            "축제 데이터 적재 완료"
        )

        print(
            f"전체 데이터 : {total}"
        )

        print(
            f"신규 등록 : {created}"
        )

        print(
            f"중복 제외 : {skipped}"
        )

        print(
            "=============================="
        )



    except Exception as e:

        db.rollback()

        print(
            "데이터 적재 실패"
        )

        print(e)

        raise



    finally:

        db.close()




def main():

    parser = argparse.ArgumentParser(
        description="Festival JSON Import"
    )


    parser.add_argument(
        "--json",
        required=True,
        help="축제 JSON 파일 경로",
    )


    parser.add_argument(
        "--reset",
        action="store_true",
        help="기존 축제 데이터 삭제 후 재등록",
    )


    args = parser.parse_args()



    import_festivals(
        json_path=args.json,
        reset=args.reset,
    )



if __name__ == "__main__":

    main()