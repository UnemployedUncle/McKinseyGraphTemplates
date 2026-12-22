# The State of Fashion 2027 — PDF printed page 74 (zero-based page 73), left business registrations line panel

출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf | 게시일 2026-11-30 | 수집일 2026-12-23

## 글 요지
여러 시장에서 신규 사업 설립이 확대됐다. 온라인 판매와 AI 도구가 진입 장벽을 낮추는 흐름을 다룬다. 국가별 설립 관련 지표는 법적 정의가 서로 다르다.

## So what
2019년을 100으로 놓으면 2025년 미국은 약 162, 브라질은 약 150으로 상승했으며 영국은 약 120으로 상대적으로 낮다.

## 데이터와 표현
관찰 단위: Each country’s own 2019 registration/application count. 단위: index (2019=100). 기간: 2019–2025. 출처: US Census Bureau Business Formation Statistics, Federal Reserve Bank of Richmond, INSEE, Companies House, Receita Federal / Sebrae, Teikoku Databank, EUIPO; McKinsey analysis. Different legal events by country.

X=연도, Y=2019년 기준 지수; 국가별 색상과 선 끝 직접 레이블; 원본 축 90~170, 연간 순서; 정량 선 패널만 재현.

## 재사용 data_recipe
국가별 연도별 건수를 같은 정의로 집계하고 해당 국가 2019년 건수로 나눈 뒤 100을 곱한다. 정의 변경·누락을 점검한다. 국가별 마지막 시점의 값에 이름을 직접 붙인다.

## 성립 조건 및 한계
각 국가 내부의 정의가 기간 동안 일관되어야 한다. 미국은 사업 신청, 프랑스는 개인사업자 포함 기업 등록, 영국은 법인 설립, 브라질·일본은 회사 등록이므로 동일한 창업률이나 절대 시장 규모 비교가 아니다. 2019년 외 값은 도형 판독 근사로 ±2 index points; 정확한 원시값·표본 미공개.

## 적용 제안
상품군별 거래건수 또는 Agent 실행량의 기준연도 대비 상대 추세.

## 실행
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 또는 neutral. CSV 전체 그리드와 CONTEXT의 categories/series 및 제목·축을 함께 수정한다.
