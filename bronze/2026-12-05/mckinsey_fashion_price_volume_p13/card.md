# The State of Fashion 2027 · PDF printed page 13 (zero-based page 12), left sales volume and price panel

출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf
게시일 2026-11-30; 수집일 2026-12-05; 확인 위치 PDF page index 12 screenshot.

## 글 요지 (직접 요약)
패션 경영진은 성장과 비용 압력을 동시에 고려한다. 가격 인상 여력이 제한되면서 재고와 상품 구성 개선이 중요해졌다. 원본 좌측 패널은 물량 및 가격 기대 분포를 전년 대비 변화와 연결한다.

## So what
2027년 매출 물량 증가 기대는 68%, 가격 인상 기대는 66%이며, 가격 동결 응답은 전년 대비 9%p 증가했다.

## 맥락과 근거
Executive Survey 2026 and 2027; expectations for 2027; 단위는 응답 비중 %, 변화는 %p. 분모: Respondents to each question; valid n not disclosed on figure. 비교 기준: 동일 범주에서 두 시리즈의 비중. 원본 직접 숫자는 reported로 저장했다. 명목·실질 통화 기준은 응답 비중에는 해당하지 않는다.

## 관찰 및 설계
Expectation distribution and momentum; grouped_barh. 범주 순서와 시리즈 색상, 막대 길이(비율), 직접 레이블, 영점 기준을 보존한다. 수치 축 눈금은 원본처럼 생략하고 색상 범례를 사용한다. 데이터 순서와 값은 CSV, 색·제목·배치·주석은 config로 분리한다.

## 재사용 data_recipe
동일한 변화 구간으로 물량·가격 전망을 분류하고, 질문별 유효 응답자 수로 나눈다. 전년도 조사 동일 구간 비중을 차감하여 %p 변화를 계산한다. 구간 순서는 성장률 크기대로 고정하고 수치와 변화 열을 함께 제시한다.

## 해석과 성립 조건·한계
서로 다른 두 질문의 주변 분포이며 동일 개인의 물량·가격 조합이나 실제 성장률을 추정할 수 없다. 응답 기준과 표본 구성이 동일해야 전년 비교가 가능하다. 물량 합계 99%는 반올림을 보존한다. 가격 인상 기대는 20+46=66%, 물량은 27+41=68%.

## 재사용 제안
Trading 제품별 판매량·판매단가 전망 설문을 비교하거나 매출 성장 전략과 가격 전가 가능성을 진단한다.

## 실행
`pip install -r requirements.txt`; `python chart.py --theme source --output source.png --dpi 200`; neutral도 동일. 기존 Bronze는 변경하지 않고 별도 작업본에서 CSV 및 설정을 교체한다.

## 원본 차이
원본 좌측 정량 패널만 재현. 본문과 오른쪽 별도 순위 패널 제외. 제목을 새로 작성했으며 폰트·정확한 막대 간격은 근사.
