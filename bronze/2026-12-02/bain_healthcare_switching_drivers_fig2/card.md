# Bain Figure 2

출처: [In US Healthcare, Consumer Loyalty Is Up for Grabs](https://www.bain.com/insights/in-us-healthcare-consumer-loyalty-is-up-for-grabs-us-front-line-of-healthcare-2026/) · 게시 2026-11-16 · 수집 2026-12-02 · Flourish 30558118 thumbnail

## 원문 요지
선호 의료기관이 있는 고객도 다른 곳에서 진료를 받는다. 편리한 접근과 의료진 추천이 가장 자주 언급됐고 대기시간이 뒤를 이었다. 선호와 실제 유지 사이에 간극이 존재한다.

## So what
선호하는 공급자가 있어도 편의성과 접근성 문제로 다른 서비스를 선택할 수 있다.

## 데이터와 판단
조사기간 2026-06. 항목별 응답 비율(%)로 비교한다. 전체 조사 500명이나 해당 문항 유효 분모 미공개. 다중 사유 비율이므로 합계 100% 강제 금지. 인과효과나 전체 이탈률이 아니다.

## 원본 관찰
가로 막대, 응답 비율 x, 사유 y, 상위 세 항목 빨강, 기타는 마지막, 직접 레이블, 눈금과 범례 생략.

## 재사용 제안
Agent 사용자가 기존 도구로 돌아가는 이유 또는 업무 채널 이탈 사유의 우선순위를 파악한다.
1. 이탈 경험이 있는 응답자의 모집단과 기간을 정의한다.
2. 이탈 사유별 응답자 수를 유효 응답자 수로 나눈다.
3. 기타를 마지막에 두고 나머지를 내림차순 배치한다.
4. 강조 항목을 사전에 정의하고 동일 척도로 비교한다.

## 실행
`python chart.py --theme source --output source.png --dpi 200` (neutral도 동일). CSV와 config의 THEME/CONTEXT를 변경한다. 원본 이미지 및 로고 미포함.
