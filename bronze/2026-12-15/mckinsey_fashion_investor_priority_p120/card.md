# The State of Fashion 2027 — PDF printed page 120 (zero-based page 119), right investor priorities panel

출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf | 게시 2026-11-30 | 수집 2026-12-15

## 글 요지 (원문 사실 요약)
패션 업계의 주주가치 회복에는 사업 실적과 미래 성장에 대한 신뢰가 중요하다. 조사에서는 가치제안이 다른 항목을 크게 앞선다. 운영 KPI는 전략의 진전을 입증하는 보조 수단이다.

## So what (관찰)
투자자 최우선 응답은 가치제안 54%, 기업전략 21%로 차이가 크다.

## 비즈니스 맥락과 데이터
Priority ranking — McKinsey Investor Survey 2026; 2026 Jan-Feb; 112 investors; North America and Europe; not fashion-specific. 단위: 응답 또는 거래 건수 비중(%), 분모는 CSV의 denominator. 비교 기준은 동일 행/기간의 집단 또는 유형이다. 미공개 원시값과 가중치는 복원하지 않는다.

## 시각화 설계
horizontal bar: 공통 0 기준 가로 막대, 원본 순서, 단일 녹색, 직접 레이블, 행 구분선. 제목은 패널 요약으로 재작성. 길이 또는 점의 위치만 수치에 비례하며 점 크기는 고정이다.

## Data recipe (재사용 제안)
투자자별 최우선 항목을 하나로 코딩하고 유효 응답 수로 나눈다. 원자료 반올림 수치를 그대로 표시한다. 비중 내림차순으로 배열하고 막대 끝에 수치를 표시한다. Agent 도입 평가에서 가치제안과 운영 지표의 우선순위를 분리한다.

## 메시지 성립 조건과 한계
동일 질문과 분모로 순위를 비교해야 한다. 다중 응답이나 표본 구성 변화 시 순위가 달라질 수 있다. 표본은 패션 투자자에 한정되지 않는다. 응답률은 인과 효과나 투자 수익률이 아니다. 합계 99%는 반올림으로 보이며 임의 정규화하지 않는다.

## 사용 방법
별도 작업 폴더에서 CSV 및 config.json의 THEME/CONTEXT를 수정한다. `python chart.py --theme neutral --output neutral.png --dpi 200` 또는 source 테마를 실행한다. 본 데이터는 공개 표시값이며 원본 이미지와 로고는 저장하지 않는다. 사용자 검수 대기, 상업적 학습 이용 권리 미확인.
