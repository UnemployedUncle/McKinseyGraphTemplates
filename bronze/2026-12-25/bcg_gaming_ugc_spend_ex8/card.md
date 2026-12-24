# Global Gaming Report 2027 — Exhibit 8

발행: 2026-12-09 | 수집: 2026-12-25

출처: https://www.bcg.com/publications/2026/video-gaming-report-revenue-per-hour

원본 위치: Official Exhibit 8 image

## 글 요지 (해석)
- UGC는 많은 게이머에게 도달한다.
- 지출의 대부분을 UGC에 사용하는 집단은 작다.
- 이용시간 증가가 수익으로 연결될지는 추가 검증이 필요하다.

## So what
전체 게이머 중 62%가 UGC에 지출의 20% 이하를 배분한 구간에 속한다.

## 비즈니스 맥락과 인코딩
Global players by share of spending on UGC, 2026 (%). 유형: distribution. 행/열 순서는 원본 유지. Source: BCG Global Gaming Survey 2026 (n=2,850); BCG analysis. UGC = user-generated content.
x는 지출비중 구간(순서형), y는 응답자 구성비(%), 높이만 데이터에 비례한다. 막대 위 레이블 및 우측 설명 패널.

## Data recipe
1. 사용자별 전체 지출과 UGC 지출을 집계한다.
2. 분모가 양수인 대상에 대해 지출 비중을 계산하고 무지출 처리 규칙을 명시한다.
3. 원본과 동일한 비중 구간별 응답자 비율을 산출한다.

## 성립 조건과 반례/한계
조사 전체 n=2,850; 해당 문항 유효 표본 및 무지출 처리, 가중치 미공개. 0–10 구간 안의 0% 비중은 식별 불가. 분포만으로 평균 지출비중을 정확히 계산할 수 없다. 비교 모집단 및 정의가 유지되어야 한다.

## 재사용 제안
Agent 사용자가 전체 업무시간 또는 전체 실행건수에서 자동화에 배분하는 비중의 분포를 비교한다.

## 실행
`python chart.py --theme neutral --output neutral.png --dpi 200` (source도 가능). CSV 및 config만 수정한다.
