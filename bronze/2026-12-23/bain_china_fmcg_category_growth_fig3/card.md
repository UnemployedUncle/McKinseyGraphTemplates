# China Shopper Report 2026, Vol. 2 — Figure 3, printed page 6 (zero-based page 7)

출처: https://www.bain.cn/pdfs/202612090837248635.pdf | 게시일 2026-12-10 | 수집일 2026-12-23

## 글 요지
중국 도시 FMCG 시장의 금액 성장이 정체됐다. 판매량 증가가 가격 하락으로 대부분 상쇄됐다. 품목군별로 성장 방향이 엇갈린다.

## So what
2026년 3분기 누적 전체 FMCG 성장률은 0.1%이나 포장식품은 +2.1%, 음료는 −2.2%로 차이가 크다.

## 데이터와 표현
관찰 단위: Comparable prior-period urban FMCG spending by sector. 단위: percent YoY market value growth. 기간: 2021–22 through YTD Q3 2026. 출처: Worldpanel by Numerator; Bain analysis. 2026 personal care toothbrush weight adjustment.

X=전체 및 품목군, Y=금액 성장률%; 동일 0축에 양·음 막대, 기간별 회색 계열과 최신 적색; Food/Non-food 그룹, 값 직접 레이블; 전체와 부문 분리.

## 재사용 data_recipe
상품군별 비교 기간 매출액을 동일한 통화·범위로 집계한다. 현재/전기-1로 성장률을 계산한다. YTD는 전년 동기와 비교한다. 전체 성장률은 전체 금액에서 산출한다.

## 성립 조건 및 한계
YTD와 연간 기간을 구별한다. 성장률을 단순 합산하면 안 된다. 2026년 개인용품 칫솔 가중치 조정으로 과거 비교 제한. 표본수·미시 가중치 미공개.

## 적용 제안
Trading 상품군별 매출 증가율, 전체와 세부 그룹의 상반된 움직임 진단.

## 실행
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 또는 neutral. CSV 전체 그리드와 CONTEXT의 categories/series 및 제목·축을 함께 수정한다.
