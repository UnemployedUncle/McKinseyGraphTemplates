# bcg_gaming_reasons_less_ex6

## 출처
Global Gaming Report 2027 (2026-12-09), Exhibit 6, quantitative bar panel. https://www.bcg.com/publications/2026/video-gaming-report-revenue-per-hour
수집일: 2026-12-24 (KST). BCG 공식 Exhibit 6 499×318 이미지를 직접 확인; BCG Global Gaming Survey.

## 원문 요지 (3문장)
게임 이용시간 확대에도 수익화가 어려워지고 있다. 이용시간 감소 예상자들은 시간 부족을 가장 많이 꼽았다. 금전 부족의 응답률은 전년보다 늘었다.

## So what
이용시간 감소 예상자의 절반이 여가시간 부족을 지목한 만큼, 저가격뿐 아니라 짧은 이용시간에 맞춘 제품 설계를 검토해야 한다.

## 비즈니스 맥락 및 관측 정의
단위: percent. 기간: 2025 and 2026 surveys. 모집단/분모: 이용시간 감소 예상 응답자; 전체 표본 2025 n=1,972, 2026 n=2,850; 조건부 표본 미공개. 비교 기준: 2026, 2025. 판단: 이용시간 감소 예상자의 절반이 여가시간 부족을 지목한 만큼, 저가격뿐 아니라 짧은 이용시간에 맞춘 제품 설계를 검토해야 한다.

## 인사이트 및 시각 설계 (관찰)
paired / Reasons for playing less (% of respondents expecting to play less). Horizontal paired bars; 2026 above 2025; dark green and light cyan; original row order; value labels; common zero baseline, row separators, no x ticks. 막대 길이는 데이터 값(구성비는 표시 총합으로 정규화)에 대응하고 색은 계열/전망 구분이다. 원본 수치는 CSV에 보존한다.

## 재사용 제안: data_recipe
1. 동일 대상(향후 이용 감소 예상자)을 정의한다. 2. 이유별 선택 응답자 수와 유효 분모를 집계한다. 3. 조사년도별 비율을 산출한다. 4. 원래 항목 순서를 유지하거나 정렬 규칙을 설정한다.

## 메시지 성립 조건 / 반례
복수 이유 선택 가능성을 고려해야 하며 합계 100%로 해석하지 않는다. 조사별 하위집단 표본 수 및 가중치는 미공개. 응답은 실제 행동이나 인과관계가 아니다.

## 실행
`python chart.py --theme source --output source.png --dpi 200` 또는 `--theme neutral`. `data.csv`와 `config.json`을 별도 작업 사본에서 수정한다.

## 차이와 한계
원본 좌측 정량 패널만 재현; 우측 설명 박스 제외. 원본 둥근 막대 끝 대신 직사각형; 색, 글꼴 근사.
