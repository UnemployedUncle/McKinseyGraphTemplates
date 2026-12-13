# What Sets Winning Private Equity Managers Apart — Exhibit 1

출처: https://www.bcg.com/publications/2026/top-quartile-private-equity-managers (2026-12-09) · 수집 2026-12-14

## 원문 요지
사모펀드 운용 성과의 지속성은 과거보다 커지고 있다. 수익률 이외에 자본 회수 패턴과 펀드 규모 변화가 후속 성과를 설명할 수 있다. 투자자에게는 과거 증거를 기반으로 한 선별 체계가 필요하다.

## So what
상위 사분위 펀드의 후속 펀드도 상위 사분위일 가중 평균 확률이 36.4%에서 41.0%로 상승했다.

## 비즈니스 맥락과 판단
성과 지속성의 시계열 및 코호트 비교 → percent, 2008–2017 predecessor fund vintage, 분모 Top-quartile predecessor funds with eligible successor in same fund family → 상위 사분위 펀드의 후속 펀드도 상위 사분위일 가중 평균 확률이 36.4%에서 41.0%로 상승했다.

## 인코딩 관찰
line with cohort annotations; Persistence / cohort comparison. 공통 척도, 원문 항목 순서, 직접 숫자 레이블. 색상은 시리즈 구분이며 점/막대 두께는 데이터 의미 없음. 시계열은 연도 위치 및 연결선, 막대는 길이와 영점으로 인코딩.

## 데이터 사실과 계산법
Preqin; BCG analysis. 펀드 전략·빈티지·지역별 사분위 순위. 이전 상위 사분위 펀드 중 후속 펀드도 상위 사분위인 비중. 두 기간 가중평균은 원문 공개값이며 단순 연도 평균으로 대체하지 않음. 정확한 코호트별 n·가중치 미공개.

## 재사용 data_recipe
전임·후속 펀드 식별자를 연결한다. 동일 전략·지역·빈티지 기준 사분위를 산출한다. 빈티지별 성공 수/대상 수를 구한다. 코호트 평균은 성공 수 합계/대상 수 합계로 계산하되 원문 가중 정의 확인 후 적용한다.

## 메시지 성립 조건·반례
과거 성과의 지속성은 확정적 예측이 아니다. 충분한 후속 데이터가 있는 빈티지만 포함하며 2018년 이후는 제외된다. 선택 편향과 시장 국면을 고려한다.

## 응용 제안
Agent 버전별 평가 성공의 재현성 또는 거래선의 재계약 성과를 코호트로 분석. 기존 데이터와 별도 새 CSV를 구성한다.

## 실행
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 및 neutral. CSV와 config.json의 THEME/CONTEXT를 수정한다.

## 남은 차이
원본의 표본 제한 각주를 요약했고 폰트·세부 여백은 근사.
