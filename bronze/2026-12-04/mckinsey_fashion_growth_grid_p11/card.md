# McKinsey — Fashion growth remains modest across major markets

## 원문 요지
2027년 주요 지역의 패션 시장은 낮은 한 자릿수 성장이 예상된다.
미국 럭셔리 전망은 유럽·중국보다 높다.
지역·제품군에 따라 성장 기회의 위치가 다르다.

## So what
2027년 미국 럭셔리의 성장 범위 3~5%는 유럽·중국의 0~2%보다 높다.

## 사실 및 비즈니스 맥락
지역별 제품군 성장률을 비교해 사업 포트폴리오 우선순위를 검토한다. 지표·기간·분모: Year-on-year retail sales growth by geography and segment, %; prior-year retail sales in each geography and segment. 출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf (2026-11-30, PDF printed page 11 (zero-based page 10), fashion and luxury growth grid); 수집 2026-12-04. McKinsey Fashion Growth Forecasts 2027; printed page 11 screenshot.

## 관찰 및 설계
Small multiples / actual versus forecast range. X=period, 패널=panel (원문 순서), Y=성장률 또는 구성비, 색=실적/전망 또는 구성 분류; 막대 높이=입력값(전망 범위는 중앙값), 막대 폭=고정, 직접 수치 레이블, 공통 축 및 영점. 원문의 좌측 정량 패널만 재현. 원문은 열별 제품군·행별 지역을 별도 제목으로 표시, 재현은 각 패널 제목에 결합. 글꼴 및 여백 근사.

## data_recipe
1. 동일 지역·제품군별 전년 대비 명목 성장률을 수집한다.
2. 실적과 전망을 구분하고 전망 하한·상한을 저장한다.
3. 공통 축에서 전망의 중앙값으로 막대 높이를 계산하고 범위 자체를 레이블로 남긴다.

## 해석의 조건·한계
고정 2025 환율 USD 환산 명목 성장률이며 인플레이션 미조정. 예측 구간은 통계적 신뢰구간으로 확인되지 않았다. 세부 모형 미공개. 유럽과 중국 범위가 겹치며 미국 럭셔리 우위도 실적 확정이 아니다.

## 재사용 제안
Trading 제품군×지역별 매출 전망의 범위 및 실적 추세 비교. 동일 분모·단위·관측 정의가 충족되지 않으면 비교 메시지를 변경한다.

## 사용
`python chart.py --theme source --output source.png --dpi 200` 또는 neutral. data.csv와 config.json 교체.
