# Bain — Technology executives report greater AI disruption risk

## 원문 요지
AI가 기존 산업을 변화시킬 위험에 대한 인식은 업종별로 다르다.
기술 산업 응답자의 위험 인식은 최근 높아졌다.
비기술 산업에서는 동일한 상승 추세가 나타나지 않는다.

## So what
2026년 3분기 높은 또는 매우 높은 AI 교란 위험을 예상한 기술 집단은 59%, 비기술 집단은 32%였다.

## 사실 및 비즈니스 맥락
기술 변화에 따른 경쟁 위협의 주관적 인식을 업종별·시점별로 비교한다. 지표·기간·분모: Share rating AI disruption risk as high or very high, %; valid respondents per tech/non-tech subgroup and quarter (not disclosed). 출처: https://www.bain.com/insights/survey-workflow-redesign-is-key-to-ai-success/ (2026-11-18, Figure 4); 수집 2026-12-04. Bain AI readiness surveys; Figure 4 Flourish 30550253 thumbnail.

## 관찰 및 설계
Segment divergence / stacked column comparison. X=period, 패널=panel (원문 순서), Y=성장률 또는 구성비, 색=실적/전망 또는 구성 분류; 막대 높이=입력값(전망 범위는 중앙값), 막대 폭=고정, 직접 수치 레이블, 공통 축 및 영점. 총량은 원본 이미지 공개값. 내부 분할 추정 및 보완 계산값을 명시. 제목·글꼴·여백 근사, 인터랙션 제외.

## data_recipe
1. 동일 위험 설문 문항을 반복 조사한다.
2. 집단별 유효 응답자 분모로 높은·매우 높은 위험 비율을 계산한다.
3. 합계와 내부 구간을 별도로 검증하고 두 패널의 동일 축을 사용한다.

## 해석의 조건·한계
전체 조사 n=184/197/200, 집단별 유효 표본 수 미공개. 자기보고 위험 인식이지 객관적 위험 확률이 아니다. 원문 이미지 합계와 HTML 대체 텍스트 수치가 불일치하여 이미지 표시값 우선. 내부 분할은 픽셀 판독(±1%p)이며 공개 정확값 아님.

## 재사용 제안
업무별 Agent 전환 위험 인식의 시계열 비교. 동일 분모·단위·관측 정의가 충족되지 않으면 비교 메시지를 변경한다.

## 사용
`python chart.py --theme source --output source.png --dpi 200` 또는 neutral. data.csv와 config.json 교체.
