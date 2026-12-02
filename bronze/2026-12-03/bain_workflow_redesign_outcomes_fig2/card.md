# Bain — 100% horizontal stacked bar and two stacked outcome columns

- 원문: https://www.bain.com/insights/survey-workflow-redesign-is-key-to-ai-success/
- 게시일 2026-11-18 / 수집일 2026-12-03 / 관측·전망 기간 Q3 2026 survey
- 그림: Figure 2

## 글 요지 (직접 요약)
AI 도입 기업의 실질적 성과 보고가 늘고 있다. 단순 도구 추가보다 업무 재설계 수준이 높은 집단에서 목표 초과 비중이 높았다. 다만 전면적인 재구축을 수행한 응답 비중은 25%에 그쳤다.

## So what (해석)
업무 흐름을 전면 재구축한 집단의 목표 초과 비중은 48%로 그 외 집단 23%의 약 2.1배다.

## 비즈니스 질문 → 데이터 → 판단
원문 사실: Bain AI readiness surveys; Q3 2026 n=200 overall; Flourish 30552546. 관측 범위 및 분모: Bain AI readiness survey Q3 2026 n=200 overall; subgroup / item n undisclosed. 단위: percent. 비교는 Q3 2026 survey에 해당하며, 공개값과 파생·추정값의 차이는 data.csv에 명시했다. 이 데이터로 Process maturity versus outcome를 판단한다.

## 시각화 관찰
상단 100% 가로막대에 재설계 수준별 적색 명도, 직접 비율과 10% 눈금; 하단 두 세로 누적막대, 목표 초과 합계 표시 및 범례. 첫 막대 내부 구분은 추정. 크기는 값에 비례하며 원본의 시각적 범주 순서를 보존했다. 데이터가 바뀌면 막대와 레이블 위치는 다시 계산한다.

## data_recipe (재사용 제안)
1. 업무 재설계 정도를 배타적인 네 가지 수준으로 분류한다.
2. 전체 유효 응답자 기준 각 수준의 구성비를 구한다.
3. 재구축 집단과 나머지 집단을 분리하고 각 집단 내 목표 초과 및 크게 초과 비중을 계산한다.
4. 서로 다른 분모를 섞지 않고 구성막대와 성과막대를 분리한다.

적용 예: Agent 적용 수준별 업무 재설계 성숙도와 목표 초과 응답을 연결하되 동일 KPI·관측 기간·집단 분모를 유지.

## 메시지 성립 조건·반례·한계
관찰적 자기보고 설문이며 재설계가 성과를 유발했다는 증거가 아니다. 집단별 유효 표본과 가중치 미공개. 첫 성과 막대 내부 구분은 썸네일 픽셀 판독으로 2±1%p 추정, 나머지 21±1%p는 총량에서 차감했다. 구성막대 성과 열은 해당 없음(not_applicable)으로 공란이며 관측값이 아니다.

## 실행 및 자체검증
`pip install -r requirements.txt` 이후 `python chart.py --theme source --output source.png --dpi 200` 또는 `--theme neutral`을 사용한다. CSV와 config.json의 THEME/CONTEXT를 수정하되 기존 Bronze는 수정하지 않는다. 실제 렌더 2회, 자체점수 4.57/5. 공개 구성비 4개와 성과 총량 2개, 재구축 집단의 공개 내부값 2개 유지. 다른 집단 내부값은 2±1%p 판독 및 21±1%p 파생값; 직접 숫자로 표시하지 않고 추정임을 각주에 명시. 제목, 글꼴, 여백 근사; 원본 인터랙션 제외. 사용자 검수 pending, 학습 승인 없음.
