# New Foresight Tools Will Transform How Strategy Gets Made — Exhibit 3

출처: https://www.bcg.com/publications/2026/ai-transforming-strategic-foresight | 게시 2026-12-07 | 수집 2026-12-22

요지: 전략 예측 도구는 감지부터 실행까지 변화 중이다. 연구진은 관련 문헌을 분석해 5개 요소와 33개 방법을 식별했다. AI가 새로 가능하게 한 방식과 기존 방식을 개선하는 영역이 서로 다르다.

**So what:** 실시간 감지의 AI-native 비중은 92%인 반면 집단적 해석은 0%로, 전략 예측 단계별 AI 역할이 다르다.

비즈니스 맥락 및 지표: 2000–H1 2026 literature; 분모 Foresight methods within each element as classified by BCG Institute; 단위 percent, percent, percent. 값별 provenance는 CSV에 기록.

설계 관찰: 단계 순서를 고정한 100% 가로 누적 막대; 진녹색 AI-native, 녹색 AI-augmented, 회색 AI-optional. 각 행은 별도 분모, 내부 숫자 레이블.

데이터 출처: Source: BCG Institute analysis of ~8,600 scientific papers (2000–H1 2026).

재사용 data_recipe: 단계별 방법 ID와 문헌 근거, AI 영향 유형을 배타적으로 분류한다. 각 단계 내 유형별 비중을 동일한 가중치 정의로 산출하고 합계 100을 검사한다.

메시지 성립 조건·한계: 문헌 분류 비율이지 기업 이용률이나 업무시간 자동화율이 아니다. 요소별 방법 수와 정확한 가중 산식은 미확인. 표시되지 않은 0 두 개는 나머지 공개 구성비를 100에서 차감한 값.

재사용 제안: Agent 업무 포트폴리오를 AI-native·AI-assisted·규칙/수동으로 구분하고 업무 단계별 분포 비교.

실행: `python chart.py --theme neutral --output neutral.png --dpi 200` (묶음 복사 후 data.csv와 config.json 수정).
