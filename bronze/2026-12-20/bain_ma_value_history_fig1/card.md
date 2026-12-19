# bain_ma_value_history_fig1

## 글 요지
전략적 거래, 금융 투자자 거래와 벤처 자본 거래를 장기 시계열로 비교한다. 2026년에는 벤처 자본 거래액 증가율이 크게 나타났다. 연말 전체 전망은 별도 회색 구간이다.

## So what
2026년 전체 M&A 발표액 전망은 5.6조 달러이며 11월 15일까지 전년 동기보다 16% 증가했다.

## 비즈니스 질문과 시각 설계
원본 관찰: x=연도, y=거래액, 세 종류 누적 막대와 2026 회색 전망, 총액 직접 표기, 오른쪽 YTD 변화 콜아웃. 재사용: 거래 유형별 장기 추세 및 전망.

## 공개 데이터와 기준
USD trillions | 2007–2026E. Source: Dealogic / Bain. Segment values estimated from thumbnail; 2026E includes year-end estimate.

## data_recipe
1. 연도별 동일 범주의 발표 거래액 집계
2. 거래 유형별 금액을 분해하고 전체 합계와 대조
3. 현재 연도 관측값과 전망 잔여분을 분리
4. 별도 YTD 성장률은 같은 날짜 범위에서 산출

## 성립 조건과 한계
세부 구간은 1000x551 썸네일의 경계를 육안 판독해 공개 총액에 비례 배분한 추정값이다. ±0.12조 USD는 보수적 판독 범위이지 신뢰구간 아님. 2026E 총액과 YTD 성장률의 기간은 다르다. 거래 건수 탭은 재현하지 않음.

## 사용 방법
`python chart.py --theme source --output source.png --dpi 200` 또는 neutral. CSV와 config를 별도 작업 폴더에서 수정한다.

## 출처
https://www.bain.com/insights/looking-back-m-and-a-report-2027/
2026-12-14; Figure 1, deal value view
