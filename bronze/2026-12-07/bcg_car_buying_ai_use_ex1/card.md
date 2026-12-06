# AI and car-buying buyer frustration

출처: https://www.bcg.com/publications/2026/ai-car-buying-buyer-frustration · 2026-12-03 · Exhibit 1 · 수집 2026-12-07

## 원문 사실 및 글 요지
BCG는 자동차 구매 과정에서 AI가 어떻게 쓰이는지 조사했다.
모델 비교와 가격 조사에 이용이 집중된다.
금융 관련 질문은 다른 명시적 활동보다 적게 언급된다.

## So what
AI 이용 구매자의 모델·기능 비교는 44.1%, 금융·대출 질문은 3.3%로 명시된 사용 목적 중 가장 낮다.

## 관찰과 판단
Horizontal ranked bars, direct labels, common zero baseline; financing highlighted orange, residual gray and last.

데이터: BCG survey of 3,070 buyers across Germany, UK and US; parallel 440 executives; Exhibit 1 AI users n=952, open-text themes.

## 재사용 data_recipe
1. AI 사용 경험이 있는 구매자 집단을 정의한다.
2. 자유응답을 상호 일관된 카테고리로 코딩한다.
3. 해당 집단을 분모로 카테고리별 응답 비율을 계산한다.
4. 내림차순 배치하고 잔여 범주를 끝에, 분석 대상만 강조한다.

재사용 제안: Agent 기능 이용률과 낮은 이용의 중요 업무를 함께 식별.

## 메시지 성립 조건 / 반례 / 한계
동일 관측 정의, 단위, 분모, 비교 기간 및 범주가 필요하다. 복수 언급 가능, 합계 100%로 정규화하지 않음. 자기보고 및 자유응답 코딩에 영향받음. 낮은 사용률은 미충족 수요 또는 우선순위 자체를 증명하지 않는다.

## 사용 방법
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 또는 neutral 테마를 사용. CSV 값 및 config의 THEME/CONTEXT를 교체한다. 기존 Bronze는 직접 수정하지 않는다.

## 원본과 차이
원본 공개값 8개 및 순서 보존. 범주명·제목·글꼴·주석은 간결하게 재작성, 색과 여백 근사.
