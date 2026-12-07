# AI-assisted buyers report higher satisfaction at each stage

출처: https://www.bcg.com/publications/2026/ai-car-buying-buyer-frustration · Exhibit 2 · 게시 2026-12-03 · 수집 2026-12-08

## 원문 요지
BCG는 자동차 구매 여정의 AI 사용과 만족도를 조사한다. AI 사용 구매자는 각 단계에서 더 높은 만족도를 보고했다. 구매 과정의 특정 병목은 여전히 해결되지 않았다.

## So what
AI 이용 구매자의 단계별 만족도는 모든 표시 단계에서 높으며 격차는 재구매/충성도 단계 +5.6%p, 가격협상 +1.3%p이다.

## 데이터와 판단
BCG and Automotive News, 2026; total buyers 3,070; AI 952, non-AI 2,118; excludes did not experience stage. 기간: 2026 survey; fieldwork month not stated. 분모: Experienced stage within each buyer group; exact stage n not disclosed. 단위: %. 비교 기준은 동일한 응답 정의 또는 ROE 계산법이다.

## 차트 관찰
grouped: x축은 category, y축은 value, 색은 series, 길이/위치는 수치에 대응한다. 범주 순서는 원본 순서를 유지하며 직접 레이블 또는 마지막 점 레이블로 강조한다. 공개 수치 12개 보존, 6개 격차는 계산. 제목·글꼴·간격과 브래킷 근사. 원본은 화살촉 포함, 재현은 선 브래킷.

## 재사용 제안
Agent 이용/비이용 현업의 업무 단계별 만족도 및 격차 분석
1. 동일 업무 단계와 이용 여부 코호트를 정의한다.
2. 해당 단계를 경험한 사람을 분모로 만족 이상 비율을 집계한다.
3. 집단 차이를 %p로 계산한다.
4. 단계 순서대로 그룹 막대와 차이 브래킷을 표시한다.

## 조건·반례·한계
동일 질문과 단계 정의가 필요하다. AI 이용자가 스스로 선택된 집단이므로 관찰된 차이는 AI 인과효과가 아니며 표본 규모·오차가 없어 유의성을 단정할 수 없다.

## 실행
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 실행. neutral도 동일. CSV와 config의 category/series 순서를 함께 변경한다.

## 출처 구분 및 검증
CSV는 공개값 reported만 포함한다. 그래프에서 계산하는 순응답/집단 차이는 derived (%p). 명목/실질 구분은 응답비율에 해당하지 않는다.
자체점수 4.57/5; 사용자 검수 pending.
