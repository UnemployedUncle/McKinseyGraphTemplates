# The State of Fashion 2027

출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf · PDF printed page 130 (zero-based page 129), right EBITA margin panel · 게시 2026-11-30 · 수집 2026-12-18

## 글 요지 (사실)
패션 산업의 EBITA 마진은 세그먼트별로 다르게 움직였다. 고가 두 세그먼트는 2025년 전년 대비 악화했다. 중가 및 가치 세그먼트는 개선했다.

## So what (해석)
2025년 매출 비중이 45%인 중가 시장의 마진은 11.1%로 산업 평균 12.6%보다 낮으며, 2023년 대비 0.7%p 개선됐다.

## 맥락과 지표
McKinsey Global Fashion Index; 2023–25 EBITA 마진(%), 2025년 전체 매출 대비 비중(%), 2023–25 변화(%p). 2025년 산업 평균 12.6%.

## 시각 설계 (관찰)
Grouped horizontal bar + revenue bubbles + change callouts. 공통 영점; 막대 길이=마진, 원 면적=비중, 회색 원=변화량, 연도 색상, 행 구분선 및 산업 평균 기준선.

## Data recipe (재사용 제안)
1. 사업별 연도별 EBITA/매출을 계산한다. 2. 최신 매출 비중과 기준연도 대비 마진 차이를 계산한다. 3. 산업 전체 EBITA/매출을 별도 기준선으로 입력한다.

## 성립 조건·반례·한계
같은 회계 정의와 기간이어야 한다. 매출 비중은 2025년 기준이라 과거 가중치로 사용하지 않는다. 개별 기업 표본 및 가중치 미공개; 산업 평균은 공개값을 사용했다. 원본 중가 시장 Inditex 제외 주석(+0.6pp)은 설정에 별도 공개 주석으로 보존했다.

## 실행
`pip install -r requirements.txt` 후 `python chart.py --theme neutral --output neutral.png --dpi 200`. CSV와 config의 CONTEXT 및 THEME를 교체한다. 원본 이미지와 글꼴은 포함하지 않았다.
