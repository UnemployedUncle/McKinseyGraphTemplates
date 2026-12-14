# Look Back at M&A in 2026: What the Year Taught Us about the State of M&A — Figure 3

출처: https://www.bain.com/insights/looking-back-m-and-a-report-2027/ | 게시 2026-12-14 | 수집 2026-12-15

## 글 요지 (원문 사실 요약)
2026년 M&A 시장에서 전략적 성장 목적 거래가 활발했다. 대형 전략 거래의 구성은 규모 확대보다 신규 시장·제품·역량 확보 쪽으로 이동했다. 이러한 변화는 산업 및 거래 규모 구성의 영향도 받을 수 있다.

## So what (관찰)
대형 전략적 M&A 중 범위·역량 확대 거래 비중은 2025년 64%, 2026년 1~3분기 67%로 높아졌다.

## 비즈니스 맥락과 데이터
Mix shift versus benchmark — Dealogic; Bain analysis; 2015-2025 full years; 2026 Jan 1-Sep 30; Strategic announced deals above $1bn; counts undisclosed. 단위: 응답 또는 거래 건수 비중(%), 분모는 CSV의 denominator. 비교 기준은 동일 행/기간의 집단 또는 유형이다. 미공개 원시값과 가중치는 복원하지 않는다.

## 시각화 설계
100% stacked horizontal bar: 최근 기간을 맨 위에 둔 100% 누적 가로 막대, 적색과 회색 구분, 내부 레이블, 51% 점선. 축 눈금 생략. 길이 또는 점의 위치만 수치에 비례하며 점 크기는 고정이다.

## Data recipe (재사용 제안)
거래를 목적별 상호 배타적 유형으로 분류한다. 기간별 적격 건수를 분모로 비중을 계산한다. 기준선은 실제 가중 집계 또는 공개값으로 별도 관리한다. Trading 거래 목적 또는 Agent 투자 포트폴리오의 기간별 구성을 기준선과 비교한다.

## 메시지 성립 조건과 한계
분류 기준이 일관되고 두 유형이 전체를 구성해야 한다. 기간 길이와 산업 믹스가 다른 경우 추세 해석에 주의한다. 2026년은 1~3분기이며 나머지는 연간이다. 거래 건수 구성비이지 거래액 구성비가 아니다. 51%는 공개된 기준선으로 가중치 미공개이므로 단순 평균으로 대체하지 않는다.

## 사용 방법
별도 작업 폴더에서 CSV 및 config.json의 THEME/CONTEXT를 수정한다. `python chart.py --theme neutral --output neutral.png --dpi 200` 또는 source 테마를 실행한다. 본 데이터는 공개 표시값이며 원본 이미지와 로고는 저장하지 않는다. 사용자 검수 대기, 상업적 학습 이용 권리 미확인.
