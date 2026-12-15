# DRAM demand mix by end market

## 원문 사실 (요지 3문장)
AI 인프라 수요가 DRAM 시장 구성을 변화시킨다. 스마트폰 비중은 감소하는 반면 서버 등 데이터 처리 비중이 높아진다. 생산능력 배분과 구매 전략에 영향을 준다.

## So what
데이터 처리용 DRAM 비중은 2024년 44%에서 2030년 59%로 증가할 전망이다.

## 맥락·지표·판단
2024–2030 (2026 onward forecast); total DRAM consumption by year. Gartner; BCG analysis. 비중 감소가 절대 수요 감소를 의미하지 않는다. 원문은 반올림 합계 차이를 명시한다. 2026–2030 전망, 원시량과 예측 모형 세부 미공개.

## 관찰: 설계
100% 누적 세로 막대, 용도별 색과 내부 숫자, 우측 그룹 변화량. 높이만 정규화하고 레이블 공개값을 유지.

## 재사용 제안 / data_recipe
연도별 용도별 DRAM 소비량을 동일 단위로 합산한다. 용도별 수량을 총량으로 나누고 구성비를 구한다. 그룹별 시작·종료 비중 차이를 계산한다. Trading 수요의 용도별 믹스 분석에 재사용한다.

## 성립 조건·반례
비중 감소가 절대 수요 감소를 의미하지 않는다. 원문은 반올림 합계 차이를 명시한다. 2026–2030 전망, 원시량과 예측 모형 세부 미공개.

## 실행
`python chart.py --theme source --output source.png --dpi 200` (neutral도 동일). CSV와 CONTEXT/THEME를 함께 갱신한다. 원문: https://www.bcg.com/publications/2026/dram-memory-chip-shortage-response — Exhibit 1, 2026-12-14.
