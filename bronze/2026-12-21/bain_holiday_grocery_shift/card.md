# 2026 Holiday Shopping Trends: Value Seekers Check Every Price Twice — Grocery tab, share shift from supermarkets to value retailers

출처: https://www.bain.com/insights/value-seekers-shopping-trends-holiday-2026-infographic/ (게시 2026-12-11, 수집 2026-12-21)

## 글 요지
가격 중심 소비가 확산되고 있다. 가치형 소매업체는 전 소득대에서 비중을 확대했다. 식료품 구매의 방문 비중 변화는 지출 및 고객 비중보다 크다.

## So what
모든 소득 집단에서 가치형 소매점의 방문 비중 증가가 지출 및 고객 비중 증가보다 크다.

## 분석 및 설계
채널 전환을 고객, 방문, 지출이라는 다른 분모로 분석한다. 기간: 2023–2026; 단위: percentage points; 분모: each income group: category spending, trips, customers respectively. 유형: grouped. 소득군 순서 유지, 동일 축에서 3개 지표 그룹 막대, 색상 및 직접 값 레이블, 0 기준.

## 데이터 근거
NielsenIQ Omnishopper Panel Data; sample size and weighting details undisclosed. CSV의 비어 있는 변화량은 해당 없음이며 공개값만 입력했다.

## Data recipe
동일 소득군·채널 분류를 고정하고 기간별 지출, 방문, 고객 수 비중을 각각 계산한다. 2026 비중에서 2023 비중을 뺀다. 세 분모를 섞지 않고 그룹 막대로 비교한다.

## 성립 조건과 한계
기간별 모집단·채널 분류·소득군 정의 일관성이 필요하다. 방문 비중 증가가 고객별 구매 빈도 증가 또는 수익성 개선을 직접 입증하지 않는다. 원본 썸네일 1000×513 기준; 글꼴·여백과 색 근사, 인터랙티브 탭 제외.

## 재사용
별도 폴더에 복사해 data.csv 및 config.json의 THEME/CONTEXT를 수정한 뒤 `python chart.py --theme neutral --output neutral.png --dpi 200`을 실행한다.
