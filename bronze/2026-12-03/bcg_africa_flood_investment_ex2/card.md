# BCG — positive cumulative waterfall with total bar

- 원문: https://www.bcg.com/publications/2026/africa-from-crisis-to-resilience-sustainable-water-opportunity
- 게시일 2026-11-25 / 수집일 2026-12-03 / 관측·전망 기간 cumulative investment required through 2030
- 그림: Exhibit 2

## 글 요지 (직접 요약)
아프리카의 물 리스크는 지역별로 집중되어 있다. 보고서는 홍수와 가뭄, 위생을 구분해 인프라 투자 필요액을 추정한다. 홍수 대응 투자에서는 이집트가 큰 비중을 차지한다.

## So what (해석)
홍수 대응 투자 필요액 309.8억 달러 중 이집트가 178.6억 달러(약 58%)로 가장 큰 비중을 차지한다.

## 비즈니스 질문 → 데이터 → 판단
원문 사실: World Resources Institute; World Bank; BCG analysis (as cited in exhibit). 관측 범위 및 분모: 10 highest flood-risk countries; total 30.98 USD bn. 단위: USD billion. 비교는 cumulative investment required through 2030에 해당하며, 공개값과 파생·추정값의 차이는 data.csv에 명시했다. 이 데이터로 Contribution and concentration를 판단한다.

## 시각화 관찰
원문 순서의 양의 누적 부동 막대, 녹색 국가별 기여 및 주황 총량, 직접 금액·비중, 숨은 y축, 하단 해설. 막대 위치는 누적합 계산. 크기는 값에 비례하며 원본의 시각적 범주 순서를 보존했다. 데이터가 바뀌면 막대와 레이블 위치는 다시 계산한다.

## data_recipe (재사용 제안)
1. 동일 기간과 통화 기준의 국가별 투자 필요액을 모은다.
2. 분석 범위와 중복 없는 구성 항목을 정의한다.
3. 원문 순서를 order에 기록하고 누적합 및 구성비를 계산한다.
4. 공개 총량과 비교하고 반올림 차이를 별도 기록한다.

적용 예: 지역별 신규 시장 진입 투자 또는 물류 리스크 대응 예산의 집중도를 설명하는 누적 waterfall.

## 메시지 성립 조건·반례·한계
모형에 따른 필요 투자액이며 실제 집행액이나 투자수익률이 아니다. 선정한 10개 고위험 국가에 한정된다. 상세 가정과 명목/실질 기준은 도형에서 확인되지 않았다. 국가별 위험 순서와 투자액 순서는 다르다.

## 실행 및 자체검증
`pip install -r requirements.txt` 이후 `python chart.py --theme source --output source.png --dpi 200` 또는 `--theme neutral`을 사용한다. CSV와 config.json의 THEME/CONTEXT를 수정하되 기존 Bronze는 수정하지 않는다. 실제 렌더 2회, 자체점수 4.57/5. 원본 11개 금액과 순서, 누적 막대 및 총량 유지. 비중은 공개 금액에서 계산. 제목과 해설은 다시 작성; 글꼴, 여백 및 주석 배치 근사. 사용자 검수 pending, 학습 승인 없음.
