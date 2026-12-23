# bain_media_ai_polarization_fig1

## 출처
You Can Trust Us: Established Media’s Edge in the AI Age (2026-12-21), Figure 1, Combined US and UK tab. https://www.bain.com/insights/you-can-trust-us-established-medias-edge-in-the-ai-age/
수집일: 2026-12-24 (KST). 공식 Flourish 썸네일 https://public.flourish.studio/visualisation/30833359/thumbnail 직접 확인.

## 원문 요지 (3문장)
미국과 영국의 AI 콘텐츠 수용 태도가 양극화되고 있다. 강한 거부 응답은 증가했다. 동시에 긍정 응답도 증가하여 제작자는 AI 활용 방식과 투명성을 검토할 필요가 있다.

## So what
강한 거부 응답이 27%에서 35%로 늘고 긍정 응답도 9%에서 14%로 증가했으므로, 평균 수용도보다 응답 분포를 확인해야 한다.

## 비즈니스 맥락 및 관측 정의
단위: percent. 기간: May 2025; June 2026. 모집단/분모: 미국/영국 조사; 2025 US 5,089 UK 3,071; 2026 US 1,000 UK 1,000; 9개 미디어 형식의 비가중 평균. 비교 기준: Would not engage, Less likely, Equally likely, More likely, Extremely likely. 판단: 강한 거부 응답이 27%에서 35%로 늘고 긍정 응답도 9%에서 14%로 증가했으므로, 평균 수용도보다 응답 분포를 확인해야 한다.

## 인사이트 및 시각 설계 (관찰)
stacked / Share of consumers, average across nine media formats (%). Two horizontal stacked bars, 2025 then 2026, five response levels; red shades for negative, gray neutral, lavender positive; labels inside; full-width composition, no x ticks. 막대 길이는 데이터 값(구성비는 표시 총합으로 정규화)에 대응하고 색은 계열/전망 구분이다. 원본 수치는 CSV에 보존한다.

## 재사용 제안: data_recipe
1. 공통 설문 척도와 비교 기간을 정의한다. 2. 형식별 비율을 계산하고 동일한 비가중 평균을 낸다. 3. 반올림 전 구성비를 보존한다. 4. 공개 반올림값만 있는 경우 표시 너비만 정규화하고 숫자는 유지한다.

## 메시지 성립 조건 / 반례
비가중 형식 평균이며 개인 수준의 전환율이나 인과 효과가 아니다. 조사별 표본 크기와 일부 형식 분류가 달라 모집단 비교에 주의한다.

## 실행
`python chart.py --theme source --output source.png --dpi 200` 또는 `--theme neutral`. `data.csv`와 `config.json`을 별도 작업 사본에서 수정한다.

## 차이와 한계
Combined 탭만 재현; 인터랙티브 hover/국가 탭 제외. 두 연도 공개값 합계 99%; 원본처럼 전체 막대 너비를 동일하게 표시하기 위해 값/99×100 사용.
