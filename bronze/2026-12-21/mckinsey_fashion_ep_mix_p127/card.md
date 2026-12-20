# The State of Fashion 2027 — PDF printed page 127 (zero-based page 126), right economic profit mix panel

출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf (게시 2026-11-30, 수집 2026-12-21)

## 글 요지
패션 산업은 2025년 경제적 이익을 일부 회복했다. 비럭셔리 부문이 개선을 주도했다. 럭셔리의 부진은 전체 회복을 제약했다.

## So what
2025년 경제적 이익 지수 순증 6점은 패션 +7점과 럭셔리 -1점의 합이다.

## 분석 및 설계
산업 전체 성과 회복을 세그먼트별로 분해한다. 기간: 2021–2023 average, 2024, 2025, 2026E; 단위: index points (2021 industry EP=100); 분모: 2021 total industry economic profit. 유형: stack_range. 기간별 누적 막대, 색으로 부문 분리, 막대 사이 회색 원에 부문별 지수 변화, 전체 높이와 레이블에 총량. 원본 정량 패널만 재현.

## 데이터 근거
McKinsey Global Fashion Index; segment sample and exact forecast aggregation not disclosed. CSV의 비어 있는 변화량은 해당 없음이며 공개값만 입력했다.

## Data recipe
동일 기준연도 전체 EP로 각 부문 EP를 나누어 100을 곱한다. 부문 지수를 합산하고 동일 기간의 차이를 구한다. 전망은 원 공개 범위와 실제값을 분리한다.

## 성립 조건과 한계
모든 세그먼트가 동일한 양의 기준 EP를 공유하고 상호 배타적이어야 한다. 2021–23 평균 대비 차이는 연간 YoY가 아니다. 전망 범위 끝점은 독립적으로 합산하지 않는다. 전망 막대 높이는 공개 범위 중앙값, 글꼴·원 크기 및 배치 근사. 첫 변화량은 3개년 평균 대비.

## 재사용
별도 폴더에 복사해 data.csv 및 config.json의 THEME/CONTEXT를 수정한 뒤 `python chart.py --theme neutral --output neutral.png --dpi 200`을 실행한다.
