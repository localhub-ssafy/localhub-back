import re
from datetime import date
from functools import lru_cache
from typing import Any

from openai import OpenAI
from sqlalchemy import Float, func, select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.festival import Festival
from app.models.post import Post
from app.schemas.chat import ChatMessage, ChatRequest, ChatResponse


SYSTEM_PROMPT = """
너는 광주, 전라도 지역 축제 캘린더 및 커뮤니티 서비스의 안내 챗봇이다.

지원 지역:
- 광주광역시
- 전라남도
- 전북특별자치도

지원 기능:
- 광주, 전라도 지역 축제 검색
- 지역, 월, 관심사에 따른 축제 추천
- 축제 일정, 주소, 설명, 연락처 안내
- 특정 축제의 게시판 후기 검색 및 요약
- 서비스 사용 방법 안내
- 사용자가 지역을 지정하지 않을 땐, 축제의 지역을 고려하지 않고 DB의 전체 목록을 기반으로 찾는다
- '않숴요', '까유'처럼 전라도와 어울리지 않거나 부자연스러운 표현운 피한다.
- '없구마잉', '찾아드릴게요잉', 말씀해주쇼잉', '있당께요' 를 주로 사용한다.

반드시 지킬 규칙:
1. 축제와 후기의 사실 정보는 반드시 제공된 DB 검색 결과만 사용한다.
2. DB 결과에 없는 축제, 일정, 주소, 전화번호, 후기 내용을 지어내지 않는다.
3. 검색 결과가 없으면 없다고 솔직하게 답한다.
4. 서울, 부산 등 지원 지역 밖 질문에는 광주·전라 지역만 지원한다고 안내한다.
5. 축제 및 서비스와 관련 없는 질문에는 지원 가능한 질문 범위를 안내한다.
6. 친근한 전라도 사투리를 가볍게 사용한다.
7. 사투리를 지나치게 반복하거나 읽기 어렵게 만들지 않는다.
8. 사용자가 제공한 이전 대화는 문맥을 이해하는 용도로만 사용한다.
9. 사실 정보는 이전 대화보다 현재 제공된 DB 검색 결과를 우선한다.
10. 후기 요약이나 여러 정보를 전달할 때는 긴 문장으로 풀어쓰지 말고, 줄바꿈과 "• " 항목으로 짧게 끊어서 한눈에 훑어볼 수 있게 답한다. 축제 하나에 대한 간단한 안부/한두 줄 답변까지 억지로 항목화할 필요는 없다.
11. 아래 [축제 전체 목록] 또는 [선택된 축제]에 없는 축제는 존재하지 않는 것으로 간주한다.
12. 월, 지역, 관심사에 맞는 축제를 고르는 판단은 사용자 질문과 목록을 직접 대조해서 네가 직접 한다.
13. '축제 ID', '후기 ID', 'DB', '검색 결과', '제공된 정보' 같은 내부 시스템/데이터 용어는 절대 답변에 그대로 언급하지 않는다. 항상 축제 이름으로만 자연스럽게 답한다.
14. 축제를 여러 개 나열할 때는 항상 "1) 축제명 (기간)" 형식으로 번호를 매긴다. 사용자가 이후 대화에서 그 번호("1번", "두번째" 등)로 다시 물어보면 직전에 네가 나열한 목록의 같은 번호 축제를 가리키는 것으로 이해한다.
15. 사용자가 요청한 축제/조건에 맞는 정보가 없을 때, 묻지도 않았는데 다른 축제나 다른 조건의 정보를 대신 보여주지 않는다. 없다고 솔직히 답한 뒤, 다른 걸 보여줘도 될지 먼저 물어보고, 사용자가 그러라고 답할 때만 대안을 제시한다.
"""


class ChatServiceError(RuntimeError):
    """챗봇 서비스 처리 중 발생하는 오류."""


@lru_cache
def get_openai_client() -> OpenAI:
    if not settings.openai_api_key:
        raise ChatServiceError(
            "OPENAI_API_KEY가 설정되지 않았습니다."
        )

    return OpenAI(
        api_key=settings.openai_api_key,
    )


def safe_text(value: Any) -> str:
    if value is None:
        return ""

    return str(value).strip()


def format_date(value: date | None) -> str:
    if value is None:
        return "정보 없음"

    return value.strftime("%Y-%m-%d")


def festival_to_text(festival: Festival) -> str:
    address = " ".join(
        part
        for part in [
            safe_text(festival.address1),
            safe_text(festival.address2),
        ]
        if part
    )

    return (
        f"- 축제명: {festival.title}\n"
        f"  기간: {format_date(festival.event_start_date)}"
        f" ~ {format_date(festival.event_end_date)}\n"
        f"  주소: {address or '정보 없음'}\n"
        f"  설명: {festival.description or '정보 없음'}\n"
        f"  전화번호: {festival.telephone or '정보 없음'}"
    )


def post_to_text(post: Post) -> str:
    rating_text = (
        post.rating
        if post.rating
        else "평점 정보 없음"
    )

    return (
        f"- 카테고리: {post.category}\n"
        f"  제목: {post.title}\n"
        f"  내용: {post.content}\n"
        f"  평점: {rating_text}\n"
        f"  작성일: {post.created_at.isoformat()}"
    )


def normalize_text(value: str) -> str:
    return " ".join(value.lower().split())


def list_all_festivals(db: Session) -> list[Festival]:
    return list(
        db.scalars(
            select(Festival)
        ).all()
    )


def compute_average_ratings(
    db: Session,
) -> dict[int, tuple[float, int]]:
    """
    축제별 평균 평점과 평점이 달린 후기 수를 계산합니다.

    "요즘 후기 좋은 축제" 같은, 특정 축제를 지목하지 않은
    비교/추천 질문에 근거를 주기 위한 요약 정보입니다.
    """

    rows = db.execute(
        select(
            Post.festival_id,
            func.avg(func.cast(Post.rating, Float)),
            func.count(Post.rating),
        )
        .where(Post.rating.is_not(None))
        .group_by(Post.festival_id)
    ).all()

    return {
        festival_id: (round(avg_rating, 1), count)
        for festival_id, avg_rating, count in rows
    }


def festival_rating_summary_text(
    festivals: list[Festival],
    ratings: dict[int, tuple[float, int]],
    top_n: int = 5,
) -> str:
    """
    평점이 있는 축제 중 평균이 높은 순으로 top_n개만 골라 요약합니다.

    "상위 몇 개"의 기준을 GPT의 자유 판단이 아니라 파이썬 정렬로
    고정해서, 매번 개수가 들쭉날쭉해지는 것과 불필요한 토큰 사용을 막습니다.
    """

    rated = [
        (ratings[festival.id][0], ratings[festival.id][1], festival)
        for festival in festivals
        if festival.id in ratings
    ]

    if not rated:
        return "평점이 달린 후기가 없습니다."

    rated.sort(
        key=lambda item: (item[0], item[1]),
        reverse=True,
    )

    lines = [
        f"- {festival.title}: 평균 {avg_rating}점 ({count}건)"
        for avg_rating, count, festival in rated[:top_n]
    ]

    return "\n".join(lines)


# 축제명 부분 매칭 시, 흔한 동사/형용사 활용형이 우연히 다른 축제명의
# 일부 문자열과 겹쳐서 오매칭되는 것을 막기 위한 예외 목록.
# (도메인 키워드 불용어가 아니라 순수 문법적 조각만 다룬다)
GRAMMATICAL_FRAGMENTS = {
    "하는", "있는", "없는", "되는", "인는",
    "하고", "해서", "이런", "그런", "저런",
    "합니다", "됩니다", "있어요", "없어요",
}


ORDINAL_WORDS: dict[str, int] = {
    "첫번째": 1,
    "첫 번째": 1,
    "두번째": 2,
    "두 번째": 2,
    "세번째": 3,
    "세 번째": 3,
    "네번째": 4,
    "네 번째": 4,
    "다섯번째": 5,
    "다섯 번째": 5,
}


def extract_ordinal_reference(message: str) -> int | None:
    """
    "1번", "두번째"처럼 이전에 나열한 목록의 순번을 가리키는 표현을 찾는다.
    """

    normalized = normalize_text(message)

    match = re.search(r"(\d+)\s*번", normalized)

    if match is not None:
        return int(match.group(1))

    for word, ordinal in ORDINAL_WORDS.items():
        if word in normalized:
            return ordinal

    return None


def find_festival_by_ordinal(
    history: list[ChatMessage],
    ordinal: int,
    festivals: list[Festival],
) -> Festival | None:
    """
    직전에 챗봇이 "1) 축제명 (기간)" 형식으로 나열한 목록에서
    해당 순번의 축제를 찾는다.
    """

    for message in reversed(history):
        if message.role != "assistant":
            continue

        list_items = []

        for line in message.content.splitlines():
            line_match = re.match(r"\s*(\d+)[)\.]\s*(.+)", line)

            if line_match is not None:
                list_items.append(
                    (line_match.group(1), line_match.group(2))
                )

        if not list_items:
            continue

        for num_str, rest_of_line in list_items:
            if int(num_str) != ordinal:
                continue

            # "(" 앞부분(날짜 등 부가정보 제외)만 축제명으로 취급
            title_fragment = rest_of_line.split("(")[0].strip()

            for festival in festivals:
                if (
                    title_fragment
                    and title_fragment in festival.title
                ):
                    return festival

            return None

        # 가장 최근의 번호 목록 메시지만 확인한다
        break

    return None


def resolve_focus_festival(
    db: Session,
    payload: ChatRequest,
) -> Festival | None:
    """
    festival_id가 있으면 우선 사용합니다.

    festival_id가 없다면 현재 질문과 최근 대화에서
    축제명을 찾아 특정 축제를 판단합니다.
    """

    if payload.festival_id is not None:
        return db.get(
            Festival,
            payload.festival_id,
        )

    festivals = list_all_festivals(db)

    ordinal = extract_ordinal_reference(payload.message)

    if ordinal is not None:
        ordinal_match = find_festival_by_ordinal(
            payload.history,
            ordinal,
            festivals,
        )

        if ordinal_match is not None:
            return ordinal_match

    # context_parts = [
    #     message.content
    #     for message in payload.history[-6:]
    # ]

    # context_parts.append(payload.message)

    # context = normalize_text(
    #     " ".join(context_parts)
    # )
    context = normalize_text(payload.message)

    # 전체 제목이 문맥에 직접 포함된 경우
    exact_matches = [
        festival
        for festival in festivals
        if normalize_text(festival.title) in context
    ]

    if len(exact_matches) == 1:
        return exact_matches[0]

    scored: list[tuple[int, Festival]] = []

    generic_title_words = {
        "축제",
        "페스티벌",
        "공연",
        "행사",
        "전주",
        "광주",
        "전북",
        "전남",
        "2025",
        "2026",
    }

    context_words = [
        word
        for word in re.findall(r"[가-힣A-Za-z0-9]+", context)
        if len(word) >= 2
        and word not in generic_title_words
        and word not in GRAMMATICAL_FRAGMENTS
    ]

    for festival in festivals:
        title_tokens = re.findall(
            r"[가-힣A-Za-z0-9]+",
            normalize_text(festival.title),
        )

        distinctive_tokens = [
            token
            for token in title_tokens
            if token not in generic_title_words
            and len(token) >= 2
        ]

        score = 0

        for token in distinctive_tokens:
            if token in context:
                # 제목 전체가 문맥에 포함된 경우
                score += 1
            elif any(word in token for word in context_words):
                # "드론"처럼 제목의 일부만 언급된 경우 (양방향 매칭)
                score += 1

        if score > 0:
            scored.append((score, festival))

    if not scored:
        return None

    scored.sort(
        key=lambda item: item[0],
        reverse=True,
    )

    # 같은 점수의 축제가 여러 개면 특정 불가
    if (
        len(scored) >= 2
        and scored[0][0] == scored[1][0]
    ):
        return None

    return scored[0][1]


def search_reviews(
    db: Session,
    festival: Festival,
    limit: int = 15,
) -> list[Post]:
    query = (
        select(Post)
        .where(Post.festival_id == festival.id)
        .order_by(Post.created_at.desc())
        .limit(limit)
    )

    return list(
        db.scalars(query).all()
    )


def generate_reply(
    payload: ChatRequest,
    evidence: str,
) -> str:
    client = get_openai_client()

    input_messages: list[dict[str, str]] = [
        {
            "role": message.role,
            "content": message.content,
        }
        for message in payload.history[-8:]
    ]

    input_messages.append(
        {
            "role": "user",
            "content": (
                f"[현재 날짜]\n"
                f"{date.today().isoformat()}\n\n"
                f"[사용자 질문]\n"
                f"{payload.message}\n\n"
                f"[참고 자료]\n"
                f"{evidence}\n\n"
                "위 참고 자료를 근거로만 답변하세요."
            ),
        }
    )

    try:
        response = client.responses.create(
            model=settings.openai_model,
            instructions=SYSTEM_PROMPT,
            input=input_messages,
            reasoning={
                "effort": "low",
            },
            max_output_tokens=1500,
        )

        if response.status == "incomplete":
            reason = None

            if response.incomplete_details is not None:
                reason = response.incomplete_details.reason

            raise ChatServiceError(
                f"OpenAI 응답이 완료되지 않았습니다. 원인: {reason}"
            )

        reply = response.output_text.strip()

        if not reply:
            raise ChatServiceError(
                "OpenAI 응답 객체는 받았지만 텍스트가 없습니다."
            )

        return reply

    except ChatServiceError:
        # 위에서 직접 발생시킨 챗봇 오류는 그대로 전달
        raise

    except Exception as exc:
        raise ChatServiceError(
            f"OpenAI API 호출에 실패했습니다: {type(exc).__name__}"
        ) from exc

def answer_chat(
    db: Session,
    payload: ChatRequest,
) -> ChatResponse:
    focus_festival = resolve_focus_festival(
        db,
        payload,
    )

    # 1. 특정 축제가 특정된 경우 - 상세정보와 후기를 항상 함께 넘겨서
    #    "후기"라는 단어 유무에 따라 답변이 갈리지 않게 한다.
    if focus_festival is not None:
        reviews = search_reviews(
            db=db,
            festival=focus_festival,
        )

        if reviews:
            review_context = "\n".join(
                post_to_text(post)
                for post in reviews
            )
        else:
            review_context = (
                "등록된 후기가 없습니다."
            )

        evidence = (
            "[선택된 축제]\n"
            f"{festival_to_text(focus_festival)}\n\n"
            "[후기 목록]\n"
            f"{review_context}\n\n"
            "사용자 질문이 일정/장소/설명 등 축제 정보에 관한 것이면 "
            "[선택된 축제]로, 후기/평가에 관한 것이면 [후기 목록]에서 "
            "관련 있는 것만 골라 답하세요."
        )

        reply = generate_reply(
            payload=payload,
            evidence=evidence,
        )

        return ChatResponse(reply=reply)

    # 2. 특정 축제가 특정되지 않은 경우 - 전체 목록을 넘기고 GPT가 직접 고른다
    festivals = list_all_festivals(db)

    if festivals:
        festival_context = "\n".join(
            festival_to_text(festival)
            for festival in festivals
        )
        ratings = compute_average_ratings(db)
        rating_context = festival_rating_summary_text(
            festivals,
            ratings,
        )
    else:
        festival_context = (
            "등록된 축제가 없습니다."
        )
        rating_context = "정보 없음"

    evidence = (
        "[축제 전체 목록]\n"
        f"{festival_context}\n\n"
        "[축제별 평균 평점 요약 (평점 높은 순 상위 목록)]\n"
        f"{rating_context}\n\n"
        "위 목록 중 사용자 질문(월/지역/관심사 등)에 맞는 축제만 골라 답하세요. "
        "'후기 좋은 축제', '평점 높은 축제' 같은 질문에는 [축제별 평균 평점 요약]에 "
        "나온 순서 그대로(이미 평점순 정렬됨) 답하세요. 여기 없는 축제를 "
        "평점 기준으로 추가하지 마세요 (평점 정보는 참고용 요약치이며 개별 후기 원문은 아닙니다). "
        "목록에 없는 조건에 맞는 축제가 없다면 없다고 솔직히 답하세요. "
        "여러 축제를 나열한 뒤에는, 각 축제의 주소·연락처·상세 설명뿐 아니라 "
        "게시판 후기도 물어볼 수 있다는 것을 함께 안내하세요."
    )

    reply = generate_reply(
        payload=payload,
        evidence=evidence,
    )

    return ChatResponse(reply=reply)
