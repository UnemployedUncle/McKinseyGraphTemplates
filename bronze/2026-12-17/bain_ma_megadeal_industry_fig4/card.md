# Look Back at M&A in 2026: What the Year Taught Us about the State of M&A — Figure 4

출처: https://www.bain.com/insights/looking-back-m-and-a-report-2027/ | 게시 2026-12-14 | 수집 2026-12-17

## 원문 사실 요지
대형 거래가 전략적 M&A의 규모를 견인한다. 에너지·자원 및 기술 거래액은 증가한 반면 산업재는 전년보다 감소했다. 거래액과 대형 거래 구성은 산업별로 다르다.

## So what
2026년 11월 15일까지 에너지·자원과 기술 분야의 전략적 거래액은 전년보다 늘었으며 대형 거래의 기여가 두드러진다.

## 분석 및 표현 관찰
산업별 거래액 및 대형 거래 기여 분석 → USD billion, 2024, 2025, 2026 through November 15, strategic deal value by industry and year → 2026년 11월 15일까지 에너지·자원과 기술 분야의 전략적 거래액은 전년보다 늘었으며 대형 거래의 기여가 두드러진다.
인사이트: Grouped composition and time comparison. x=산업, 그룹 내 연도 순서, y=USD billions, 회색 명암=연도, 적색=대형 거래 부분, 총액 직접 레이블, 공통 영점.

## 데이터 출처 및 계산
Dealogic, Bain analysis. 2024–2026 모두 11월 15일까지; 명목 USD, 발표 거래, 기업 M&A와 PE add-on 포함, 부동산·서비스 제외. 대형 거래 세부액은 도형 추정이며 정밀 비교 불가. 원시 거래 미공개. 값별 출처는 data.csv 참조.

## 재사용 제안
상품군별 거래 금액 및 대형 계약 기여도를 기간별 비교.
1. 동일 날짜까지 발표된 전략 거래를 산업별 분류 → 연도별 총액 합산 → 거래액 >10B 조건으로 대형 거래액 집계 → 나머지=총액−대형 거래액 → 그룹 누적 막대.
2. 분모·기간·통화와 표본 포함 기준을 통일한다.
3. config.json의 CONTEXT 제목·열 매핑·범례·주석과 THEME를 변경하고 검증한다.

## 반례·한계
2024–2026 모두 11월 15일까지; 명목 USD, 발표 거래, 기업 M&A와 PE add-on 포함, 부동산·서비스 제외. 대형 거래 세부액은 도형 추정이며 정밀 비교 불가. 원시 거래 미공개. 총액 27개 공개값; 대형 거래액 27개 판독 추정 ±10B, 나머지 계산. 1000×513 썸네일 기준; 인터랙티브 기능, 정확한 색·글꼴 미복제.

## 사용
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 및 neutral 반복. 별도 작업 폴더에서 수정한다.
