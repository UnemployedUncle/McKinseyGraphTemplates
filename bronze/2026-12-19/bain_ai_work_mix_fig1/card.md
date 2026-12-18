# Rethinking Work Holistically Is the Key to Unlocking Results from AI — Figure 1

출처: https://www.bain.com/insights/rethinking-work-holistically-is-key-to-unlocking-results-from-AI/ · 발행 2026-12-16 · 수집 2026-12-19. 원본 위치: https://public.flourish.studio/visualisation/30949758/thumbnail

## 원문 요지 (직접 요약)
AI 도입 목표 대비 실제 성과는 제한적이다. 기업은 향후 업무 수행 방식에서 AI 역할 확대를 예상한다. 업무와 인력·운영모델을 함께 재설계하는 것이 중요하다.

## So what
독립적으로 사람이 수행하는 업무 비중은 56%에서 3년 뒤 29%로 낮아지고 AI 보조 및 완전 자동화 비중이 늘어날 것으로 응답했다.

## Business context → evidence → decision
Agent 도입 전후 업무 수행 주체별 업무량 변화와 자동화 목표 비교에 적용한다. 지표별 단위, 관측 기간, 분모는 CSV의 `unit`, `period`, `denominator`에 기록하였다. 서로 다른 단위·기간의 값을 합산하지 않는다. 원문 기준과 동일한 분모를 사용한 비교에서만 판단한다.

## 관찰과 시각화 설계
Insight type: Expected work mix shift. x=구성비 0–100, y=현재/3년 후; 회색/연적색/적색=수행 방식; 각 구간 오른쪽 수치, 범례 상단.

## Data source and limitations
Source: Bain People & Organization Survey on AI and the Workforce, Aug 2026 (n=610). Totals may differ due to rounding. 2026년 8월 설문 610명. 3년 뒤 수치는 응답자의 기대이며 실제 실적이 아니다. 미래 합계 101%는 원문 반올림; 막대 폭만 정규화한다. 업무량은 인원수와 동일하지 않다. 관측값 6개는 공개 숫자이고 합성 또는 판독값은 없다. 파생 주석은 코드에서 계산한다. 수치의 nominal/real 구분이 필요한 화폐 금액은 이 패널에 직접 포함하지 않았다.

## Data recipe (재사용 제안)
1. 업무량 측정 단위를 고정하고 인간 단독·AI 보조·완전 자동화를 상호 배타적으로 분류한다.
2. 현재와 계획 시점의 구성비를 동일 분모로 계산한다.
3. 100% 누적 가로 막대를 만들고 반올림 원값을 레이블에 유지한다.

## Message conditions / counterexamples
2026년 8월 설문 610명. 3년 뒤 수치는 응답자의 기대이며 실제 실적이 아니다. 미래 합계 101%는 원문 반올림; 막대 폭만 정규화한다. 업무량은 인원수와 동일하지 않다. 동일한 범주 정의와 분모, 시점 비교가 전제다. 구성비 변화가 절대 규모 변화 또는 인과를 입증하지 않는다.

## Run
`python chart.py --theme source --output source.png --dpi 200` 또는 `--theme neutral`. `data.csv`와 `config.json`의 THEME/CONTEXT를 별도 작업 복사본에서 수정한다.

## Fidelity
4.71/5 자체평가. 원본 1000×152 썸네일을 확인. 101% 반올림의 폭만 정규화. 범례 명칭 축약, 글꼴 및 세로 여백 근사. 인터랙션 제외. 사용자 검수 승인 아님.
