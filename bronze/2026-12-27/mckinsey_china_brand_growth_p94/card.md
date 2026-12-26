# The State of Fashion 2027 — PDF printed page 94 (zero-based page 93), left market growth treemap

출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf | 게시 2026-11-30 | 수집 2026-12-27

## 원문 사실 요지
중국 시장에서 현지 브랜드의 성장 기여가 집중됐다. 스포츠·아웃도어·주얼리가 서로 다른 경로로 성장했다. 해외 브랜드도 중국 투자와 운영 역량으로 성장할 수 있다.

## So what
중국 태생 상위 10개 브랜드가 중국 패션·액세서리 시장 증가액의 약 47%를 차지했다.

## 의사결정 질문
전체 시장 성장의 어느 부분이 특정 브랜드와 상품군에 집중되는가?

## 데이터와 해석
시장 성장 기여의 집중도와 고성장 브랜드를 동시에 확인. 단위 nominal RMB billion; 기간 2019–2025; Pelliot 2021–2025; 분모 China apparel, footwear and personal accessories retail value growth, nominal RMB; 출처 Euromonitor; brand-level China sales; excludes consumer electronics, multi-brand jewellery retailers and kids sub-lines of listed brands; 표본 시장 집계; 세부 표본 미공개.

## 시각화 관찰
nested treemap; {"area": "growth value", "color": "category", "label": "brand, growth value, growth multiple", "position": "hierarchical fixed topology"}.

## 후보 축과 대안 (재사용 제안, 원본과 구분)
{"growth_value": "절대 기여", "growth_multiple": "상대 성장", "category": "시장 구성", "prior_value": "기준 규모 비교"}. 채택: growth_value, growth_multiple, category. 정확한 순위와 격차가 핵심이면 가로 막대, 음의 기여가 있으면 waterfall, 상대 성장과 규모가 핵심이면 scatter. 원본 재현과 별개.

## Data recipe
1. 동일 통화·기간의 브랜드별 매출 차이를 산출
2. 상위 10개와 나머지의 상호배타적 분류
3. 양수 증가액으로 면적을 계산하고 성장배수를 별도 레이블로 부착

## 성립 조건과 반례
- 각 증가액의 분모·범위 동일
- 음의 기여는 별도 표시; treemap에는 음수 불가
- Pelliot은 2021년 최초 관측으로 동일 기간 배수 비교 불가

## 실행 및 읽는 법
`python chart.py --theme neutral --output neutral.png --dpi 200`
CSV의 각 행이 하나의 도형 또는 막대를 구성한다. render 함수가 행의 수치를 위치와 크기로 변환한다. 기존 Bronze를 수정하지 말고 별도 복사본에서 편집한다.

## 데이터 → 도형 (실행 흐름)
`total = data.value.sum()` = 218.7; `tile`의 `w*h=value/total`. Li-Ning은 18.2/218.7 ≈ 8.32%의 전체 면적. 상위 10개 합 102.2/218.7 ≈ 46.7%. 성장 배수는 면적에 영향을 주지 않는다. 원본 그룹별 행 개수(4,5,1,1)를 유지해야 재사용 가능하다. 축 후보 중 기여액·상품군·배수를 선택해 집중도와 상대 성장률을 분리한다.
