# How AI Is Reshaping the Consumer Purchase Journey — Exhibit 1

출처: https://www.bcg.com/publications/2026/how-consumers-use-ai-to-shop-and-buy · 발행 2026-12-10 · 수집 2026-12-19. 원본 위치: https://boston-consulting-group-brightspot.s3.amazonaws.com/f9/86/78a72d8b4b5db673500685ec5391/how-ai-is-reshaping-the-consumer-purchase-journey-ex01.png

## 원문 요지 (직접 요약)
소비자의 구매 과정에서 AI 활용이 빠르게 늘었다. 소득과 세대별 이용 경험 비율에 차이가 있다. 브랜드는 AI 추천에서 발견되고 신뢰받는 방식을 설계할 필요가 있다.

## So what
AI 쇼핑 이용률이 2025년 10%에서 2026년 31%로 증가했고 고소득층(43%)과 젊은 세대(42%)에서 높다.

## Business context → evidence → decision
Agent 최초 이용률의 기간별 증가와 조직별 편차 비교에 적용한다. 지표별 단위, 관측 기간, 분모는 CSV의 `unit`, `period`, `denominator`에 기록하였다. 서로 다른 단위·기간의 값을 합산하지 않는다. 원문 기준과 동일한 분모를 사용한 비교에서만 판단한다.

## 관찰과 시각화 설계
Insight type: Adoption growth and segment heterogeneity. 왼쪽 x=연도, y=응답률, 밝은/어두운 녹색; 오른쪽 x=응답률, y=소득·세대; 점선=전체 31%; 3x는 반올림 파생 주석.

## Data source and limitations
Source: BCG Center for Customer Insight survey 2026; Global Consumer Radar 2025. 2026 n=13,189, 12 markets. 2026년 12개 시장 13,189명; 2025년과 세부 그룹의 유효 표본 및 가중치는 미공개. 횡단면 비교로 동일인 변화나 소득의 인과 효과를 추정하지 않는다. 관측값 9개는 공개 숫자이고 합성 또는 판독값은 없다. 파생 주석은 코드에서 계산한다. 수치의 nominal/real 구분이 필요한 화폐 금액은 이 패널에 직접 포함하지 않았다.

## Data recipe (재사용 제안)
1. 동일 문항으로 연도별 응답률을 산출한다.
2. 소득·세대별 유효 응답자를 분모로 그룹별 비율을 산출한다.
3. 전체 추세는 세로 막대, 세그먼트는 가로 막대로 배치하고 최신 전체 비율을 기준선으로 표시한다.

## Message conditions / counterexamples
2026년 12개 시장 13,189명; 2025년과 세부 그룹의 유효 표본 및 가중치는 미공개. 횡단면 비교로 동일인 변화나 소득의 인과 효과를 추정하지 않는다. 동일한 범주 정의와 분모, 시점 비교가 전제다. 구성비 변화가 절대 규모 변화 또는 인과를 입증하지 않는다.

## Run
`python chart.py --theme source --output source.png --dpi 200` 또는 `--theme neutral`. `data.csv`와 `config.json`의 THEME/CONTEXT를 별도 작업 복사본에서 수정한다.

## Fidelity
4.57/5 자체평가. 원본 499×319 이미지로 확인. 제목 표현, 그룹 헤더 배경, 점선, 색과 여백 근사. 고해상도 원본 직접 확인하지 못함. 사용자 검수 승인 아님.
