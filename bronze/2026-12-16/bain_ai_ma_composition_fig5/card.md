# AI-related strategic deal composition

## 원문 사실 (요지 3문장)
2026년 AI 관련 전략적 거래에서 인프라 비중이 가장 높았다. 건수보다 거래액 비중이 더 높다. AI 역량 확보 거래도 중요한 유형으로 나타났다.

## So what
AI 인프라 거래가 AI 관련 M&A 건수의 57%, 거래액의 70%를 차지했다.

## 맥락·지표·판단
2026 Jan 1–Nov 15; AI deals by count and value separately. Dealogic; Bain analysis; 240 AI deals. 2026년 11월 15일까지 발표 거래이며 완료 거래가 아니다. 건수와 거래액 분모는 다르다. 4개 미표시 구간은 1000px 썸네일의 388px 막대 높이 기준 경계 차이(14,9,22,5px)를 읽고 정수 반올림했다. 각각 ±1pp의 보수적 판독 오차. 정확한 값은 미공개.

## 관찰: 설계
100% 누적 세로 막대 두 개, 적색 인프라 강조, 내부 숫자, 총량과 전체 전략적 거래 비중 별도 표시.

## 재사용 제안 / data_recipe
각 거래의 주 목적을 상호 배타적으로 분류하고 건수 및 거래액의 구성비를 별도 산출한다. 전체 전략적 거래 대비 비중은 별도 분모로 계산한다. Trading의 거래 건수 대 금액 구성을 비교한다.

## 성립 조건·반례
2026년 11월 15일까지 발표 거래이며 완료 거래가 아니다. 건수와 거래액 분모는 다르다. 4개 미표시 구간은 1000px 썸네일의 388px 막대 높이 기준 경계 차이(14,9,22,5px)를 읽고 정수 반올림했다. 각각 ±1pp의 보수적 판독 오차. 정확한 값은 미공개.

## 실행
`python chart.py --theme source --output source.png --dpi 200` (neutral도 동일). CSV와 CONTEXT/THEME를 함께 갱신한다. 원문: https://www.bain.com/insights/looking-back-m-and-a-report-2027/ — Figure 5, 2026-12-14.
