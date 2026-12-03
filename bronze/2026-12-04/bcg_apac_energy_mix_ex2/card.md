# BCG — Fossil fuels remain over half of APAC energy in 2050

## 원문 요지
에너지 안보와 탈탄소화가 아시아태평양의 정책 변화를 이끌고 있다.
재생에너지와 원자력 비중이 확대되지만 화석연료도 상당한 비중을 유지할 전망이다.
전환 자산과 기존 자산의 운영을 병행해야 할 필요성이 제기된다.

## So what
아시아태평양 전체 화석연료 비중은 2024년 79%에서 2050년 51%로 하락하나 과반을 유지한다.

## 사실 및 비즈니스 맥락
에너지 믹스 전환을 국가별로 비교해 기존 자산과 신규 자산의 투자 균형을 검토한다. 지표·기간·분모: Asia-Pacific total energy supply mix (EJ and share %); total energy supply per region and year. 출처: https://www.bcg.com/publications/2026/asia-pacific-energy-policy-shifts (2026-11-30, Exhibit 2); 수집 2026-12-04. IEA World Energy Outlook 2025, Current Policies Scenario; BCG Exhibit 2 image.

## 관찰 및 설계
Composition shift / 100% stacked small multiples. X=period, 패널=panel (원문 순서), Y=성장률 또는 구성비, 색=실적/전망 또는 구성 분류; 막대 높이=입력값(전망 범위는 중앙값), 막대 폭=고정, 직접 수치 레이블, 공통 축 및 영점. 원문은 APAC 뒤 수직 점선과 화살표가 있으나 재현에는 포함하지 않음. 글꼴·여백 근사. 값과 색상 계열 및 패널 순서 유지.

## data_recipe
1. 시장별 동일한 에너지 공급 범위와 단위를 정한다.
2. 연도별 전체 공급량과 두 에너지 구성비를 수집한다.
3. 구성비 합계 100%를 검사하고 막대 위에는 실제 총량 EJ를 별도로 표시한다.

## 해석의 조건·한계
IEA Current Policies Scenario 기반 전망으로 확정 미래가 아니다. APAC 합계와 표시된 개별 국가의 합을 동일시하지 않는다. 반올림된 비율로 절대 구성량을 정확히 역산할 수 없다. 명목/실질 해당 없음.

## 재사용 제안
Agent 처리량 구성비와 전체 처리량의 서비스별 장기 전망 비교. 동일 분모·단위·관측 정의가 충족되지 않으면 비교 메시지를 변경한다.

## 사용
`python chart.py --theme source --output source.png --dpi 200` 또는 neutral. data.csv와 config.json 교체.
