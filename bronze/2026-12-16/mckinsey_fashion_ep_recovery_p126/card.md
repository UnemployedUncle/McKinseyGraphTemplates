# Economic profit recovery and forecast

## 원문 사실 (요지 3문장)
패션 산업의 경제적 이익은 2025년 회복했다. 매출과 마진이 개선되었다. 2026년 추가 회복이 전망된다.

## So what
2025년 경제적 이익 지수가 91에서 97로 반등했지만 2021년 기준 100에는 못 미쳤다.

## 맥락·지표·판단
2021–2026E; 2021 economic profit=100; EBITA margin percent. McKinsey Global Fashion Index. 표본은 368개 상장사이며 산업 전체 전수 자료가 아니다. 2026E는 전망이다. 범위 중앙값은 도형 배치만 위한 계산값이며 실제 공개값은 범위다. 공개 YoY는 반올림 지수로 재계산하지 않는다.

## 관찰: 설계
세로 막대, 회색 전망, 상단 YoY 원형 주석과 하단 EBITA margin 원형 주석. 고정 원 크기는 데이터 인코딩이 아니다.

## 재사용 제안 / data_recipe
동일 기업 집합의 세후 조정 영업이익에서 자본비용을 차감하고 기준연도 합계로 나누어 지수화한다. 별도 YoY와 EBITA margin을 산출하고 전망은 범위로 표시한다. Trading 사업의 자본비용 차감 후 수익성 추세에 활용한다.

## 성립 조건·반례
표본은 368개 상장사이며 산업 전체 전수 자료가 아니다. 2026E는 전망이다. 범위 중앙값은 도형 배치만 위한 계산값이며 실제 공개값은 범위다. 공개 YoY는 반올림 지수로 재계산하지 않는다.

## 실행
`python chart.py --theme source --output source.png --dpi 200` (neutral도 동일). CSV와 CONTEXT/THEME를 함께 갱신한다. 원문: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf — PDF printed page 126 (zero-based page 125), right economic profit panel, 2026-11-30.
