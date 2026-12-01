# BCG Exhibit 6

출처: [CMOs Are Thinking Big with Agentic AI. They Should Be Thinking Even Bigger.](https://www.bcg.com/publications/2026/agentic-ai-reshaping-marketing-team) · 게시 2026-11-20 · 수집 2026-12-02 · BCG original ex06 PNG thumbnail

## 원문 요지
마케팅 리더들은 외부 파트너의 AI 확장 준비도에 우려를 보였다. 기술 투자와 역량 개발 요구가 두 파트너 유형에서 가장 높았다. 운영모델 변화와 파트너 역할 재설계가 함께 요구된다.

## So what
AI 도입 준비도가 부족하다고 평가된 외부 파트너에게 기술 투자와 역량 개선이 우선 요구된다.

## 데이터와 판단
조사기간 2026-05 to 2026-07. 항목별 응답 비율(%)로 비교한다. 약 60명의 CMO 조사, 개별 문항 분모 미공개. 자기보고 인식이며 실제 성능 또는 인과적 개선 효과가 아니다. 전년 변화는 퍼센트포인트로 기록한다. 개별 항목 합계는 100%가 아님.

## 원본 관찰
좌측 두 KPI, 우측 짝막대, x 개선 요구 항목, y 응답 비율, 밝은/짙은 녹색으로 파트너 구분, 내부 직접 레이블, 범례 하단, y 눈금 생략.

## 재사용 제안
Agent 개발/운영 벤더별 역량 격차를 진단하고 교육 및 기술투자 우선순위를 비교한다.
1. 비교할 파트너 집단과 동일 질문을 정의한다.
2. 집단별 유효 응답자 분모를 사용해 항목별 비율을 계산한다.
3. 준비도와 전년 변화량을 별도 KPI로 기록한다.
4. 같은 기준의 짝막대를 배치해 집단별 요구 차이를 읽는다.

## 실행
`python chart.py --theme source --output source.png --dpi 200` (neutral도 동일). CSV와 config의 THEME/CONTEXT를 변경한다. 원본 이미지 및 로고 미포함.
