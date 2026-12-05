# bain_windfall_consumer_choices_snap

출처: https://www.bain.com/insights/how-consumers-would-indulge-themselves-after-a-windfall-bonus-snap-chart/ | Snap Chart (Flourish 30403003) | 게시일 2026-12-01 | 수집일 2026-12-06

## 글 요지 (직접 요약)
Bain은 일주일 소득 규모의 가상 보너스를 여가 지출에 쓴다는 상황을 조사했다. 대부분의 표시 시장에서 여행이 가장 많이 선택됐다. 중국은 외식과 개인 쇼핑이 여행보다 높은 예외 시장이다.

## So what
여행은 표시된 12개 지역 패널 중 중국을 제외한 11곳에서 최다 선택이며 중국은 외식 43%, 개인 쇼핑 42%, 여행 36%다.

## 맥락 → 지표 → 판단
조직·지역별 선호 기능 상위 3개를 비교하되 색을 고정해 순위 역전 확인. 관측 단위, 분모, 기간은 data.csv 각 행 참조. 비교 기준은 패널별 동일 측정 정의 및 기간이다. 공개값과 파생 계산은 구분한다.

## 관찰 / 설계
3×4 small multiples ranked columns; color encodes purchase category consistently even when rank changes; direct percentage labels; common scale; no y ticks.

## 공개 데이터
Bain Consumer Pulse Survey, May 2026; US n=1496, Mexico n=1434, APAC n=4528, Europe n=8965. 모든 CSV 값은 공개 그림 직접 레이블이며 CAGR도 공개값이다. 미공개 수치는 채우지 않았다.

## Data recipe (재사용 제안)
1. 동일 설문 문항과 선택 가능 수를 정의
2. 시장별 응답자 대비 각 선택 비중 집계
3. 시장별 상위 세 항목을 정렬하되 동률 표시 순서는 보존
4. 카테고리별 색을 패널 간 고정하고 동일 척도 사용

## 메시지 성립 조건 / 반례
복수 응답(최대 3개)이며 표시값 합이 100%일 필요가 없다. 상위 세 항목만 표시되므로 나머지 값은 알 수 없다. Europe average는 국가와 별도 집계이며 중복 합산 불가. 가상 응답은 실제 소비 또는 지출 금액이 아니다. APAC/Europe 내 국가별 표본은 미공개. 동일 분모·단위·범위를 비교할 때만 메시지가 유효하다. 표본 편향이나 다른 정의에서는 결론이 바뀔 수 있다.

## 사용법
`pip install -r requirements.txt` 후 `python chart.py --theme source --output source.png --dpi 200` 또는 neutral. 새 데이터와 CONTEXT/THEME을 별도 작업 폴더에서 수정한다.

## 차이
원본 30403003 썸네일의 36개 직접값 및 패널 순서 보존. 원본 제목·글꼴·여백은 근사하며 인터랙션은 제외.
