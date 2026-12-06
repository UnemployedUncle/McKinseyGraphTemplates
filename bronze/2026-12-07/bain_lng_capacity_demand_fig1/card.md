# LNG Glut: How to Win When Trading Gets Crowded

출처: https://www.bain.com/insights/lng-glut-how-to-win-when-trading-gets-crowded/ · 2026-11-18 · Figure 1 (Flourish 30749363) · 수집 2026-12-07

## 원문 사실 및 글 요지
Bain은 LNG 공급 프로젝트와 수요 성장 경로를 비교했다.
건설 중인 설비까지 포함한 공급능력이 수요보다 빠르게 증가할 시나리오를 제시했다.
2030~2034년 과잉 공급 시기에는 거래 경쟁이 더 강해질 수 있다.

## So what
Bain은 2030~2034년 확정 설비의 가동률이 75% 미만인 공급 과잉 시나리오를 제시한다. 차트 판독값에서도 수요보다 건설 완료 기준 공급능력이 크다.

## 관찰과 판단
Stacked columns (operating/construction/planned) plus black demand line with dots, common zero baseline, shaded forecast interval.

데이터: GIIGNL, Bain Intersect, Bain analysis; original Flourish 30749363 desktop thumbnail. All 44 values digitized, no exact labels.

## 재사용 data_recipe
1. 연도별 운영 설비, 건설 중, 계획 미확정 용량을 상호 배타적으로 정의한다.
2. 수요 전망을 같은 단위로 맞춘다.
3. 각 구성 설비를 누적하고 동일 척도로 수요선을 그린다.
4. 공급 과잉 기준은 확정 용량 대비 수요로 계산하고 추정 오차와 가정을 표시한다.

재사용 제안: Trading 제품군별 공급·수요 시나리오와 공급 과잉 구간 판단.

## 메시지 성립 조건 / 반례 / 한계
동일 관측 정의, 단위, 분모, 비교 기간 및 범주가 필요하다. 1000×558 이미지에서 y=524가 영점, 200단위 약 66픽셀. 5 Mtpa 단위 반올림, 단일 경계 ±10 Mtpa, 두 경계 차 ±15 Mtpa의 보수적 판독 오차. 0은 시각적 부재. 구간 경계에서는 오차가 75%를 가로지를 수 있다. 원문 밴드를 유지했고 자체 임계값 산정은 아님. 실제 미래 공급/가동률과 모델 상세는 미확정.

## 사용 방법
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 또는 neutral 테마를 사용. CSV 값 및 config의 THEME/CONTEXT를 교체한다. 기존 Bronze는 직접 수정하지 않는다.

## 원본과 차이
원본 실제 정량 도형 판독. 수치는 5 Mtpa 단위 추정으로 정확한 원문값 미확보. 색·글꼴·밴드 레이블·여백 근사.
