# The State of Fashion 2027 — PDF printed page 13 (zero-based page 12), middle margin initiatives panel

출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf | 게시 2026-11-30 | 수집 2026-12-22

요지: 패션 경영진은 가격 인상만으로 마진 압력을 상쇄하기 어렵다고 본다. 재고·상품 구성 개선이 상위 대응책이다. AI 투자 우선순위의 증가도 두드러진다.

**So what:** AI·디지털 투자 우선순위 응답률은 35%로 재고(45%)보다 낮지만 전년 조사 대비 증가폭은 +17%p로 표시된 항목 중 가장 크다.

비즈니스 맥락 및 지표: 2026–2027 survey editions; 분모 Executive survey respondents (per edition); 단위 percent, percentage_point. 값별 provenance는 CSV에 기록.

설계 관찰: 순위와 항목, 동일 크기 회색 원 안의 응답률, 오른쪽 증감값을 분리한 표형 차트. 원 크기는 수치 인코딩이 아니다. 정렬은 2027 응답률 내림차순.

데이터 출처: Source: BoF–McKinsey State of Fashion Executive Survey 2026 and 2027

재사용 data_recipe: 조사 차수와 응답자 ID, 선택 항목을 확보하고 차수별 적격 응답자 대비 선택 비율을 계산한다. 최신 비율 기준 정렬 후 이전 비율과의 차이를 %p로 계산한다.

메시지 성립 조건·한계: 응답은 복수 선택 가능; 표시 항목 합계는 100%일 필요 없음. 표본 수·가중치 미확인. 의향은 실제 투자나 효과가 아니다.

재사용 제안: Agent 기능별 현업 우선순위와 이전 조사 대비 변화 비교.

실행: `python chart.py --theme neutral --output neutral.png --dpi 200` (묶음 복사 후 data.csv와 config.json 수정).
