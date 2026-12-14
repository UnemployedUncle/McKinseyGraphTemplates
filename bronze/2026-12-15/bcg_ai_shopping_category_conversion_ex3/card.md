# How AI Is Reshaping the Consumer Purchase Journey — Exhibit 3

출처: https://www.bcg.com/publications/2026/how-consumers-use-ai-to-shop-and-buy | 게시 2026-12-10 | 수집 2026-12-15

## 글 요지 (원문 사실 요약)
고가 상품에서 AI 활용 경험이 더 흔하다. AI 경험 이후 반복 이용 및 추천 상품 구매는 일상재에서도 높게 나타난다. 브랜드는 최초 이용과 이후 결과 수용을 따로 관리할 필요가 있다.

## So what (관찰)
AI 이용 경험은 8~34%로 크게 다르지만 반복 이용자 중 추천 구매는 57~70%로 상대적으로 범위가 좁다.

## 비즈니스 맥락과 데이터
Stage conditional comparison — BCG Center for Customer Insight survey 2026; 2026 survey; prior year purchase journeys; 13,189 consumers in 12 markets; category-specific bases; individual cell counts unpublished. 단위: 응답 또는 거래 건수 비중(%), 분모는 CSV의 denominator. 비교 기준은 동일 행/기간의 집단 또는 유형이다. 미공개 원시값과 가중치는 복원하지 않는다.

## 시각화 설계
three-panel horizontal bar and dot plot: 첫 패널은 가로 막대, 다음 두 패널은 0~100 가이드 위 점과 직접 레이블. 두 상품군 그룹의 순서를 고정하고 녹색 계열로 단계 구분. 길이 또는 점의 위치만 수치에 비례하며 점 크기는 고정이다.

## Data recipe (재사용 제안)
상품군별 구매자를 정의한다. AI 경험자 수를 전체 구매자로 나누고 반복 이용자를 경험자로 나눈다. 추천 구매자는 반복 이용자로 나누고 동일 행에 배치한다. 업무별 Agent 최초 사용률과 반복 이용 및 결과 수용 비율을 단계별 분모로 비교한다.

## 메시지 성립 조건과 한계
조건부 지표의 분모를 명확히 하고 모집단·기간을 고정한다. 비포함관계 또는 분모 변경 시 퍼널로 해석하면 안 된다. 단계별 분모가 다르다. 동일인을 시계열로 추적한 실험이 아니며 인과 또는 전환 확률의 유의 차이를 주장할 수 없다.

## 사용 방법
별도 작업 폴더에서 CSV 및 config.json의 THEME/CONTEXT를 수정한다. `python chart.py --theme neutral --output neutral.png --dpi 200` 또는 source 테마를 실행한다. 본 데이터는 공개 표시값이며 원본 이미지와 로고는 저장하지 않는다. 사용자 검수 대기, 상업적 학습 이용 권리 미확인.
