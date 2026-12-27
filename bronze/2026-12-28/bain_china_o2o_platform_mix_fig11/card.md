# O2O 시장 규모와 플랫폼 구성
원문 사실: 중국 도시 FMCG의 가정 내 O2O 시장을 3개 연도로 비교한다. 자체 앱은 2026년 38%로 aggregator 36%를 앞섰다. 시장 전체는 공개 기준 전년비 21% 성장했다.
## 판단
**So what:** 시장 성장과 동시에 플랫폼별 절대 규모 및 점유율의 변화가 어디에서 일어났는지 확인한다.
선정: 매년 총액×비중→각 구간 높이·누적 바닥·최신 구간 중앙의 표 정렬을 직접 수정하기 어렵다. 점유율 하락이 절대 매출 감소를 의미하는지 구별한다. CSV 총액·구성비·성장률을 바꾸면 구간과 표가 재계산된다. 후보 축: 연도(추세), 시장 총액(규모), 플랫폼 점유율(구성), 성장률(속도), 플레이어(경쟁). 채택: 시간/규모/구성, 성장률·플레이어는 표 주석. 순위만 필요한 경우 가로 막대; 전년 증감 기여도만 필요하면 waterfall. 원본 구조 유지.
| Input | Transform | Geometry | Interpretation |
|---|---|---|---|
| 2026 total 48 | sum of segment heights | overall bar | market size |
| other 3% | 48×.03=1.44 | bottom height | small share |
| self-run 38% | 48×.38=18.24 | bottom 1.44, center 10.56 | largest segment |
| warehouse 23% | 11.04 | bottom 19.68 | growing |
| aggregator 36% | 17.28 | bottom 30.72 | share below self-run |
`pivot` aligns platforms and years; `multiply` converts shares into amounts; `bottom` accumulates; `bar` draws segments; latest midpoint locates aligned labels. Growth labels are reported, not computed from rounded totals: 39→48 implies 23.1%, source 21%. Source growth is preserved; set growth_mode=derived for new datasets (and update titles/players). Total 2024/25 both 39, source reports +2%. No unrounded amounts or weights disclosed. Source Worldpanel by Numerator and Bain. `python chart.py --theme neutral --output neutral.png --dpi 200`.
