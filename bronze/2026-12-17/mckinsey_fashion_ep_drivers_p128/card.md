# The State of Fashion 2027 — PDF printed page 128 (zero-based page 127), right EP drivers panel

출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf | 게시 2026-11-30 | 수집 2026-12-17

## 원문 사실 요지
패션 가치 세그먼트별 경제적 이익 변화를 비교한다. 중가 시장의 매출과 수익성이 함께 개선되었다. 럭셔리에서는 매출 및 수익성이 감소했다.

## So what
중가 시장은 매출 비중 45%와 매출·수익성 동반 개선으로 2025년 경제적 이익 변화에 가장 크게 기여했다.

## 분석 및 표현 관찰
세그먼트별 수익성 변화와 규모를 함께 진단 → percent, percentage points, index points, 2024–2025; revenue share 2025, industry revenue; segment-specific metrics; EP index 2021=100 → 중가 시장은 매출 비중 45%와 매출·수익성 동반 개선으로 2025년 경제적 이익 변화에 가장 크게 기여했다.
인사이트: Driver matrix and size comparison. 행=세그먼트, 열=지표; 원 크기=매출 비중, 셀 색=EP 영향 방향 및 강도, 행 구분선과 그룹 띠, 우측 EP 지수 변화.

## 데이터 출처 및 계산
McKinsey Global Fashion Index. EP 지수는 2021=100 기준의 변화이며 매출 성장률과 합산할 수 없다. 자본집약도 색 방향은 원본의 표시 관례를 따른다. 분해 모형·정확한 가중치 미공개. 인과 추정이 아니다. 값별 출처는 data.csv 참조.

## 재사용 제안
Trading 상품군별 매출 기여·수익성·자본 비용을 한 행에서 비교한다.
1. 상호 배타적 세그먼트 정의 → 동일 기간 매출·NOPAT·자본비용 집계 → 매출 비중과 변화율·%p·EP 지수 변화 계산 → 공통 기준으로 비교.
2. 분모·기간·통화와 표본 포함 기준을 통일한다.
3. config.json의 CONTEXT 제목·열 매핑·범례·주석과 THEME를 변경하고 검증한다.

## 반례·한계
EP 지수는 2021=100 기준의 변화이며 매출 성장률과 합산할 수 없다. 자본집약도 색 방향은 원본의 표시 관례를 따른다. 분해 모형·정확한 가중치 미공개. 인과 추정이 아니다. 우측 정량 패널만 재현; 원의 정확한 면적 스케일, 글꼴, 제목과 각주 근사. 원본 셀 명암의 연속 강도는 단순화.

## 사용
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 및 neutral 반복. 별도 작업 폴더에서 수정한다.
