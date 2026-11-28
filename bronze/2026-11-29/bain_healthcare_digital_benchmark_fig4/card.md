# Bain | Figure 4

공식 출처: [In US Healthcare, Consumer Loyalty Is Up for Grabs](https://www.bain.com/insights/in-us-healthcare-consumer-loyalty-is-up-for-grabs-us-front-line-of-healthcare-2026/) · 게시일 2026-11-16 · 수집일 2026-11-29 · 관측 기간 June 2026

## 글 요지 (직접 요약)
1. 의료 소비자는 접근성과 편의성을 비교하며 기존 선호 의료기관 외의 서비스를 이용하기도 한다.
2. 디지털 경험의 상대적 경쟁력은 높아졌지만 여전히 뒤처진다고 느끼는 소비자가 존재한다.
3. 서비스 연결성과 정보 통합이 디지털 기능 확대와 함께 필요하다.

## So what
**타 산업과 동등하거나 앞선 응답은 63%지만 32%가 뒤처졌다고 평가하므로 평균 수준과 개선 사각지대를 함께 관리해야 한다.**

## 비즈니스 맥락 → 데이터 → 판단
미국 의료 서비스의 디지털 경험을 은행·유통·여행 등 다른 산업의 경험과 비교하여 개선 수준을 진단한다.
지표·단위: percent of survey respondents; 63% is reported in text and derived by adding rounded values. 데이터 출처/표본: Bain US Front Line of Healthcare, June 2026, n=500 US consumers. 기간: June 2026. 원문 사실은 CSV의 reported 값과 config의 명시적 공개 주석으로, 해석은 위 So what으로 구분한다. 인사이트 유형: Relative benchmark / perception distribution.

## 원본 관찰 및 인코딩
- x: share of surveyed consumers, percent, zero baseline, no numeric ticks
- y: ordered response categories (behind, on par, ahead, nonuser)
- color: red for on-par and ahead; gray otherwise
- size: bar length only
- order: semantic order, not descending
- labels: direct percentages at right ends
- annotations: small unit header; no legend

## Data recipe (재사용 제안)
1. 동일한 조사 문항으로 비교 기준을 정의하고 분모를 고정한다.
2. 응답 카테고리를 상대적 수준 순서로 배열하되 미사용자를 별도로 둔다.
3. 각 응답의 공개 비율을 value에 그대로 기록한다.
4. 동등·우위 응답을 묶되 색상만 강조하며 단일 종합점수로 바꾸지 않는다.
5. data.csv와 CONTEXT labels, THEME을 교체하여 실행한다.

## 메시지 성립 조건·반례·한계
- 분모·비교 대상·문항이 같아야 한다.
- 미사용자도 전체 조사 응답에 포함되어 있다.
- 표시값 합계 101%는 개별 반올림 차이로 보존한다.
- 63%는 48+15의 계산값이면서 기사 본문에도 공개된 값이다.
- 대표성·가중치·표본오차의 상세 정보는 미공개이며 만족도나 실제 성과를 의미하지 않는다.

## 적용 예시
Agent 이용자의 기존 시스템 대비 사용 경험을 behind/on-par/ahead/nonuser로 측정하여 개선 대상을 진단한다. 실제 예시 데이터는 포함하지 않았다.

## 실행
```bash
pip install -r requirements.txt
python chart.py --data data.csv --config config.json --theme source --output source.png --dpi 200
python chart.py --data data.csv --config config.json --theme neutral --output neutral.png --dpi 200
```

## 자체 검증
4.71/5. Flourish 정적 도형을 재현했다. 글꼴, 문구와 미세 여백이 다르며 인터랙션은 제외했다. 1차의 좌측 긴 레이블 여백을 2차에 수정했다. 코드 실행과 원본 자체 비교는 사용자 검수 승인이 아니다.
