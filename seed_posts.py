from app.db.database import SessionLocal
from app.models.festival import Festival
from app.models.post import Post


posts = [
    {
        "category": "축제후기",
        "title": "함평나비대축제 방문 후기",
        "content": "나비 전시와 체험 프로그램이 다양해서 가족과 함께 즐거운 시간을 보냈습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 1
    },
    {
        "category": "축제후기",
        "title": "함평나비대축제 아이들과 다녀왔어요",
        "content": "아이들이 좋아할 만한 체험이 많았고 볼거리도 풍성했습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 1
    },
    {
        "category": "축제후기",
        "title": "함평나비대축제 주차 후기",
        "content": "주말 방문이라 사람이 많았지만 안내가 잘 되어 불편함은 적었습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 1
    },
    {
        "category": "축제후기",
        "title": "광주여성영화제 관람했습니다",
        "content": "평소 접하기 어려운 다양한 영화를 볼 수 있어서 의미 있는 시간이었습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 2
    },
    {
        "category": "축제후기",
        "title": "광주여성영화제 분위기 좋네요",
        "content": "상영 분위기가 편안했고 작품 선택도 만족스러웠습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 2
    },
    {
        "category": "축제후기",
        "title": "광주여성영화제 재방문 후기",
        "content": "작년에 이어 다시 방문했는데 올해도 좋은 작품이 많았습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 2
    },
    {
        "category": "축제후기",
        "title": "담양 다미담주 페스티벌 후기",
        "content": "야시장 분위기와 먹거리가 좋아서 즐겁게 구경했습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 3
    },
    {
        "category": "축제후기",
        "title": "담양 야시장 가족 나들이",
        "content": "저녁 시간 산책하면서 즐기기 좋은 행사였습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 3
    },
    {
        "category": "축제후기",
        "title": "영호남 문화예술박람회 방문 후기",
        "content": "다양한 지역 문화를 경험할 수 있어서 좋았습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 4
    },
    {
        "category": "축제후기",
        "title": "문화예술박람회 볼거리 많아요",
        "content": "전시와 공연 구성이 알차고 가족 방문에도 좋았습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 4
    },
    {
        "category": "축제후기",
        "title": "희망사랑 나눔 콘서트 후기",
        "content": "음악과 함께 따뜻한 분위기를 느낄 수 있었습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 5
    },
    {
        "category": "축제후기",
        "title": "콘서트 공연 만족 후기",
        "content": "공연 수준이 높고 관람 환경도 좋았습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 5
    },
    {
        "category": "축제후기",
        "title": "전주제야축제 다녀왔습니다",
        "content": "연말 분위기를 제대로 느낄 수 있는 행사였습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 6
    },
    {
        "category": "축제후기",
        "title": "전주제야축제 가족 후기",
        "content": "새해를 맞이하는 분위기가 좋아 가족과 좋은 추억을 만들었습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 6
    },
    {
        "category": "축제후기",
        "title": "담그랑께 나누랑께 체험 후기",
        "content": "직접 참여하는 프로그램이 재미있고 특별한 경험이었습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 7
    },
    {
        "category": "축제후기",
        "title": "전북청소년영화제 관람 후기",
        "content": "청소년들의 다양한 작품을 볼 수 있어서 인상 깊었습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 8
    },
    {
        "category": "축제후기",
        "title": "전북청소년영화제 추천합니다",
        "content": "작품 구성과 행사 진행이 만족스러웠습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 8
    },
    {
        "category": "축제후기",
        "title": "전주막걸리축제 방문 후기",
        "content": "전주의 먹거리와 문화를 함께 즐길 수 있어 좋았습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 9
    },
    {
        "category": "축제후기",
        "title": "전주막걸리축제 먹거리 최고",
        "content": "다양한 음식과 분위기가 좋아 다시 방문하고 싶습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 9
    },
    {
        "category": "축제후기",
        "title": "전라관찰사의 탄생 관람 후기",
        "content": "역사 이야기를 재미있게 표현해서 흥미롭게 봤습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 10
    },
    {
        "category": "축제후기",
        "title": "전주국제단편영화제 후기",
        "content": "다양한 단편 영화를 접할 수 있어 좋았습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 11
    },
    {
        "category": "축제후기",
        "title": "단편영화제 추천 후기",
        "content": "영화를 좋아하는 분들에게 추천하고 싶은 행사입니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 11
    },
    {
        "category": "축제후기",
        "title": "전주드론축구월드컵 관람",
        "content": "생각보다 박진감 넘치고 재미있는 경기였습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 12
    },
    {
        "category": "축제후기",
        "title": "드론축구 신기한 경험",
        "content": "새로운 스포츠를 경험할 수 있어서 좋았습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 12
    },
    {
        "category": "축제후기",
        "title": "전북과학축전 체험 후기",
        "content": "아이들이 직접 참여할 수 있는 프로그램이 많았습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 13
    },
    {
        "category": "축제후기",
        "title": "과학축전 가족 방문",
        "content": "교육과 재미를 함께 느낄 수 있는 행사였습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 13
    },
    {
        "category": "축제후기",
        "title": "무형유산원 나들이 후기",
        "content": "전통문화를 가까이에서 경험할 수 있어서 좋았습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 14
    },
    {
        "category": "축제후기",
        "title": "전통공연 관람 후기",
        "content": "공연 수준이 높고 분위기도 매우 좋았습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 15
    },
    {
        "category": "축제후기",
        "title": "유네스코 공연 관람",
        "content": "색다른 문화 공연을 경험할 수 있었습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 16
    },
    {
        "category": "축제후기",
        "title": "전주 가맥축제 첫 방문",
        "content": "전주의 특색을 느낄 수 있는 재미있는 축제였습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 17
    },
    {
        "category": "축제후기",
        "title": "가맥축제 친구들과 방문",
        "content": "친구들과 즐기기 좋은 분위기의 행사였습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 17
    },
    {
        "category": "축제후기",
        "title": "동편제국악축제 후기",
        "content": "우리 전통 음악의 매력을 느낄 수 있었습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 18
    },
        {
        "category": "축제후기",
        "title": "함평나비대축제 재방문 후기",
        "content": "몇 년 만에 다시 방문했는데 행사 규모가 더 좋아진 것 같아 만족했습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 1
    },
    {
        "category": "축제후기",
        "title": "광주영화제 좋은 시간이었습니다",
        "content": "다양한 이야기를 담은 영화를 볼 수 있어서 뜻깊은 시간이었습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 2
    },
    {
        "category": "축제후기",
        "title": "담양 야시장 방문 추천",
        "content": "저녁에 방문하면 분위기가 더 좋고 먹거리도 다양했습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 3
    },
    {
        "category": "축제후기",
        "title": "담양 행사 분위기 최고",
        "content": "지역 주민들과 함께 즐기는 분위기가 인상적이었습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 3
    },
    {
        "category": "축제후기",
        "title": "문화예술박람회 가족 방문",
        "content": "아이들과 함께 다양한 문화 콘텐츠를 경험할 수 있었습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 4
    },
    {
        "category": "축제후기",
        "title": "전주제야축제 새해맞이 후기",
        "content": "새해를 특별하게 시작할 수 있었던 좋은 행사였습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 6
    },
    {
        "category": "축제후기",
        "title": "전주제야축제 볼거리 많아요",
        "content": "공연과 이벤트가 다양해서 지루할 틈이 없었습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 6
    },
    {
        "category": "축제후기",
        "title": "전주막걸리축제 재밌었습니다",
        "content": "전주의 특색 있는 음식 문화를 경험할 수 있었습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 9
    },
    {
        "category": "축제후기",
        "title": "전주 역사문화 행사 후기",
        "content": "전통과 역사를 쉽게 이해할 수 있도록 구성되어 좋았습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 10
    },
    {
        "category": "축제후기",
        "title": "영화제 관람 후기 공유",
        "content": "평소 관심 없던 장르도 새롭게 볼 수 있어서 좋았습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 11
    },
    {
        "category": "축제후기",
        "title": "드론축구 경기 재미있네요",
        "content": "처음 봤는데 경기 방식이 신선하고 흥미로웠습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 12
    },
    {
        "category": "축제후기",
        "title": "과학축전 아이들이 좋아했어요",
        "content": "직접 체험하는 활동이 많아서 교육적으로도 좋았습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 13
    },
    {
        "category": "축제후기",
        "title": "무형유산 공연 관람 후기",
        "content": "우리 전통문화의 아름다움을 느낄 수 있는 시간이었습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 14
    },
    {
        "category": "축제후기",
        "title": "전통 공연 추천합니다",
        "content": "가족과 함께 보기 좋은 공연이었습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 15
    },
    {
        "category": "축제후기",
        "title": "해외 문화 공연 특별한 경험",
        "content": "평소 접하기 어려운 공연이라 더욱 기억에 남았습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 16
    },
    {
        "category": "축제후기",
        "title": "전주 가맥축제 즐거운 방문",
        "content": "친구들과 방문하기 좋은 축제 분위기였습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 17
    },
    {
        "category": "축제후기",
        "title": "전주 가맥축제 먹거리 후기",
        "content": "맛있는 음식과 공연을 함께 즐길 수 있어 좋았습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 17
    },
    {
        "category": "축제후기",
        "title": "동편제국악축제 감상 후기",
        "content": "전통 음악 공연의 깊이를 느낄 수 있는 행사였습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 18
    },
        # 공연후기 10개
    {
        "category": "공연후기",
        "title": "희망사랑 나눔 콘서트 음향이 좋았습니다",
        "content": "무대와 객석의 거리가 적당했고 음향도 선명해서 공연을 편안하게 관람했습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 5
    },
    {
        "category": "공연후기",
        "title": "나눔 콘서트 가족 관람 후기",
        "content": "가족 모두 즐길 수 있는 곡이 많았고 공연 진행도 자연스러워 만족했습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 5
    },
    {
        "category": "공연후기",
        "title": "전통공연의 울림이 인상적이었습니다",
        "content": "악기 연주와 소리가 현장에서 더욱 깊게 느껴졌고 해설도 이해하기 쉬웠습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 15
    },
    {
        "category": "공연후기",
        "title": "신명나는 국악 공연 관람 후기",
        "content": "공연자와 관객이 함께 호흡하는 분위기가 좋았고 아이들도 재미있게 관람했습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 15
    },
    {
        "category": "공연후기",
        "title": "유네스코 초청공연 특별한 경험",
        "content": "평소 접하기 어려운 해외 전통 음악을 직접 들을 수 있어 기억에 남았습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 16
    },
    {
        "category": "공연후기",
        "title": "해외 문화공연 좌석 시야 후기",
        "content": "뒤쪽 좌석에서도 무대가 잘 보였고 공연장 음향도 전체적으로 안정적이었습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 16
    },
    {
        "category": "공연후기",
        "title": "동편제국악축제 소리 공연 추천",
        "content": "공연자의 목소리와 반주가 잘 어우러져 국악의 매력을 제대로 느낄 수 있었습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 18
    },
    {
        "category": "공연후기",
        "title": "동편제 공연 진행이 좋았습니다",
        "content": "공연 순서와 설명이 잘 구성되어 국악을 잘 모르는 사람도 쉽게 즐길 수 있었습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 18
    },
    {
        "category": "공연후기",
        "title": "무형유산원 야외공연 관람 후기",
        "content": "야외 공간과 전통 공연이 잘 어우러졌고 선선한 저녁에 관람하기 좋았습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 14
    },
    {
        "category": "공연후기",
        "title": "무형유산 공연 해설이 유익했어요",
        "content": "공연 중간에 문화적 배경을 설명해 주어 내용을 더 깊이 이해할 수 있었습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 14
    },

    # 행사후기 10개
    {
        "category": "행사후기",
        "title": "전주드론축구월드컵 현장감이 대단했어요",
        "content": "드론의 움직임이 빠르고 경기가 박진감 넘쳐 예상보다 훨씬 재미있었습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 12
    },
    {
        "category": "행사후기",
        "title": "드론축구 체험 프로그램 후기",
        "content": "초보자도 간단한 조작법을 배울 수 있었고 아이들이 특히 좋아했습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 12
    },
    {
        "category": "행사후기",
        "title": "전북과학축전 가족 방문 후기",
        "content": "과학 실험과 로봇 체험 부스가 다양해 가족 단위 방문객에게 추천합니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 13
    },
    {
        "category": "행사후기",
        "title": "과학축전 체험 부스가 알찼습니다",
        "content": "직접 만지고 실험할 수 있는 프로그램이 많아 교육과 재미를 함께 느꼈습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 13
    },
    {
        "category": "행사후기",
        "title": "전주제야축제 카운트다운 후기",
        "content": "많은 시민과 함께 새해 카운트다운을 외치는 순간이 가장 기억에 남았습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 6
    },
    {
        "category": "행사후기",
        "title": "제야행사 안전 관리가 잘 되어 있었어요",
        "content": "인파가 많았지만 안전요원과 안내 표지가 잘 배치되어 이동하기 어렵지 않았습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 6
    },
    {
        "category": "행사후기",
        "title": "담그랑께 나누랑께 체험 행사 후기",
        "content": "직접 음식을 만들고 주민들과 나누는 프로그램이 따뜻하고 인상적이었습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 7
    },
    {
        "category": "행사후기",
        "title": "문화예술박람회 전시 구성이 좋았습니다",
        "content": "지역별 문화와 관광 정보를 한자리에서 볼 수 있어 여행 계획에 도움이 됐습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 4
    },
    {
        "category": "행사후기",
        "title": "전라관찰사 행렬 재현 행사 후기",
        "content": "의상과 행렬 구성이 생생해 실제 역사 현장을 보는 듯한 느낌이 들었습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 10
    },
    {
        "category": "행사후기",
        "title": "무형유산원 체험 행사 다녀왔어요",
        "content": "전통 공예와 놀이 체험이 다양했고 휴식 공간도 잘 마련되어 있었습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 14
    },

    # 화장실후기 10개
    {
        "category": "화장실후기",
        "title": "함평나비대축제 입구 화장실 후기",
        "content": "입구 안내소 가까이에 있어 찾기 쉬웠고 내부 청소 상태도 비교적 좋았습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 1
    },
    {
        "category": "화장실후기",
        "title": "함평나비축제 어린이 체험장 화장실",
        "content": "체험장 근처라 아이와 함께 이용하기 편했지만 점심시간에는 대기 줄이 있었습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 1
    },
    {
        "category": "화장실후기",
        "title": "담양 야시장 공용화장실 위치 공유",
        "content": "행사장 입구 쪽 공용주차장 근처 화장실이 비교적 한산하고 이용하기 편했습니다.",
        "password": "1234",
        "rating": "3",
        "festival_id": 3
    },
    {
        "category": "화장실후기",
        "title": "전주막걸리축제 임시화장실 후기",
        "content": "행사장 양쪽 끝에 임시화장실이 있었지만 저녁 시간에는 이용객이 많았습니다.",
        "password": "1234",
        "rating": "3",
        "festival_id": 9
    },
    {
        "category": "화장실후기",
        "title": "드론축구 경기장 내부 화장실",
        "content": "안내 표지판을 따라가면 쉽게 찾을 수 있었고 세면대 주변도 깔끔했습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 12
    },
    {
        "category": "화장실후기",
        "title": "전북과학축전 가족화장실 정보",
        "content": "가족화장실과 기저귀 교환대가 마련되어 있어 유아 동반 방문객에게 편리했습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 13
    },
    {
        "category": "화장실후기",
        "title": "무형유산원 화장실 깨끗했습니다",
        "content": "실내 시설이라 쾌적했고 장애인 화장실도 별도로 마련되어 있었습니다.",
        "password": "1234",
        "rating": "5",
        "festival_id": 14
    },
    {
        "category": "화장실후기",
        "title": "전주 가맥축제 임시화장실 위치",
        "content": "주차장 방향 임시화장실이 메인 무대 근처보다 상대적으로 덜 붐볐습니다.",
        "password": "1234",
        "rating": "3",
        "festival_id": 17
    },
    {
        "category": "화장실후기",
        "title": "동편제국악축제 화장실 이용 팁",
        "content": "공연장 내부보다 별관 쪽 화장실이 한산해 공연 시작 전에 이용하기 좋았습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 18
    },
    {
        "category": "화장실후기",
        "title": "광주여성영화제 상영관 화장실 후기",
        "content": "상영관과 같은 층에 있어 접근하기 편했지만 상영 종료 직후에는 혼잡했습니다.",
        "password": "1234",
        "rating": "4",
        "festival_id": 2
    },

    # 정보공유 10개
    {
        "category": "정보공유",
        "title": "함평나비대축제 주차장 이용 팁",
        "content": "주말에는 행사장 앞 주차장이 빨리 차므로 외곽 임시주차장과 셔틀 이용을 추천합니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 1
    },
    {
        "category": "정보공유",
        "title": "담양 야시장 방문 시간 추천",
        "content": "저녁 7시 이후에는 많이 붐비므로 먹거리 이용이 목적이라면 6시 전후가 좋습니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 3
    },
    {
        "category": "정보공유",
        "title": "광주여성영화제 예매 정보 공유",
        "content": "인기 작품은 현장 매진될 수 있으므로 사전 예매 후 일찍 티켓을 받는 것이 안전합니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 2
    },
    {
        "category": "정보공유",
        "title": "전주막걸리축제 대중교통 이용 안내",
        "content": "행사장 주변 도로가 혼잡하므로 자가용보다 버스를 이용하는 편이 편리합니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 9
    },
    {
        "category": "정보공유",
        "title": "전주드론축구월드컵 좌석 선택 팁",
        "content": "전체 경기 흐름을 보려면 중앙 상단 좌석이 좋고 가까이 보려면 측면 좌석이 좋습니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 12
    },
    {
        "category": "정보공유",
        "title": "전북과학축전 사전예약 프로그램 안내",
        "content": "인기 체험은 현장 접수가 빠르게 마감되므로 방문 전에 예약 가능 여부를 확인하세요.",
        "password": "1234",
        "rating": None,
        "festival_id": 13
    },
    {
        "category": "정보공유",
        "title": "무형유산원 방문 준비물 공유",
        "content": "야외 체험 참여 시 편한 신발과 물, 결과물을 담을 작은 가방을 준비하면 좋습니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 14
    },
    {
        "category": "정보공유",
        "title": "전주 가맥축제 혼잡 시간 공유",
        "content": "금요일과 토요일 저녁 8시 전후가 가장 혼잡하므로 일찍 방문하는 것을 추천합니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 17
    },
    {
        "category": "정보공유",
        "title": "동편제국악축제 관람 준비 팁",
        "content": "야외 공연을 대비해 얇은 겉옷과 방석을 준비하고 공연 순서를 미리 확인하세요.",
        "password": "1234",
        "rating": None,
        "festival_id": 18
    },
    {
        "category": "정보공유",
        "title": "전주제야축제 방한 준비 안내",
        "content": "밤늦게까지 진행되므로 장갑과 목도리, 휴대전화 보조배터리를 준비하는 것이 좋습니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 6
    },

    # 질문 10개
    {
        "category": "질문",
        "title": "함평나비대축제 유모차 대여 가능한가요?",
        "content": "아이와 방문할 예정인데 행사장에서 유모차를 대여할 수 있는지 궁금합니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 1
    },
    {
        "category": "질문",
        "title": "광주여성영화제 현장 예매도 가능한가요?",
        "content": "온라인 예매를 놓쳤는데 당일 현장에서 티켓을 구매할 수 있는지 알고 싶습니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 2
    },
    {
        "category": "질문",
        "title": "담양 야시장 반려동물 동반 가능한가요?",
        "content": "소형견과 함께 방문하려는데 행사장 입장이 가능한지 다녀오신 분께 질문드립니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 3
    },
    {
        "category": "질문",
        "title": "전주막걸리축제 외부 음식 반입 가능한가요?",
        "content": "아이와 함께 방문할 예정이라 간단한 간식을 가져가도 되는지 궁금합니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 9
    },
    {
        "category": "질문",
        "title": "드론축구월드컵 한 경기 시간은 얼마나 되나요?",
        "content": "처음 관람하는데 한 경기 진행 시간과 전체 관람 소요 시간이 궁금합니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 12
    },
    {
        "category": "질문",
        "title": "전북과학축전 저학년 아이도 즐길 수 있나요?",
        "content": "초등학교 저학년 아이가 참여하기 좋은 체험 프로그램이 많은지 알고 싶습니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 13
    },
    {
        "category": "질문",
        "title": "무형유산원 체험은 예약이 필요한가요?",
        "content": "주말에 방문하려고 하는데 공예 체험을 하려면 사전 예약이 필요한지 궁금합니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 14
    },
    {
        "category": "질문",
        "title": "전주 가맥축제 미성년자도 입장 가능한가요?",
        "content": "가족과 함께 방문하려는데 미성년자의 행사장 입장에 제한이 있는지 궁금합니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 17
    },
    {
        "category": "질문",
        "title": "동편제국악축제 우천 시에도 진행되나요?",
        "content": "방문 예정일에 비 예보가 있는데 공연 장소가 변경되거나 취소되는지 궁금합니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 18
    },
    {
        "category": "질문",
        "title": "전주제야축제 종료 후 교통편이 있나요?",
        "content": "카운트다운이 끝난 뒤 이용할 수 있는 심야버스나 임시 교통편이 있는지 궁금합니다.",
        "password": "1234",
        "rating": None,
        "festival_id": 6
    }

]


def seed():

    db = SessionLocal()

    try:
        for data in posts:
            post = Post(**data)
            db.add(post)

        db.commit()

        print("post 데이터 입력 완료")

    except Exception as e:
        db.rollback()
        print(e)

    finally:
        db.close()


if __name__ == "__main__":
    seed()