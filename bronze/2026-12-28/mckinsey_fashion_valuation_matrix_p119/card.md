# 사업 성과와 밸류에이션의 불일치
원문 사실: 2023~2026년 패션 세그먼트별 TSR와 운영 지표를 비교한다. 매출이 성장해도 일부 세그먼트의 수익률과 밸류에이션은 감소했다. TSR은 세그먼트 내부 시가총액 가중이며 2026년은 10월 시점 LTM이다.
## 판단
**So what:** 매출 성장만으로 투자 우선순위를 판단하지 말고 수익성 및 밸류에이션 격차를 함께 검토한다.
코드화 선정: 부호 막대의 축 절단, 서로 다른 단위의 셀 색상과 정렬을 수작업으로 유지하기 어렵다. 매출 성장과 TSR의 불일치를 행 단위로 읽는다. CSV 수정 시 막대·색상·순위·주석을 재계산한다.
후보 축: TSR(주주 성과), 매출 CAGR(외형), EBITA/ROIC(수익성·자본 효율), multiple(시장 평가). 채택: 결과/운영/평가의 3개 분석 축, 세부 6개 지표. 단순 막대는 결과만 볼 때, 산점도는 단일 관계 탐색에 적합. 원본은 복합 매트릭스이다.
| Input | Transform | Geometry | Interpretation |
|---|---|---|---|
| Sportswear TSR -37 | signed length -37 | left gray bar | shareholder loss |
| Value to premium TSR 67 | compress 18 units above break | right green bar + break | high return; read label, not length |
| Sportswear CAGR 2.8 | positive below threshold 3 | light green cell | sales grew |
| Sportswear EBITA -0.1 | negative, near zero | light gray cell | margin slipped |
| Sportswear multiple -7.7 / -3.6 | no scale merge | main / small text | valuation weakened |
`sort_values` orders rows by TSR, `display` compresses only values above break, `cell_color` applies metric-specific bands, `Rectangle` maps fixed cells, `text` keeps true units. Color thresholds and exact break geometry are display approximations, not published rules. The chart does not establish causality or decompose TSR arithmetically. Data source: McKinsey analysis; sample and exact weights not published. Reuse: replace same fields and thresholds in config; verify comparable periods and common definitions. Run `python chart.py --theme neutral --output neutral.png --dpi 200`.
