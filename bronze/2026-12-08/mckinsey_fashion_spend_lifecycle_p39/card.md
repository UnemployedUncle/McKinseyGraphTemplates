# Fashion spending across treatment-duration groups

출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf · PDF printed page 39 (zero-based page 38), stacked fashion spending panel · 게시 2026-11-30 · 수집 2026-12-08

## 원문 요지
보고서는 GLP-1 이용자 소비 변화에 주목한다. 치료기간별 의류 지출 응답 구성이 다르다. 기업은 고객의 생활 변화 단계에 따라 수요를 세분화할 수 있다.

## So what
의류 지출 증가 순응답은 치료기간 2~12개월 집단에서 +41%p로 가장 높고 18개월 이상에서는 +30%p이다.

## 데이터와 판단
BoF–McKinsey State of Fashion 2027 Consumer Survey; survey dates and group sample sizes not shown on figure. 기간: 2026/2027 survey; time since starting treatment. 분모: Respondents in each treatment-duration group; n not disclosed. 단위: %. 비교 기준은 동일한 응답 정의 또는 ROE 계산법이다.

## 차트 관찰
stacked: x축은 category, y축은 value, 색은 series, 길이/위치는 수치에 대응한다. 범주 순서는 원본 순서를 유지하며 직접 레이블 또는 마지막 점 레이블로 강조한다. 상단 정량 패널만 재현, 하단 단계별 설명 및 원본 브래킷 생략, 제목·글꼴·여백 근사.

## 재사용 제안
Agent 이용 기간별 만족도 분포 및 순긍정 응답 비교
1. 집단별 응답 분모와 동일 질문을 정의한다.
2. 증가/동일/감소 비율을 계산하고 합계를 확인한다.
3. 증가−감소의 순응답을 %p로 산출한다.
4. 기간의 의미적 순서대로 누적 막대와 순응답을 표시한다.

## 조건·반례·한계
집단 간 표본 구성과 조사 문항이 비교 가능해야 한다. 횡단 설문은 동일 개인의 종단 변화나 약물의 인과효과를 입증하지 않는다. 전체 58%는 원문 공개값이며 집단별 분모가 없어 재계산하지 않는다.

## 실행
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 실행. neutral도 동일. CSV와 config의 category/series 순서를 함께 변경한다.

## 출처 구분 및 검증
CSV는 공개값 reported만 포함한다. 그래프에서 계산하는 순응답/집단 차이는 derived (%p). 명목/실질 구분은 응답비율에 해당하지 않는다.
자체점수 4.57/5; 사용자 검수 pending.
