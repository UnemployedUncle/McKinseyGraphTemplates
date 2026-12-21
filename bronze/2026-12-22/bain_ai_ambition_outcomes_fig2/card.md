# Rethinking Work Holistically Is the Key to Unlocking Results from AI — Figure 2

출처: https://www.bain.com/insights/rethinking-work-holistically-is-key-to-unlocking-results-from-AI/ | 게시 2026-12-16 | 수집 2026-12-22

요지: 대기업의 AI 활용은 넓게 확산됐다. 목표와 보고된 효과 사이에는 차이가 있다. 조직과 업무 방식을 함께 재설계할 필요성이 제기된다.

**So what:** 효율·비용 절감을 주요 목표로 꼽은 응답은 60%인 반면 상당한 효과를 보고한 응답은 19%로 41%p 차이가 난다.

비즈니스 맥락 및 지표: August 2026; 분모 Survey respondents; up to two primary objectives selected; 단위 percent, percent. 값별 provenance는 CSV에 기록.

설계 관찰: 동일한 0 기준 가로 축, 항목별 위 회색 목표 막대와 아래 적색 실현 막대. 목표 비율 내림차순, 수치 끝 레이블, 별도 범례.

데이터 출처: Source: Bain People & Organization Survey on AI and the Workforce, August 2026 (n=610).

재사용 data_recipe: 동일 관측 시점에 응답자 ID별 목표 선택과 유의미한 효과 여부를 수집한다. 각각 적격 응답자 수로 나누고 두 비율의 차이를 %p로 계산한다.

메시지 성립 조건·한계: 복수 응답이라 합계 100% 아님. 19/60을 목표 달성률로 해석하려면 응답자 교차표 필요. 자기보고이며 인과·실제 절감 금액 아님.

재사용 제안: Agent 도입의 사업 목표와 현업이 체감한 효과를 동일 기준으로 비교.

실행: `python chart.py --theme neutral --output neutral.png --dpi 200` (묶음 복사 후 data.csv와 config.json 수정).
