# 2026 Holiday Shopping Trends: Value Seekers Check Every Price Twice — Promo depth panel (Flourish 31142380)

출처: https://www.bain.com/insights/value-seekers-shopping-trends-holiday-2026-infographic/ (2026-12-11) · 수집 2026-12-14

## 원문 요지
가격을 중시하는 소비자들이 할인 행사와 가치 지향 채널을 이용하고 있다. 유통사는 상품군마다 다른 할인 정책을 취하고 있다. 가격과 배송·혜택의 가시성을 함께 높이는 것이 중요하다.

## So what
2025–26년 블랙프라이데이 의류 할인 깊이는 63bp 증가했지만 식료품은 39bp 얕아졌다.

## 비즈니스 맥락과 판단
할인 강도의 연도별 방향과 상품군별 차이 비교 → basis_points, Black Friday 2024–25 and 2025–26, 분모 Products with discounts between 5% and 85% in covered categories/retailers → 2025–26년 블랙프라이데이 의류 할인 깊이는 63bp 증가했지만 식료품은 39bp 얕아졌다.

## 인코딩 관찰
signed grouped horizontal bar; Signed change / direction reversal. 공통 척도, 원문 항목 순서, 직접 숫자 레이블. 색상은 시리즈 구분이며 점/막대 두께는 데이터 의미 없음. 시계열은 연도 위치 및 연결선, 막대는 길이와 영점으로 인코딩.

## 데이터 사실과 계산법
NielsenIQ Retail Measurement Data; Data Purl; Bain analysis. 평균 할인 폭의 연간 변화(bp); 음수는 할인 확대, 양수는 할인 축소라는 원문 부호 규칙. 23 식료품 카테고리, 11 미용·개인관리 카테고리, 의류 51개 유통사, 홈 3개 유통사. 정확한 원시 표본·가중치 미공개.

## 재사용 data_recipe
두 기간 동일한 상품 범위와 할인 정의를 적용한다. 평균 할인율의 변화량을 계산하고 원문과 같은 부호 convention을 문서화한다. 두 기간을 그룹 막대에 배치하고 영점을 고정한다.

## 메시지 성립 조건·반례
할인 폭은 할인 대상 상품의 비율이나 판매량 변화와 다르다. 1bp=0.01%p; −63bp는 할인 깊이 증가 0.63%p를 뜻하며 매출에 대한 인과효과는 미확인.

## 응용 제안
Trading 매입·매출 가격 조건 변화, 운임 변화 방향 또는 Agent 비용의 전년비 변화를 비교. 기존 데이터와 별도 새 CSV를 구성한다.

## 실행
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 및 neutral. CSV와 config.json의 THEME/CONTEXT를 수정한다.

## 남은 차이
원본 정량 패널만 재현; 인터랙티브 상세정보, 선택 버튼, 상호작용 제외, 글꼴·여백 근사.
