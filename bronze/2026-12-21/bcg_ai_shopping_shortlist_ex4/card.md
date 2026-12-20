# How AI Is Reshaping the Consumer Purchase Journey — Exhibit 4

출처: https://www.bcg.com/publications/2026/how-consumers-use-ai-to-shop-and-buy (게시 2026-12-10, 수집 2026-12-21)

## 글 요지
AI를 활용한 구매 과정에서 브랜드 탐색이 확대된다. 가격 대비 가치 인식에도 이용자와 비이용자 차이가 있다. 두 차이는 상품군에 따라 다르다.

## So what
AI 쇼핑 이용자 중 더 많은 브랜드를 검토했다는 응답은 모든 표시 상품군에서 57~67%다.

## 분석 및 설계
브랜드 탐색과 가격 가치 인식을 한 화면에서 비교한다. 기간: 2026 survey, most recent purchase; 단위: percent (left); percentage points (right); 분모: left: AI shoppers in category; right: separate AI user/nonuser group response rates. 유형: dot_bar. 왼쪽 공통 0–100 축 위 두 점, 오른쪽 0 기준 막대, 동일 상품군 행 정렬. 두 패널 단위 분리.

## 데이터 근거
BCG Center for Customer Insight 2026 survey, n=13,189 in 12 markets; category bases 675–1,785; subgroup weights not disclosed. CSV의 비어 있는 변화량은 해당 없음이며 공개값만 입력했다.

## Data recipe
상품군별 동일 응답 정의로 더 많은/적은 브랜드 검토율을 산출한다. AI 이용자와 비이용자의 가격 가치 긍정응답률을 별도 산출하고 차이를 %p로 계산한다. 가격 격차 기준으로 정렬한다.

## 성립 조건과 한계
그룹별 분모와 설문 문항이 비교 가능해야 한다. 이용자 선택 편향으로 인해 가격 인식 격차를 AI의 인과 효과로 볼 수 없다. 동일 브랜드 수 응답은 원본에서 별도 표시하지 않는다. 499×370 원본 기준; 글꼴, 색상 및 여백 근사. 세부 범례/각주 축약.

## 재사용
별도 폴더에 복사해 data.csv 및 config.json의 THEME/CONTEXT를 수정한 뒤 `python chart.py --theme neutral --output neutral.png --dpi 200`을 실행한다.
