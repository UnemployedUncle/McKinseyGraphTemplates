# You Can Trust Us: Established Media’s Edge in the AI Age — Figure 2, Combined US and UK tab

발행: 2026-12-21 | 수집: 2026-12-25

출처: https://www.bain.com/insights/you-can-trust-us-established-medias-edge-in-the-ai-age/

원본 위치: https://public.flourish.studio/visualisation/30833409/thumbnail

## 글 요지 (해석)
- 미디어 유형별 AI 콘텐츠 거부 의향이 높아졌다.
- 장편 영상의 증가폭이 가장 크다.
- AI 활용 범위와 이용자 신뢰를 함께 고려해야 한다.

## So what
장편 영상에서 AI 콘텐츠를 거부하겠다는 응답률은 22%에서 36%로 14%p 증가했다.

## 비즈니스 맥락과 인코딩
Weekly users who would not engage with content generated wholly or partly by AI. 유형: dumbbell. 행/열 순서는 원본 유지. Source: Bain Media Consumption Surveys, May 2025 and June 2026 (combined US/UK). Unlabeled points estimated ±1 pp.
x는 공통 0–60% 축, y는 미디어 형식, 회색은 이전, 적색은 현재, 연결선은 차이. 원 크기는 수치 인코딩이 아니다. 원본처럼 수치 레이블은 표시하지 않는다.

## Data recipe
1. 연도별 형식별 주간 이용자 모집단을 정의한다.
2. AI 생성 콘텐츠 거부 응답자 수를 주간 이용자 수로 나눈다.
3. 동일 범주의 두 기간 비율을 한 행에 넣고 공통 축에서 연결한다.

## 성립 조건과 반례/한계
2025년 미국 5,089명·영국 3,071명, 2026년 각 1,000명 전체 조사. 형식별 유효 표본 미공개. 일부 범주 정의 변경. 점의 좌표에서 판독한 수치는 ±1%p 오차(축 0–60%, 약 736px; 1%p≈12.3px, 중심 판독 및 반올림 포함). 개인 변화나 실제 행동이 아님. 비교 모집단 및 정의가 유지되어야 한다.

## 재사용 제안
Agent 기능별 자동 실행 거부 응답률을 Sprint별로 비교하고, 분모와 기능 정의를 고정한다.

## 실행
`python chart.py --theme neutral --output neutral.png --dpi 200` (source도 가능). CSV 및 config만 수정한다.
