# McKinsey — 100% stacked horizontal bar with net sentiment and change columns

- 원문: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf
- 게시일 2026-11-30 / 수집일 2026-12-03 / 관측·전망 기간 2026 and 2027 outlook surveys
- 그림: PDF printed page 10 (zero-based page 9), regional growth sentiment chart

## 글 요지 (직접 요약)
패션 산업의 전체 성장 전망은 낮지만 지역별 경영진 기대는 다르다. 보고서는 시장과 소비자 집단을 세분화해 성장 기회를 찾을 필요성을 제시한다. 지역별 설문에서는 인도와 북미가 상대적으로 긍정적인 평가를 받았다.

## So what (해석)
인도가 가장 긍정적인 성장 전망을 보이고 북미의 순전망 개선 폭이 큰 반면 서유럽은 순전망이 음수다.

## 비즈니스 질문 → 데이터 → 판단
원문 사실: BoF–McKinsey State of Fashion Executive Survey 2026 and 2027. 관측 범위 및 분모: executive survey respondents; item n not disclosed on chart. 단위: percent for composition; percentage points for net and change. 비교는 2026 and 2027 outlook surveys에 해당하며, 공개값과 파생·추정값의 차이는 data.csv에 명시했다. 이 데이터로 Regional sentiment and change를 판단한다.

## 시각화 관찰
가로 100% 구성막대, 응답 범주별 파랑/회색/청회색, 직접 수치, 순전망 회색 원, 전기 대비 변화 별도 열. 순전망 오름차순; x축 0–100, 눈금 생략. 크기는 값에 비례하며 원본의 시각적 범주 순서를 보존했다. 데이터가 바뀌면 막대와 레이블 위치는 다시 계산한다.

## data_recipe (재사용 제안)
1. 동일한 응답 척도와 지역 정의로 조사한다.
2. 긍정·중립·부정 비율을 유효 응답자 기준으로 산출한다.
3. 긍정-부정으로 순전망을 계산하고 전기 대비 차이를 %p로 기록한다.
4. 순전망 기준 순서를 정하고 CSV의 order에 반영한다.

적용 예: 지역별 Trading 사업 성장 기대 또는 Agent 기능별 사용자 평가를 3단계 응답으로 수집해 순평가와 전기 대비 변화를 동시에 제시.

## 메시지 성립 조건·반례·한계
응답자 기대는 실현 매출이나 시장 규모가 아니다. 조사 표본 구성 변화와 반올림이 비교에 영향을 줄 수 있으며 해당 문항의 n 및 가중치는 차트에 공개되지 않았다. 지역별 순전망 차이가 실제 성장률 차이를 의미하지 않는다.

## 실행 및 자체검증
`pip install -r requirements.txt` 이후 `python chart.py --theme source --output source.png --dpi 200` 또는 `--theme neutral`을 사용한다. CSV와 config.json의 THEME/CONTEXT를 수정하되 기존 Bronze는 수정하지 않는다. 실제 렌더 2회, 자체점수 4.71/5. 원본 PDF p.10의 정량 차트 영역만 재현하고 우측 기사 본문은 제외했다. 30개 공개값, 순서 및 원형 순전망 레이블은 유지. 제목, 글꼴, 여백 및 축 외 배치는 근사. 사용자 검수 pending, 학습 승인 없음.
