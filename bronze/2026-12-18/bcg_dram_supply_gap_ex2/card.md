# Managing the Memory Shortage in the Age of AI

출처: https://www.bcg.com/publications/2026/dram-memory-chip-shortage-response · Exhibit 2 · 게시 2026-12-14 · 수집 2026-12-18

## 글 요지 (사실)
AI 인프라의 고대역폭 메모리 수요가 기존 DRAM 공급 여력을 압박한다. 공급 증설에도 공급 부족 전망이 이어진다. 구매 협상과 제품 설계 대응이 중요해졌다.

## So what (해석)
공개 전망에서 2026년 3분기 공급 부족은 9.4억 GB로 가장 크며 2027년 말에는 0.8억 GB로 축소된다.

## 맥락과 지표
Gartner 및 BCG 분석; 1Q23–4Q27 분기별 총 DRAM 용량(million GB), 공급-수요 절대 갭. 2026–27 전망 구간.

## 시각 설계 (관찰)
Two-line time series + signed gap labels. X=quarter, Y=volume, 공급 녹색·수요 주황, 상단 양/음 갭 색 구분, 동일 축과 전망 주석.

## Data recipe (재사용 제안)
1. 분기별 수요·공급의 동일 단위 시계열을 수집한다. 2. supply minus demand를 계산한다. 3. 관측과 전망 구간을 구분하고 상단에 갭을 표기한다.

## 성립 조건·반례·한계
수요와 공급의 기준 단위가 같아야 한다. 수요선은 499x323 이미지에서 y=264(0), y=140(15000) 기준으로 판독하고 100 단위 반올림했다. 공급선은 추정 수요에 공개 갭을 더했다. ±300 million GB는 약 2px 및 반올림을 포함한 보수적 판독 범위이며 예측 신뢰구간이 아니다. 원시 값·모형 미공개; 전망을 실적으로 해석하지 않는다.

## 실행
`pip install -r requirements.txt` 후 `python chart.py --theme neutral --output neutral.png --dpi 200`. CSV와 config의 CONTEXT 및 THEME를 교체한다. 원본 이미지와 글꼴은 포함하지 않았다.
