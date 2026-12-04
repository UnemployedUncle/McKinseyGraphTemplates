# Winning the AI-First Banking Customer · Exhibit 1

출처: https://www.bcg.com/publications/2026/ai-retail-banking-customer-behavior
게시일 2026-12-03; 수집일 2026-12-05; 확인 위치 Exhibit 1 official BCG image.

## 글 요지 (직접 요약)
AI가 금융상품 탐색과 비교 방식에 변화를 준다. 국가별 사용 경험과 시도 의향은 서로 다르다. 금융기관은 AI 매개 고객 접점에서 상품 경쟁력과 가시성을 함께 고려해야 한다.

## So what
금융 의사결정에 GenAI를 사용한 비율은 브라질 59%, 벨기에 19%이며 모든 시장에서 추가 시도 의향 집단이 존재한다.

## 맥락과 근거
August–November 2026; 단위는 응답 비중 %, 변화는 %p. 분모: Nationally representative country survey respondents; country-specific valid denominators not transcribed from thumbnail. 비교 기준: 동일 범주에서 두 시리즈의 비중. 원본 직접 숫자는 reported로 저장했다. 명목·실질 통화 기준은 응답 비중에는 해당하지 않는다.

## 관찰 및 설계
Adoption and addressable potential; stacked_column. 범주 순서와 시리즈 색상, 막대 길이(비율), 직접 레이블, 영점 기준을 보존한다. 수치 축 눈금은 원본처럼 생략하고 색상 범례를 사용한다. 데이터 순서와 값은 CSV, 색·제목·배치·주석은 config로 분리한다.

## 재사용 data_recipe
국가별 유효 응답자 가운데 사용 경험자와 미사용·시도 의향자를 상호배타적으로 집계한다. 사용 경험 비중으로 내림차순 정렬하며 동률은 기존 표시 순서를 유지한다. 두 집단을 누적하고 직접 레이블을 표기한다.

## 해석과 성립 조건·한계
미사용·시도 의향이 실제 이용으로 전환된다는 보장은 없다. 두 범주 합계가 100%일 필요는 없고 나머지 응답은 그래프에 표시하지 않는다. 국가별 조사 차이와 표본오차를 확인해야 한다. 전체 표본 가중 평균은 계산하지 않는다.

## 재사용 제안
지역별 Agent 사용률 및 아직 미사용이지만 사용 의향이 있는 잠재 사용자 규모를 비교한다.

## 실행
`pip install -r requirements.txt`; `python chart.py --theme source --output source.png --dpi 200`; neutral도 동일. 기존 Bronze는 변경하지 않고 별도 작업본에서 CSV 및 설정을 교체한다.

## 원본 차이
공식 썸네일에서 직접 확인한 18개 숫자를 사용. 색상과 글꼴 근사, 제목과 범례 문구 단축. 개별 국가 표본 수 작은 글씨는 정확한 전사를 보류.
