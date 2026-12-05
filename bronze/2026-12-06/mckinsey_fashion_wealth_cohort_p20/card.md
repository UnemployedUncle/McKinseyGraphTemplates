# mckinsey_fashion_wealth_cohort_p20

출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf | PDF printed page 20 (zero-based page 19), right wealth-cohort bubble panel | 게시일 2026-11-30 | 수집일 2026-12-06

## 글 요지 (직접 요약)
미국 가계 자산은 계층별 규모와 성장률이 다르다. 상위 1%는 가구당 4,000만 달러로 표시되며 하위 50%는 6만 달러다. 보고서는 계층별로 차별화된 패션 가치 제안을 논의한다.

## So what
상위 1%는 절대 자산이 압도적이지만 하위 50%의 공개 CAGR은 13%로 더 높다.

## 맥락 → 지표 → 판단
고객군별 자산·매출·수익 규모와 성장률의 동시 비교. 관측 단위, 분모, 기간은 data.csv 각 행 참조. 비교 기준은 패널별 동일 측정 정의 및 기간이다. 공개값과 파생 계산은 구분한다.

## 관찰 / 설계
Bubble matrix: cohort rows; two time columns; circle area proportional to displayed wealth with minimum for legibility; direct labels; reported CAGR column; short implications.

## 공개 데이터
Federal Reserve Board Distributional Financial Accounts; US Census Bureau. 모든 CSV 값은 공개 그림 직접 레이블이며 CAGR도 공개값이다. 미공개 수치는 채우지 않았다.

## Data recipe (재사용 제안)
1. 계층별 두 시점의 동일 정의 가구당 자산을 수집
2. 단위를 백만 달러로 통일하고 공개 CAGR은 별도 보존
3. 공통 면적 척도와 최소 도형 크기로 두 시점 비교
4. 행별 전략 가설은 별도 설정에 기록

## 메시지 성립 조건 / 반례
공개 자산값이 거칠게 반올림되어 CAGR을 끝값에서 재계산하면 차이가 난다. 명목/실질 기준과 계층별 가구 수는 패널에 명시되지 않았다. 자산은 소득이나 지출이 아니다. 최소 원 크기는 작은 값의 가독성을 위한 근사이며 원본의 정확한 크기 함수는 미공개. 동일 분모·단위·범위를 비교할 때만 메시지가 유효하다. 표본 편향이나 다른 정의에서는 결론이 바뀔 수 있다.

## 사용법
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 또는 neutral. 새 데이터와 CONTEXT/THEME을 별도 작업 폴더에서 수정한다.

## 차이
원본 오른쪽 정량 패널만 재현; 제목과 해설을 재작성, 원 면적 척도와 최소 크기 및 글꼴 근사.
