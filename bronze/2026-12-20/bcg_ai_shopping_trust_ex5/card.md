# bcg_ai_shopping_trust_ex5

## 글 요지
AI 활용 소비자는 추천을 신뢰하는 비율이 구매 위임을 신뢰하는 비율보다 높다. 세대와 소득별 격차도 관찰된다. 구매 위임에는 추가적인 안전장치가 필요할 수 있다.

## So what
AI 이용자의 추천 신뢰(52%)와 직접 구매 위임 신뢰(39%) 사이에는 13%p 차이가 있다.

## 비즈니스 질문과 시각 설계
원본 관찰: y=세대·소득별 집단, x=응답률, 밝고 진한 녹색 두 점, 연결선, 직접 레이블, 공통 0~100% 축과 그룹 구분. 재사용: Agent 추천 수용과 실제 실행 승인 의향 비교.

## 공개 데이터와 기준
Share of AI users in a purchase journey (%) | 2026. Source: BCG Center for Customer Insight survey, 2026 (13,189 consumers in 12 markets). Top two response boxes.

## data_recipe
1. 동일 응답자 기준으로 추천 신뢰와 실행 위임 신뢰 두 문항 측정
2. 상위 두 응답 범주를 집단별 비율로 산출
3. 동일한 0~100 척도에 두 점을 연결
4. 차이는 percentage points로 읽는다

## 성립 조건과 한계
전체 소비자 표본 13,189명이나 AI 사용자 및 각 세그먼트 유효 n과 가중치는 미공개. 신뢰 응답은 실제 위임 행동이나 인과효과가 아니다. 저해상도 원본으로 글꼴·간격 근사.

## 사용 방법
`python chart.py --theme source --output source.png --dpi 200` 또는 neutral. CSV와 config를 별도 작업 폴더에서 수정한다.

## 출처
https://www.bcg.com/publications/2026/how-consumers-use-ai-to-shop-and-buy
2026-12-10; Exhibit 5
