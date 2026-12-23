# mckinsey_fashion_ai_referrals_p76

## 출처
The State of Fashion 2027 (2026-11-30), PDF printed page 76 (zero-based page 75), left AI-referred visits column panel. https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf
수집일: 2026-12-24 (KST). PDF p.76 스크린샷 직접 확인. SEMrush 상위 500개 패션 사이트; Rithum, Adobe Analytics via Reuters도 출처에 표기.

## 원문 요지 (3문장)
AI 검색은 신규 브랜드의 발견 경로가 될 수 있다. AI 경유 방문은 증가하고 있다. 기존 브랜드의 대응으로 신규 진입 기회가 줄어들 가능성이 있다.

## So what
AI 경유 방문은 2025년 2,900만에서 2026년 약 5,400만으로 늘어날 전망이므로 새로운 유입 채널의 성장 속도를 관찰할 필요가 있다.

## 비즈니스 맥락 및 관측 정의
단위: million visits. 기간: 2024–2026E; 2026 YTD September. 모집단/분모: 전 세계 상위 500개 패션 웹사이트의 AI 경유 방문 건수; 방문자 고유수 아님; 개별 사이트 값 미공개. 비교 기준: AI-referred visits. 판단: AI 경유 방문은 2025년 2,900만에서 2026년 약 5,400만으로 늘어날 전망이므로 새로운 유입 채널의 성장 속도를 관찰할 필요가 있다.

## 인사이트 및 시각 설계 (관찰)
column / Visits from AI to top 500 fashion sites, millions. X=year, Y=millions of visits, chronological order; pale yellow actuals, darker amber estimate, black rising arrow with reported +88% annotation; zero baseline, no y ticks. 막대 길이는 데이터 값(구성비는 표시 총합으로 정규화)에 대응하고 색은 계열/전망 구분이다. 원본 수치는 CSV에 보존한다.

## 재사용 제안: data_recipe
1. 동일 웹사이트 집합과 방문 정의를 고정한다. 2. 연간 AI 경유 방문을 집계한다. 3. 실제와 전망 상태를 구분한다. 4. 증가율은 반올림 전 값을 사용하며 전망의 근거를 기록한다.

## 메시지 성립 조건 / 반례
방문 수 증가는 매출 증가가 아니다. 표본 사이트나 유입 분류가 바뀌면 비교가 왜곡된다. 54/29-1=86.2%이며 보고서의 +88%는 공개 반올림 값으로 정확히 재계산되지 않는다.

## 실행
`python chart.py --theme source --output source.png --dpi 200` 또는 `--theme neutral`. `data.csv`와 `config.json`을 별도 작업 사본에서 수정한다.

## 차이와 한계
왼쪽 하단 정량 패널만 재현; 전체 페이지의 대형 수치 및 본문 제외. 54는 원문 약수이며 +88%는 공개 주석을 그대로 보존했다. 폰트와 여백 근사.
