# bcg_banking_revenue_in_play_ex2

출처: https://www.bcg.com/publications/2026/ai-retail-banking-customer-behavior | Exhibit 2 | 게시일 2026-12-03 | 수집일 2026-12-06

## 글 요지 (직접 요약)
AI가 금융상품 비교 및 변경의 비용을 줄인다. BCG는 고객 의사결정에 노출되는 소매은행 수익과 그렇지 않은 수익을 분리해 전망했다. 모든 표시 지역에서 전자의 공개 성장률이 더 높다.

## So what
경쟁에 노출되는 은행 수익은 2025년 6360억 달러에서 2030년 9670억 달러로 성장하는 시나리오이며 연 8.7%로 비노출 수익의 4.5%보다 빠르다.

## 맥락 → 지표 → 판단
경쟁 노출/비노출 매출이나 자동화 가능/불가능 업무량의 기준 및 전망 비교. 관측 단위, 분모, 기간은 data.csv 각 행 참조. 비교 기준은 패널별 동일 측정 정의 및 기간이다. 공개값과 파생 계산은 구분한다.

## 관찰 / 설계
Two-by-four paired column small multiples: region columns, revenue-state rows; common zero and scale; green versus gray; CAGR cards, direct values.

## 공개 데이터
BCG Expand retail banking revenue pools; BCG REBEX Consumer Survey 2026; BCG analysis. 모든 CSV 값은 공개 그림 직접 레이블이며 CAGR도 공개값이다. 미공개 수치는 채우지 않았다.

## Data recipe (재사용 제안)
1. 수익을 고객 결정이 발생하는 집단과 그렇지 않은 집단으로 중복 없이 구분
2. 동일 환율 및 기간의 지역별 기준값과 시나리오 값을 집계
3. 공개 CAGR을 보존하고 지역 합과 전체 차이를 점검
4. 공통 척도 막대와 성장률 카드를 표시

## 메시지 성립 조건 / 반례
2030 모형 시나리오이며 AI 때문에 상실되는 수익이 아니다. 2025년 평균 환율 기준이며 명목/실질 구분과 모형 세부 산식은 미공개. 표시 지역 합과 총량은 일치하며 공개 CAGR은 표시된 끝값의 반올림 때문에 재계산값과 미세하게 다를 수 있다. 본문 일부의 inert 표현과 이미지 대체텍스트가 실제 그림과 불일치하여 직접 확인한 Exhibit 2를 우선했다. 동일 분모·단위·범위를 비교할 때만 메시지가 유효하다. 표본 편향이나 다른 정의에서는 결론이 바뀔 수 있다.

## 사용법
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 또는 neutral. 새 데이터와 CONTEXT/THEME을 별도 작업 폴더에서 수정한다.

## 차이
원본 이미지 직접 확인. 글꼴과 제목 및 설명을 재작성, 원본 회색 경계선 생략, 카드와 막대 간격 근사.
