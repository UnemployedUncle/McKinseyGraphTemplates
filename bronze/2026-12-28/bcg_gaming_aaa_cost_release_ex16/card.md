# 출시량과 타이틀당 투자 규모
원문 사실: AAA 제작비는 장기 증가했고 출시량은 정체되었다. 2026년 GTA VI 포함 여부가 평균 개발비를 크게 바꾼다. BCG는 개발비 공개자료가 없으면 추정치를 이용한다.
## 판단
**So what:** 출시량 확대만이 아니라 타이틀당 투자 위험과 대형 이상치 민감도를 점검한다.
선정: 두 축·세대 영역·말단 시나리오 분기를 데이터 수정마다 다시 배치하기 어렵다. 단일 평균은 출시 규모와 비용 및 대형 타이틀 민감도를 숨긴다. 연도와 값, 시나리오만 바꾸면 좌표와 주석이 바뀐다. 후보 축: 시간(경로), 출시 수(규모), 예산(단위 투자), 대형 타이틀 포함 여부(민감도). 채택: 시간/출시량/비용; 말단 시나리오는 비용 계열 주석. 두 축의 시각적 기울기는 단위가 달라 직접 비교하지 않는다. 정확한 상관 판단에는 산점도, 투자 총액은 건수×평균과 모집단 검증이 필요하다.
| Input | Transform | Geometry | Interpretation |
|---|---|---|---|
| 2026 releases 29 | left scale | green point | release volume |
| 2026 budget 170 | right scale | purple point | excludes GTA VI |
| 2026 scenario 233 | alternate final value | dashed branch from prior year | inclusion sensitivity +63m |
| 2009–2025 | marker x by year | connected lines | trend, approximate values flagged |
`ax.twinx()` separates units; `axvspan` lays out generations from config; `plot` maps values to markers; scenario branch is dashed and uses prior observed point. Estimate markers: ±2 counts and ±5m based on chart pixels (roughly 4px/2 counts and 2.7px/5m); some points overlap, no raw series. Dates and generation boundaries approximate source. Source: company filings, press releases and BCG AAA database; curated 140 releases, excludes free-to-play. Reuse by editing CSV and year ranges; leave scenario blank if none. Do not infer causation or compare slopes visually. Run `python chart.py --theme source --output source.png --dpi 200`.
