# The State of Fashion 2027 — PDF printed page 77 (zero-based page 76), left new brand trial panel

발행: 2026-11-30 | 수집: 2026-12-25

출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf

원본 위치: PDF page 77

## 글 요지 (해석)
- 신규 브랜드 발견 경로는 세대별로 다르다.
- 젊은 세대는 리뷰와 광고에 상대적으로 민감하다.
- 가격 가치의 중요도는 상대적으로 기성 세대에서 높다.

## So what
Gen Z는 리뷰와 광고를 신규 브랜드 선택 요인으로 전체보다 각각 10%p, 11%p 더 자주 지목했다.

## 비즈니스 맥락과 인코딩
Top 10 reasons to try a new brand | % of respondents. 유형: signed_panels. 행/열 순서는 원본 유지. Source: BoF–McKinsey State of Fashion 2027 Consumer Survey. Differences in percentage points.
전체는 0 기준 막대(%), 세대별 패널은 차이(%p)와 0 기준선; 절대차 6%p 이상을 강조한다.

## Data recipe
1. 응답자별 세대와 복수 선택 항목을 기록한다.
2. 전체와 세대별 선택자/유효 응답자×100을 계산한다.
3. 세대별 응답률에서 전체 응답률을 차감하고 전체 응답률 순서로 정렬한다.

## 성립 조건과 반례/한계
원본 조사 표본과 가중치 미확인. 세대별 차이는 원인이나 실제 구매전환 효과를 입증하지 않는다. 복수응답 합산 금지. 비교 모집단 및 정의가 유지되어야 한다.

## 재사용 제안
Agent 사용 이유를 전체 응답률 및 조직별 편차로 비교하여 공통 요구와 집단 특화 요구를 구분한다.

## 실행
`python chart.py --theme neutral --output neutral.png --dpi 200` (source도 가능). CSV 및 config만 수정한다.
