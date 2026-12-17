# Look Back at M&A in 2026: What the Year Taught Us about the State of M&A

출처: https://www.bain.com/insights/looking-back-m-and-a-report-2027/ · Figure 2 · 게시 2026-12-14 · 수집 2026-12-18

## 글 요지 (사실)
2026년 전략적 M&A 거래액 증가는 미국과 EMEA 대상 거래에서 두드러졌다. 아시아태평양 거래액은 전년보다 감소했다. 거래의 지역 및 역내·역외 구성이 중요하다.

## So what (해석)
미국 대상 전략적 거래액은 2025년 1,369에서 2026년 1,704십억 달러로 증가했지만 아시아태평양은 744에서 628로 감소했다.

## 맥락과 지표
Dealogic; 전략적 M&A는 기업 거래 및 PE 포트폴리오 add-on 포함. 각 연도 11월 15일까지 발표 거래액, USD billion, 대상 국가 기준.

## 시각 설계 (관찰)
Grouped stacked vertical bars; X=target region/year, Y=absolute value, 색=거래 출발지, 총액 레이블과 공통 영점. 원본 인터랙션 제외.

## Data recipe (재사용 제안)
1. 발표 거래를 대상 지역 및 인수자 지역에 따라 분류한다. 2. domestic, intra-regional, inbound를 중복 없는 범주로 집계한다. 3. 지역별 연도 총액과 구성액을 공통 축의 누적 막대로 그린다.

## 성립 조건·반례·한계
원문 1000px 썸네일의 경계 y좌표를 눈으로 판독; 공개 총액으로 막대 내 비율을 환산했다. ±20 USD billion은 보수적 판독 오차 추정(약 3–4px); 반올림 잔차는 최대 구간에 적용해 음수 구간을 방지했다. 0은 미세 구간 식별 불가 가능성이 있다. 정확한 구성액은 미공개이며 거래 완료 실적이나 수익성이 아니다.

## 실행
`pip install -r requirements.txt` 후 `python chart.py --theme neutral --output neutral.png --dpi 200`. CSV와 config의 CONTEXT 및 THEME를 교체한다. 원본 이미지와 글꼴은 포함하지 않았다.
