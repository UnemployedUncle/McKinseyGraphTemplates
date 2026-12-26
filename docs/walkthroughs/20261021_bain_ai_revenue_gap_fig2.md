# 워터폴 그래프: 누적 기여도를 보여주는 방법 (v1.1)

2026-12-27 · 원본 Bronze의 보충 학습 자료. 기존 코드, 데이터, 검증 결과 및 manifest는 변경하지 않는다.

- [원본 템플릿](../../bronze/2026-10-21/bain_ai_revenue_gap_fig2/)
- [chart.py](../../bronze/2026-10-21/bain_ai_revenue_gap_fig2/chart.py) · [data.csv](../../bronze/2026-10-21/bain_ai_revenue_gap_fig2/data.csv) · [config.json](../../bronze/2026-10-21/bain_ai_revenue_gap_fig2/config.json)
- [Bain Figure 2 원문](https://www.bain.com/insights/new-innovation-is-required-to-fund-ais-6-trillion-buildout-technology-report-2026/)

## 1. 왜 워터폴인가?

일반 막대그래프는 항목의 크기를 비교한다. 워터폴은 각 요소가 순차적으로 얼마나 기여하고, 그 결과 목표(또는 최종값)에 어떻게 도달하는지 보여준다. 이 사례에서는 기존 소비자·기업 AI 시장에서 시작해 신규 수익원을 더하면서 연간 6조 달러라는 가정상 필요 매출을 채우는 모습을 보여준다.

6조 달러는 2031년 연간 인프라 투자 1.5조 달러와 투자액/매출 비율 25% 가정에서 계산한 필요 매출이다. 소비자(0.2–0.4)와 기업(1.0–1.4)의 보고된 범위 중 상단(0.4, 1.4)을 사용한 예시이며, 나머지 4.2조 달러는 필요한 혁신 수익원의 차이다. 신규 제품 2.7조 달러는 이 템플릿이 나머지 항목을 제외하고 역산한 잔여분이지 Bain이 직접 제시한 매출 전망치가 아니다. 잠재 기회가 곧 확정 매출이라는 뜻도 아니다.

## 2. 데이터 → 코드 → 막대

`main()`은 `pd.read_csv()`로 CSV를 DataFrame으로 읽고, JSON에서 스타일과 순서를 가져온다. `render()`가 `chart_type = "waterfall_gap"`을 확인하면 `_waterfall_gap()`으로 분기한다. 다음은 해당 함수의 누적 그리기 부분만 추린 것이다. 색상과 라벨 옵션은 생략했다.

```python
xs = theme["bar_positions"]
group_order = context["group_order"]
lows = {}
total = 0.0
for i, group in enumerate(group_order):
    group_rows = data[data["category"] == group]
    lows[group] = total
    for _, row in group_rows.iterrows():
        val = float(row["value"])
        ax.bar(xs[i], val, bottom=total)
        total += val
```

| 코드 | 역할 |
|---|---|
| `xs = theme["bar_positions"]` | 각 그룹의 x 좌표: 0.39, 1.39, 2.39 |
| `group_order = context["group_order"]` | Consumer → Enterprise → Innovation 순서 |
| `lows = {}` | 그룹별 시작 높이를 기록할 딕셔너리 |
| `total = 0.0` | 현재까지의 누적값을 0으로 초기화 |
| `enumerate(group_order)` | 0, 1, 2라는 번호와 그룹명을 함께 꺼냄 |
| `data[data["category"] == group]` | 현재 그룹에 해당하는 CSV 행만 필터링 |
| `lows[group] = total` | 현재 그룹의 시작 높이를 저장하여 이후 주석 위치 계산에 활용 |
| `group_rows.iterrows()` | 행 인덱스와 행 데이터 반환. `_`는 여기서 사용하지 않는 인덱스 |
| `float(row["value"])` | 수치 열을 실수로 읽음 |
| `ax.bar(xs[i], val, bottom=total)` | 가로 위치, 막대의 높이, 막대의 시작 높이 지정 |
| `total += val` | 현재 값을 누적하여 다음 막대 시작점으로 사용 |

중요한 점: `total`은 바깥 반복 전에 한 번만 초기화한다. 그룹이 바뀔 때 초기화하면 워터폴이 아니라 0에서 시작하는 일반 막대/누적 막대가 된다.

## 3. 실제 CSV 6개 행을 끝까지 추적하기

단위: 2031년 연간 USD trillion. 숫자는 원본 템플릿의 상단 가정 및 역산값이다.

| 순서 | 그룹 | 시리즈 | i | x | 시작값(bottom) | 높이(val) | 끝값(total) |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | Consumer | Subscriptions & ads | 0 | 0.39 | 0.0 | 0.4 | 0.4 |
| 2 | Enterprise | Enterprise productivity | 1 | 1.39 | 0.4 | 1.4 | 1.8 |
| 3 | Innovation | Search & ad growth | 2 | 2.39 | 1.8 | 0.2 | 2.0 |
| 4 | Innovation | Autonomous everything | 2 | 2.39 | 2.0 | 0.4 | 2.4 |
| 5 | Innovation | Physical AI | 2 | 2.39 | 2.4 | 0.9 | 3.3 |
| 6 | Innovation | New product development (residual) | 2 | 2.39 | 3.3 | 2.7 | 6.0 |

위 표의 시작값은 바로 직전 행의 끝값이다. 따라서 Consumer는 0~0.4, Enterprise는 0.4~1.8, Innovation은 1.8~6.0에 걸쳐 나타난다. Innovation 네 행은 같은 x 좌표를 공유하므로 하나의 막대 안에서 세부 기여도가 쌓인다.

`reference_lines`의 1.5 및 6.0은 별도의 기준선이다. 실제 막대 누적 계산에는 포함되지 않는다. 특히 투자액과 매출액을 같은 합계에 더하지 않는다. `fig.savefig()`가 최종 그래프를 이미지로 저장한다.

## 4. 재사용: 실무에서 언제 쓰는가?

- 매출 브리지: 전년 매출 → 가격 효과 → 수량 효과 → 제품 구성 효과 → 올해 매출
- 이익 브리지: 기준 영업이익 → 매출 효과 → 원가 증가 → 효율 개선 → 최종 영업이익
- 목표액 분석: 현재 실적 → 이미 확보된 기여 → 추가 필요 기여 → 목표

전제: 모든 변화량의 단위, 기간, 대상, 기준점이 같아야 한다. 항목 간 중복을 제거해야 한다. 단순한 항목별 크기 비교라면 일반 막대그래프가 더 명확하고, 불확실성의 비교가 목적이라면 범위나 시나리오별 차트를 고려한다.

### 독립적인 최소 예제: 양수·음수 브리지

다음은 재사용 원리를 설명하기 위한 가상의 이익 변화 예제이며 원본 코드의 변경이나 새 실행 검증 결과가 아니다.

```python
import matplotlib.pyplot as plt

labels = ["Base", "Sales effect", "Cost increase", "Efficiency", "Final"]
base = 100
changes = [30, -20, 10]
total = base

fig, ax = plt.subplots()
ax.bar(0, base, color="gray")
for i, delta in enumerate(changes, start=1):
    next_total = total + delta
    # 음수 변화는 직전 누적값에서 아래로 내려간다.
    bottom = min(total, next_total)
    height = abs(delta)
    color = "steelblue" if delta >= 0 else "indianred"
    ax.bar(i, height, bottom=bottom, color=color)
    total = next_total
# 최종 합계 막대는 다시 0에서 시작한다.
ax.bar(len(labels) - 1, total, color="gray")
ax.set_xticks(range(len(labels)), labels)
assert total == 120
fig.tight_layout()
plt.show()
```

예시: 100 → 130 → 110 → 120. 비용 증가 -20은 110~130 구간에 그려지고, 최종 합계는 0~120이다. 이때 Original Figure 2의 데이터는 모두 양수이며, 기존 템플릿의 레이블/축 설정은 음수까지 자동 처리하는 범용 브리지라고 가정하지 않는다. 비용 묶음의 변화량을 이익에 대한 영향으로 부호 변환한다.

## 5. 실행 및 수정 체크리스트

원본 폴더에서 `python chart.py --theme neutral --output /absolute/path/output.png`로 렌더링한다. 수정은 원본 Bronze를 덮어쓰지 않고 별도 작업 폴더에서 수행한다. 데이터와 설정을 함께 수정한 뒤 새 버전으로 적재한다.

- [ ] CSV의 그룹 이름과 config의 group_order가 대응하는가?
- [ ] 합계 및 잔여분을 독립적으로 계산하면 차트의 끝점과 일치하는가?
- [ ] 각 항목은 같은 단위, 기간, 기준점이며 중복되지 않는가?
- [ ] 값 변경에 따라 축 범위, 기준선, 그룹색, 위치, 문구(특히 4.2T 같은 고정 레이블)도 함께 변경했는가?
- [ ] 음수가 있으면 시작점·끝점과 색상 및 레이블이 정확하며 총계 막대가 0에서 시작하는가?
- [ ] 추정 범위와 역산값을 실제 관측값처럼 표현하지 않았는가?
- [ ] 사용 목적과 원본 비교 여부를 별도로 기록했는가?

**한 줄 기억:** 워터폴은 각 항목을 이전 누적값에서 시작하게 하여 목표 또는 최종값까지의 기여 구조를 보여준다.
