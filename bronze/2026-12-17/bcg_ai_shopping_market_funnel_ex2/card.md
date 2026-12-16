# How AI Is Reshaping the Consumer Purchase Journey — Exhibit 2

출처: https://www.bcg.com/publications/2026/how-consumers-use-ai-to-shop-and-buy | 게시 2026-12-10 | 수집 2026-12-17

## 원문 사실 요지
AI 이용이 구매 과정으로 확산되고 있다. 조사된 개발도상 시장에서 각 이용 단계의 응답률이 높다. 추천 수용은 최초 이용 및 반복 이용과 구분된다.

## So what
개발도상 시장의 AI 추천 구매 비율 26%는 선진 시장 9%보다 높고 최초 이용과 반복 이용도 높다.

## 분석 및 표현 관찰
시장별 AI 도입 단계 격차 분석 → percent, 2026 survey; past year, all respondents by market group → 개발도상 시장의 AI 추천 구매 비율 26%는 선진 시장 9%보다 높고 최초 이용과 반복 이용도 높다.
인사이트: Stagewise funnel comparison. 행=구매 단계, 패널=시장 유형, 막대 길이=전체 응답자 대비 비율, 색 동일, 단계 사이 조건부 비율을 화살표 주석으로 표시.

## 데이터 출처 및 계산
BCG Center for Customer Insight 2026 survey, n=13,189. 설문 응답이며 종단 추적이 아니다. 시장별 표본 크기와 국가 구성 차이가 있다. 조건부 비율은 표시 수치의 반올림 영향. 인과 추정 불가. 값별 출처는 data.csv 참조.

## 재사용 제안
업무별 적격 사용자 대비 최초 이용, 반복 이용, 수용률을 시장 또는 조직별 비교.
1. 동일 시장의 적격 응답자 집계 → 각 단계 인원 / 전체 응답자 계산 → 포함관계 검증 후 연속 단계 비율 계산 → 동일 척도 패널 비교.
2. 분모·기간·통화와 표본 포함 기준을 통일한다.
3. config.json의 CONTEXT 제목·열 매핑·범례·주석과 THEME를 변경하고 검증한다.

## 반례·한계
설문 응답이며 종단 추적이 아니다. 시장별 표본 크기와 국가 구성 차이가 있다. 조건부 비율은 표시 수치의 반올림 영향. 인과 추정 불가. 원본 499×295 이미지 확인; 상세 설문 각주·아이콘·타이포그래피 근사. 패널별 조건부 비율은 공개값에서 계산.

## 사용
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 및 neutral 반복. 별도 작업 폴더에서 수정한다.
