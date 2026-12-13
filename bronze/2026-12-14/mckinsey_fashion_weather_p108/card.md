# The State of Fashion 2027 — PDF printed page 108 (zero-based page 107), right clothing-type purchase panel

출처: https://www.mckinsey.com/industries/retail/our-insights/state-of-fashion (2026-11-30) · 수집 2026-12-14

## 원문 요지
날씨 변동성이 소비자의 의류 선택에 영향을 주고 있다. 보고서는 통기성과 기능성 소재 수요의 변화를 비교한다. 상품 구성은 기후 대응성과 일상 활용성을 함께 고려할 필요가 있다.

## So what
중국 응답자는 표시된 6개 의류 유형 모두에서 구매 증가 응답 비율이 미국·영국보다 높다.

## 비즈니스 맥락과 판단
상품 특성별 시장 수요 변화 비교 → percent, 2026 survey; compared with two to three years earlier, 분모 Respondents in each country answering the clothing-type question → 중국 응답자는 표시된 6개 의류 유형 모두에서 구매 증가 응답 비율이 미국·영국보다 높다.

## 인코딩 관찰
grouped horizontal bar; Segment heterogeneity. 공통 척도, 원문 항목 순서, 직접 숫자 레이블. 색상은 시리즈 구분이며 점/막대 두께는 데이터 의미 없음. 시계열은 연도 위치 및 연결선, 막대는 길이와 영점으로 인코딩.

## 데이터 사실과 계산법
BoF–McKinsey State of Fashion 2027 Consumer Survey. 국가별 해당 제품 구매가 늘었다고 응답한 비율. 세부 표본 수·가중치·정확한 조사일은 도형에 미표시.

## 재사용 data_recipe
국가×상품 특성별 동일 문항 응답을 수집하고 유효 응답자 수로 나눈다. 동일 국가 순서로 피벗해 한 행에 세 막대를 배치한다. 표본과 기간을 명시하고 독립 문항을 합산하지 않는다.

## 메시지 성립 조건·반례
자기보고이며 실제 판매량이나 기후 변화의 인과적 효과가 아니다. 독립 제품 문항은 합계 100%가 아니다.

## 응용 제안
지역×제품 사양별 구매 의향 또는 팀×기능별 Agent 이용 증가율 비교. 기존 데이터와 별도 새 CSV를 구성한다.

## 실행
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 및 neutral. CSV와 config.json의 THEME/CONTEXT를 수정한다.

## 남은 차이
PDF 우측 정량 패널만 재현; 문구 축약, 일반 글꼴 및 여백 근사.
