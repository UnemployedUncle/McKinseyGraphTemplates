# Global Gaming Report 2027 — Exhibit 3

출처: https://www.bcg.com/publications/2026/video-gaming-report-revenue-per-hour | 게시일 2026-12-09 | 수집일 2026-12-23

## 글 요지
게임 수요는 강하지만 시간당 수익화에 문제가 있다. 세대와 생애 단계별 소비 패턴이 다르다. 부모는 자신뿐 아니라 자녀의 게임에도 지출할 수 있다.

## So what
세 세대 모두 어린 자녀가 있는 게이머가 자녀 없는 게이머보다 더 많이 지출했으며 Gen X의 비율은 약 1.9배다.

## 데이터와 표현
관찰 단위: Gamers in each generation and parental-status subgroup. 단위: USD per gamer per year. 기간: 2025 spending; July 2026 survey. 출처: BCG Global Gaming Survey 2026 (2,850 respondents, 11 markets). Subgroup n not published in exhibit.

X=세대, Y=연간 인당 지출 USD; 두 막대를 녹색과 연한 청록으로 구분; 배수는 데이터로 계산; 전체 평균은 별도 배지; 원본 정량 패널만 재현.

## 재사용 data_recipe
응답자별 지출과 세대, 자녀 상태를 집계한다. 집단별 평균을 산출하고 두 평균의 비율을 계산한다. 전체 평균은 실제 가중 평균으로 별도 제공한다.

## 성립 조건 및 한계
동일 기간·통화·지출 정의 필요. 부모 집단의 자녀 지출 포함 가능성, 집단 구성 차이와 자기보고 편향. 두 집단의 단순 평균으로 세대 전체 평균을 만들지 않는다. 원본의 499×323 해상도 한계.

## 적용 제안
거래선 또는 Agent 사용 집단의 건당 경제적 가치 비교; 분모가 다른 집단 평균은 별도 표시.

## 실행
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 또는 neutral. CSV 전체 그리드와 CONTEXT의 categories/series 및 제목·축을 함께 수정한다.
