# The State of Fashion 2027

출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf · 2026-11-30 · PDF printed page 21 (zero-based page 20), left US city store-opening panel · 수집 2026-12-07

## 원문 사실 및 글 요지
패션 브랜드의 미국 점포 확장과 도시별 경제 지표를 비교했다.
상위 인구 도시라도 가격대별 점포 출점 강도가 다르다.
도시별 인구 성장과 소득을 함께 보아 지역별 기회를 구체화한다.

## So what
Dallas와 Houston은 인구 성장 배수가 모두 2.3이지만 럭셔리 점포 출점 강도는 Dallas가 평균 1.5배 초과, Houston은 평균 미만이다.

## 관찰과 판단
Categorical heatmap plus numerical columns; population-size order, fixed class colors, thin row lines; no numeric color scale.

데이터: BEA, Moody’s Analytics, S&P Capital IQ Key Events, Moody’s NewsEdge, company releases and trade press, McKinsey analysis. 약 200개 보고된 출점(방향성 추정), 2023년 1월~2026년 10월.

## 재사용 data_recipe
1. 도시와 제품군별 출점 수 및 인구를 수집한다.
2. 인구 백만 명당 출점률을 산출하고 동일한 도시 집합의 평균과 비교한다.
3. 범주 경계를 고정하고 도시별 인구/소득 지표를 동일 기간으로 결합한다.
4. 인구 순서를 유지하고 범주색과 수치 열을 분리한다.

재사용 제안: Trading 시장별 제품군 거래 강도와 시장 성장·구매력 비교.

## 메시지 성립 조건 / 반례 / 한계
동일 관측 정의, 단위, 분모, 비교 기간 및 범주가 필요하다. 출점율 정확한 값은 미공개이며 색 범주만 공개. 모집단 전수조사가 아니다. 인구 CAGR(2023–26)을 미국 CAGR(2023–25 최신치)로 나눈 값이며 음수는 인구 감소. 소득 명목/실질 기준 및 세부 성장 산식은 확인되지 않음. 인구 성장과 출점의 인과관계는 알 수 없다.

## 사용 방법
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 또는 neutral 테마를 사용. CSV 값 및 config의 THEME/CONTEXT를 교체한다. 기존 Bronze는 직접 수정하지 않는다.

## 원본과 차이
원본 좌측 정량 패널만 재현. 색·글꼴·제목·여백 및 열 너비 근사. 수치 30개와 출점 분류 30개를 보존.
