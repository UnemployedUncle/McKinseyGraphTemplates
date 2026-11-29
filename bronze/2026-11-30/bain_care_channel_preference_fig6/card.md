# Bain | Figure 6

출처: https://www.bain.com/insights/in-us-healthcare-consumer-loyalty-is-up-for-grabs-us-front-line-of-healthcare-2026/
게시일: 2026-11-16; 수집일: 2026-11-30; 관측 기간: 2025 survey; June 2026 survey

## 원문 사실: 세 문장 요약
의료 소비자는 대면 진료와 가상 진료를 선호한다. 대면 선호는 전년보다 낮아지고 가상 진료 선호가 높아졌다. AI 챗봇은 가장 비선호하는 채널로 더 자주 선택됐다.

## So what (해석)
비대면 의료 수요 증가와 AI 단독 진료에 대한 선호는 동일하지 않으므로 채널별 수용성을 구분해야 한다.

## 비즈니스 맥락과 데이터
비응급 진료의 채널 선택을 비교하여 디지털 전환의 수용성을 판단한다. 각 연도 응답자 500명 기준 가장 선호/비선호하는 채널 비중이다.

## 관찰: Grouped horizontal bar
채널별 4개 가로막대를 묶고 회색은 선호, 빨강은 비선호, 명도는 연도를 구분한다. 축 눈금 없이 공통 영점과 직접 레이블을 사용하며 채널 제목을 각 그룹 위에 둔다.

## 데이터 출처 및 계산
Source: Bain US Front Line of Healthcare (June 2026) and Healthcare Consumer Survey (2025); n=500 each. Rounded values.
모든 표시 원값은 reported. 차이는 표시값에서 계산한 derived이며 원값을 대체하지 않는다.

## 재사용 data_recipe
1. 동일 문항의 두 시점별 가장 선호/비선호 응답을 집계한다.
2. 채널별 4개 비율을 long format으로 저장한다.
3. 의미 순서 및 색상 계열을 유지하고 각각의 응답 합계와 반올림을 확인한다.

## 성립 조건·한계
조사 질문과 모집단이 비교 가능해야 한다. 선택지별 비중은 실제 이용량이나 개인의 전환을 뜻하지 않는다. 연도별 표본은 별개이며 2026 most 합계는 100, 2026 least 합계도 100, 2025 most/least 각각 100이다. 통계적 유의성 및 상세 가중치는 미공개.

## 재사용 제안
Agent UI 채널 및 업무별 선호도/비선호도 추이를 비교한다.

## 사용법
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 또는 `--theme neutral`. CSV와 config.json을 별도 작업본에서 수정한다.

## 원본 차이
원문 정적 썸네일과 비교; 제목 및 레이블 재작성, 글꼴과 여백 근사, 인터랙션 제외.
