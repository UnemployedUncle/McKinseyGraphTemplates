# Bank return on equity across three eras

출처: https://www.bain.com/insights/future-of-banking-strategy-for-ai-era/ · Figure 1 (Flourish 30542253) · 게시 2026-11-12 · 수집 2026-12-08

## 원문 요지
Bain은 금융위기 이후 은행 수익성의 장기 변화를 검토한다. 지역별 회복 경로에는 차이가 있다. AI는 향후 경쟁 구도와 수익성의 추가 변수가 될 수 있다.

## So what
2025년 표시된 4개 ROE 계열은 2006년 고점보다 낮다. 미국권은 2025년 가장 높은 표시 계열이다.

## 데이터와 판단
S&P Capital IQ; Bain analysis; top 30 banks by 2025 assets; in-year asset weighted average; China excluded. 기간: 2005–2025. 분모: Asset-weighted annual bank ROE; top 30 by 2025 assets, excluding China. 단위: %. 비교 기준은 동일한 응답 정의 또는 ROE 계산법이다.

## 차트 관찰
line: x축은 category, y축은 value, 색은 series, 길이/위치는 수치에 대응한다. 범주 순서는 원본 순서를 유지하며 직접 레이블 또는 마지막 점 레이블로 강조한다. 84개 값 모두 썸네일 픽셀 수동 판독. 축 y=424 at 0%, y=100 at 20%; 16.2px/pp; x=51+42.35*(year−2005). 보수적으로 모든 점 ±0.8pp. 정확한 원본 값과 인터랙티브 툴팁은 미확보. 국면 경계 2008/2013/2022. 제목·여백·색 근사.

## 재사용 제안
산업/사업별 수익률 장기 추세와 구조 변화 구간 비교
1. 동일 기업 모집단과 연도별 가중치를 정의한다.
2. 연도·지역별 ROE를 자산 가중평균한다.
3. 공통 축에서 네 시계열을 연결한다.
4. 구조적 국면을 배경으로 표시하고 마지막 점에 계열명을 붙인다.

## 조건·반례·한계
2025년 자산 상위 표본의 과거 수익률이므로 전체 은행 모집단을 대표하지 않을 수 있다. 국면 색상은 인과적 식별이 아니다. 추정 오차로 근접 계열 순위는 뒤바뀔 수 있다.

## 실행
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 실행. neutral도 동일. CSV와 config의 category/series 순서를 함께 변경한다.

## 출처 구분 및 검증
모든 행은 digitized_estimate; 오차 ±0.8%p, 원본 툴팁 미확보. 명목/실질 조정 정보는 공개되지 않았다.
자체점수 4.57/5; 사용자 검수 pending.
