# BCG | Exhibit 5

공식 출처: [How AI and Automation Could Reshape Global Manufacturing](https://www.bcg.com/publications/2026/ai-automation-reshape-manufacturing) · 게시일 2026-11-23 · 수집일 2026-11-29 · 관측 기간 2025 MVA and employment baseline; hypothetical productivity scenarios

## 글 요지 (직접 요약)
1. BCG는 기존 세계 제조 부가가치를 생산성 조건에 따라 재배치하는 모형을 제시한다.
2. 서유럽에서 생산성 개선이 없을 때보다 개선 시나리오의 제조 관련 고용 규모가 크다.
3. 가장 낙관적인 경우 간접적 경제 효과까지 더하면 고용이 기준 수준과 비슷하거나 높을 수 있다.

## So what
**자동화가 생산 단위당 노동을 줄여도 생산 이전 방지 및 경쟁력 회복을 통해 고용 손실을 일부 상쇄할 수 있으므로 직접 절감과 사업 규모 효과를 구분해야 한다.**

## 비즈니스 맥락 → 데이터 → 판단
서유럽의 제조 경쟁력 약화에 따른 생산 이전과 자동화에 따른 노동집약도 변화가 고용에 미치는 영향을 함께 모델링한다.
지표·단위: million jobs; net relocation separately USD billion, 2025 real MVA. 데이터 출처/표본: BCG Manufacturing Competitiveness Advisor Tool; BCG Institute analysis (54 countries, 47 industries; model details not fully public). 기간: 2025 MVA and employment baseline; hypothetical productivity scenarios. 원문 사실은 CSV의 reported 값과 config의 명시적 공개 주석으로, 해석은 위 So what으로 구분한다. 인사이트 유형: Scenario decomposition / counterfactual bridge.

## 원본 관찰 및 인코딩
- x: baseline, sequential scenario bridge and total categories
- y: million jobs, zero baseline, no numeric ticks
- color: muted totals, green gains, orange losses, pale scenario panels
- size: height = total or change; positive/negative gross components around previous total
- order: baseline → no gain → medium → radical → economy-wide effect
- labels: reported direct/indirect components, gross/net changes, subtotal and range
- annotations: scenario delta brackets and net relocation MVA badges (separate USD bn unit)

## Data recipe (재사용 제안)
1. 같은 기준 시점의 직접·간접 고용 또는 FTE를 합산한다.
2. 대안별로 생산량 변화에 따른 보호·창출 효과와 생산성 변화에 따른 감소 효과를 별도 계산한다.
3. 시나리오 간 증분을 signed change 또는 gross_change로 기록한다.
4. 독립 공개 총량은 total 행에서 기준을 재설정한다. 반올림 차이는 감추지 않는다.
5. 불확실한 추가 효과는 range_change와 range_total로 표현하며 통계 신뢰구간과 구별한다.
6. 별도 단위의 사업 규모 지표와 공개 비교 주석은 CONTEXT에 기록한다.

## 메시지 성립 조건·반례·한계
- 2025년 세계 MVA를 고정하는 재배치 모형이며 미래 특정 시점의 예측이 아니다.
- 기술·물류·노동시장 가정이 달라지면 결과도 달라진다.
- 중간 생산성 2.5배, 급진적 5배 시나리오다.
- 27.6과 34.9의 공개 총량은 표시된 변화 합계와 0.1m씩 차이가 난다.
- +13–18m은 원문 표시 범위이며 공개 끝값 27.6→40–45의 산술 차이 12.4–17.4m과 다르다. 원문 레이블을 보존하며 원인 미확인.
- 경제 전체 추가 효과 0–5m은 가정 범위이지 신뢰구간이 아니다. 제조 고용과 경제 전체 고용을 혼동하지 않는다.
- 모형의 상세 계수·재배치 알고리즘·가중치 미공개. 관련 1,000명 임원 조사는 별도 근거이며 모형 고용 수치의 표본 수는 아니다.

## 적용 예시
AI Agent 도입으로 절약되는 FTE와 신규 업무량·사업 성장으로 필요한 FTE를 분리한 시나리오 브리지로 응용한다. 실제 예시 데이터는 포함하지 않았다.

## 실행
```bash
pip install -r requirements.txt
python chart.py --data data.csv --config config.json --theme source --output source.png --dpi 200
python chart.py --data data.csv --config config.json --theme neutral --output neutral.png --dpi 200
```

## 자체 검증
4.57/5. 공식 499×353 정적 도형과 비교했다. 최종 범위의 상단을 반투명 구간으로 표현해 불확실성을 명시했다. 레이블·괄호·하단 배지 스타일 및 글꼴 차이가 남아 있다. 1차 MVA 주석 겹침을 2차에서 수정했다. 코드 실행과 원본 자체 비교는 사용자 검수 승인이 아니다.
