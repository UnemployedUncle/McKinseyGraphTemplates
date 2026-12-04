# Industrial Companies Are Struggling to Capture AI Returns · Snap Chart (Flourish 30772749)

출처: https://www.bain.com/insights/industrial-companies-are-struggling-to-capture-ai-returns-shap-chart/
게시일 2026-12-03; 수집일 2026-12-05; 확인 위치 Flourish 30772749 thumbnail.

## 글 요지 (직접 요약)
산업 기업의 AI 지출 확대 계획에도 비용 절감 실적은 목표에 못 미치는 경우가 많다. IT 우선순위 경쟁과 성과 책임의 부재가 실행의 제약으로 지목된다. 반복 가능한 업무 프로세스에 AI를 연결하고 사업 성과를 검증하는 접근이 중요하다.

## So what
11% 이상 비용 절감을 목표로 한 응답 비중은 53.8%, 실제 달성 비중은 41.4%로 12.4%p 낮다.

## 맥락과 근거
2026 survey, prior 24 months; 단위는 응답 비중 %, 변화는 %p. 분모: Advanced manufacturing and services companies, n=121; question-specific n not separately disclosed. 비교 기준: 동일 범주에서 두 시리즈의 비중. 원본 직접 숫자는 reported로 저장했다. 명목·실질 통화 기준은 응답 비중에는 해당하지 않는다.

## 관찰 및 설계
Target versus realized distribution; grouped_barh. 범주 순서와 시리즈 색상, 막대 길이(비율), 직접 레이블, 영점 기준을 보존한다. 수치 축 눈금은 원본처럼 생략하고 색상 범례를 사용한다. 데이터 순서와 값은 CSV, 색·제목·배치·주석은 config로 분리한다.

## 재사용 data_recipe
동일 기간·동일 절감률 분모로 목표 및 실적을 구간화한다. 목표와 실적 각각의 유효 응답자 기준으로 구간 비중을 구한다. 범주 순서를 절감률 구간의 의미 순서로 유지하고 막대를 나란히 표시한다. 11% 이상 구간은 별도로 합산하여 차이를 계산한다.

## 해석과 성립 조건·한계
목표 및 실적 분포는 개별 회사의 목표 달성 여부를 알려주지 않는다. 같은 표본 여부와 무응답 처리 기준을 확인해야 한다. 공개 목표 합계 98.4%, 실적 94.3%로 100%와 다르며 원문에서 잔여 범주 설명을 확인하지 못했다. 정규화하거나 기타 값을 임의 보간하지 않는다. 11% 이상 합계는 33.1+17.4+3.3=53.8%, 29.8+8.3+3.3=41.4%.

## 재사용 제안
Agent 도입의 목표 생산성 개선률과 실제 개선률을 구간별로 비교하고 목표-실적 격차를 진단한다.

## 실행
`pip install -r requirements.txt`; `python chart.py --theme source --output source.png --dpi 200`; neutral도 동일. 기존 Bronze는 변경하지 않고 별도 작업본에서 CSV 및 설정을 교체한다.

## 원본 차이
원본 직접 레이블 10개 보존. 제목 및 범례 배치와 글꼴 근사. 원본 그림 자체의 값 합계 차이는 보존하고 잔여값 미공개로 표시.
