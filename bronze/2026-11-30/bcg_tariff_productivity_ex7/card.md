# BCG | Exhibit 7

출처: https://www.bcg.com/publications/2026/ai-automation-reshape-manufacturing
게시일: 2026-11-23; 수집일: 2026-11-30; 관측 기간: 2025 baseline MVA; scenario assumptions September 2026 tariffs

## 원문 사실: 세 문장 요약
제조업 경쟁력은 기술과 무역 비용에 따라 달라진다. 낮은 생산성에서는 높은 관세가 기존 제조 부가가치를 보호한다. 급진적 생산성 개선에서는 개방 무역의 모형 결과가 더 높다.

## So what (해석)
생산성이 크게 향상되면 관세 보호의 상대적 가치가 양수에서 음수로 바뀔 수 있다.

## 비즈니스 맥락과 데이터
서유럽 제조 부가가치의 시나리오별 규모를 비교한다. 2025년 실질 USD billion, 동일한 글로벌 MVA를 재배분한 모형이며 기준 MVA 2,595이다.

## 관찰: Two-series scenario line chart with callouts
공통 기준점에서 두 정책별 선을 연결한다. 민트·황갈색으로 정책을 구분하고 직접 수치, 양방향 화살표, 번호와 오른쪽 설명으로 차이를 강조한다. y축 수치 눈금은 원본처럼 생략한다.

## 데이터 출처 및 계산
Source: BCG Manufacturing Competitiveness Advisor Tool; BCG Institute analysis.
Simulations hold global 2025 MVA, trade imbalances and exchange rates constant; not forecasts.
모든 표시 원값은 reported. 차이는 표시값에서 계산한 derived이며 원값을 대체하지 않는다.

## 재사용 data_recipe
1. 같은 기준연도 및 통화의 두 정책 시나리오를 정의한다.
2. 각 생산성 가정에서 다른 조건을 고정하고 결과 MVA를 산출한다.
3. 두 결과를 동일 순서에 배치하고 차이 high_tariffs - no_tariffs를 계산한다.
4. 차이의 부호 반전과 기준 수준 비교를 확인한다.

## 성립 조건·한계
시나리오는 동일 글로벌 MVA와 무역 불균형·환율 고정 가정에 의존한다. 실현 시점, 투자비용, 시장 성장 및 상세 모형 입력은 미공개이며 예측·인과 추정이 아니다. x축은 순서형 시나리오이므로 선의 기울기를 실제 생산성 단위당 효과로 읽지 않는다.

## 재사용 제안
Trading 원가 절감 수준별 관세/물류 전략 또는 Agent 생산성별 구축 대안의 손익 비교.

## 사용법
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 또는 `--theme neutral`. CSV와 config.json을 별도 작업본에서 수정한다.

## 원본 차이
원문 499px 이미지의 표시값을 읽었다. 제목, 글꼴, 설명문은 재작성; 축과 주석 위치 근사. 가속 시나리오의 설명을 원문의 의미에 맞춰 재작성했다. 눈금 없는 축과 시나리오 간 동일 간격을 유지했으며, y축의 절대 범위는 공개되지 않아 근사했다.
