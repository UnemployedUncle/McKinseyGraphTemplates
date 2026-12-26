# Holding Ground, Shifting Boundaries: Luxury Goods Worldwide Market Study — Figure 1

출처: https://www.bain.com/insights/holding-ground-shifting-boundaries-luxury-goods-worldwide-market-study/ | 게시 2026-12-21 | 수집 2026-12-27

## 원문 사실 요지
세계 럭셔리 시장은 2017년보다 커졌다. 최근에는 시장의 성장 속도가 둔화됐다. 2026년에도 카테고리별 성장 방향은 다르다.

## So what
세계 럭셔리 지출은 2017년 대비 약 30% 확대되었으나 2026년 추정치는 전년과 거의 동일하다.

## 의사결정 질문
장기 확대와 최근 정체 중 어떤 현상에 대응할 것인가?

## 데이터와 해석
장기 시장 확대와 최근 정체를 구분. 단위 EUR billion, current exchange rates; 기간 selected years 2017–2026E; 분모 Worldwide luxury spending, nine segments, revised historical perimeter; 출처 Bain & Company Luxury Study; 표본 시장 추정; 세부 모형 미공개.

## 시각화 관찰
column chart with discontinuous categorical time axis and growth bracket; {"x": "selected years categorical, breaks for omitted years", "y": "market spending", "color": "single red series", "annotation": "net growth from first to last"}.

## 후보 축과 대안 (재사용 제안, 원본과 구분)
{"market_value": "절대 규모", "year": "장기 추세", "status": "실적/추정", "constant_fx_growth": "환율 영향 제거"}. 채택: market_value, year, status. 매년 자료가 있으면 실제 간격 line chart, 성장 동인 분석은 waterfall. 환율·범위 변경은 별도 패널.

## Data recipe
1. 시장 범위 및 통화 고정
2. 선택 기간 총액 집계
3. 누락 연도 표시
4. 최종 추정치 E 표시
5. 증가율=(last/first-1)*100

## 성립 조건과 반례
- 과거 계열은 동일한 시장 범위로 재산정
- 동일 환율 기준
- 2026E는 확정 실적 아님
- 선택 연도 간 간격은 동일 시간 간격 아님

## 실행 및 읽는 법
`python chart.py --theme neutral --output neutral.png --dpi 200`
CSV의 각 행이 하나의 도형 또는 막대를 구성한다. render 함수가 행의 수치를 위치와 크기로 변환한다. 기존 Bronze를 수정하지 말고 별도 복사본에서 편집한다.

## 데이터 → 도형 (실행 흐름)
`vals=data.value.to_numpy()`는 1172~1526의 공개값이다. `ax.bar`는 0부터 해당 값까지 표시한다. `growth=(vals[-1]/vals[0]-1)*100`은 30.2%로 표시 시 약 30%. `year` 차이가 1보다 크면 축 생략 표시를 넣는다. 규모·연도·추정 여부를 선택해 장기 성장과 최근 정체를 구분한다.
