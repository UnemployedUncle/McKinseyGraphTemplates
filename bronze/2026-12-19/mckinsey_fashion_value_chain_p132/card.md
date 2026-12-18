# The State of Fashion 2027 — PDF printed page 132 (zero-based page 131), value chain quantitative panel

출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf · 발행 2026-11-30 · 수집 2026-12-19. 원본 위치: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf#page=132

## 원문 요지 (직접 요약)
패션 가치사슬의 이익 포착 수준을 비교한다. 브랜드·단일 브랜드 유통은 평균 경제적 이익 및 EBITA 마진에서 앞선다. 제조는 자본 집약도 및 경쟁 때문에 이익 포착에 제약이 있다.

## So what
브랜드·단일 브랜드 유통의 평균 EP 지수는 156으로 제조와 온라인 유통(각 13)보다 높다.

## Business context → evidence → decision
Trading 가치사슬의 단계별 이익 포착 및 자본효율 비교에 적용한다. 지표별 단위, 관측 기간, 분모는 CSV의 `unit`, `period`, `denominator`에 기록하였다. 서로 다른 단위·기간의 값을 합산하지 않는다. 원문 기준과 동일한 분모를 사용한 비교에서만 판단한다.

## 관찰과 시각화 설계
Insight type: Value chain profit distribution. x=가치사슬 순서, y=EP 지수; 색=제조/유통 헤더 구분, 막대 동일 너비, 하단 별도 마진·변화율, 공통 영점.

## Data source and limitations
Source: McKinsey Global Fashion Index. Resale/rental excluded; n=362 across shown groups. EP 지수의 정확한 기준 집계와 EP development 계산 방식은 이 패널에 미공개. 지수 156/13을 절대 이익 배수로 단정하지 않는다. 표본 수 합계 362는 재판매·대여 제외로 전체 368과 다르다. 관측값 16개는 공개 숫자이고 합성 또는 판독값은 없다. 파생 주석은 코드에서 계산한다. 수치의 nominal/real 구분이 필요한 화폐 금액은 이 패널에 직접 포함하지 않았다.

## Data recipe (재사용 제안)
1. 가치사슬 단계별 기업을 중복 없이 분류한다.
2. 동일 기간 EP 지수와 마진 및 표본 수를 산출한다.
3. 단계 순서대로 배열하고 EP 막대 및 보조 KPI를 표시한다.

## Message conditions / counterexamples
EP 지수의 정확한 기준 집계와 EP development 계산 방식은 이 패널에 미공개. 지수 156/13을 절대 이익 배수로 단정하지 않는다. 표본 수 합계 362는 재판매·대여 제외로 전체 368과 다르다. 동일한 범주 정의와 분모, 시점 비교가 전제다. 구성비 변화가 절대 규모 변화 또는 인과를 입증하지 않는다.

## Run
`python chart.py --theme source --output source.png --dpi 200` 또는 `--theme neutral`. `data.csv`와 `config.json`의 THEME/CONTEXT를 별도 작업 복사본에서 수정한다.

## Fidelity
4.57/5 자체평가. 정량 패널만 재현. 원본 페이지의 서술문과 로고 제외, 헤더 화살표·색·글꼴·막대 상대 여백 근사. 예시 기업명 일부 축약. 사용자 검수 승인 아님.
