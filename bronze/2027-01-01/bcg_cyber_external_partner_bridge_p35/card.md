# bcg_cyber_external_partner_bridge_p35

출처: [Cyber x AI Report 2026](https://web-assets.bcg.com/d5/dc/5206179d46da972c2994f411bc10/2026-cs-ai-report-dec-2026.pdf) · PDF p.35 (zero-based 34), External Partners · 게시 2026-12-08 · 수집 2027-01-01. [공식 게시일](https://www.bcg.com/press/8december2026-attackers-new-target-organizations-ai)

## 원문 요지
조사는 AI·보안 대응의 책임과 운영 방식에 대한 리더의 자기보고를 수집했다. 응답자 중 53%는 외부 파트너를 주된 해결 자원으로 선택했다. 외부 파트너 유형을 분해하면 전문 보안 공급자가 가장 큰 공개 비중을 차지한다.

**So what:** AI·보안 대응의 주된 의존 대상은 외부 파트너 53%, 내부 47%이며 외부 세부 유형 중 전문 보안 공급자가 가장 크다.

## 선정 및 판단
수작업으로 부모·자식 비중 조정 및 모든 누적 시작점을 재계산하기 어렵다. 전체 외부 의존과 외부 유형 집중도를 동시에 판단한다. 새 구성비에 대해 정규화, 연결선, 레이블을 자동화한다.
질문: 외부 의존도가 높은 것이 바람직한지 판단하려면 공급자별 비용·위험·내부 역량 중 무엇을 더 측정해야 하는가?
후보: 지원 자원 유형, 전체 응답 비중, 내부/외부 상위 그룹, 비용, 위험. 채택: 유형(x), 응답률(y/길이), 그룹(색). 비용과 위험은 별도 데이터 필요.

## 데이터
Unit: percent of valid respondents; survey Aug 27–Oct 5, 2026; n=989; all 7 numbers reported; display height derived.

## 계산과 도형
display_height = value_pct × external_total / sum(components); top = external_total − previous cumulative display heights; bottom = top − display_height; midpoint = (top + bottom)/2.

## 시각 설계
- 동일 분모의 내부/외부 구조와 외부 하위 분해를 연결한다.
- 누적 좌표와 연결선은 값으로부터 계산한다.
- 보고값과 표시 높이를 분리한다.

## 재사용 data_recipe
1. 동일 기간에 각 조직의 주된 지원 자원 한 가지를 분류한다.
2. 전체 유효 응답자를 분모로 내부/외부 및 외부 세부 유형의 비중을 계산한다.
3. 공개 반올림값 합계와 부모값의 차이를 확인한다. 실제 원자료가 있으면 비반올림값을 사용하고, 공개값만 있으면 표시용 정규화와 차이를 명시한다.
4. 외부 세부 유형을 순서대로 빼서 시작·종료 좌표를 계산한다.

## 성립 조건·한계
- 응답은 상호배타적 주된 자원이어야 한다. 복수 공급업체 사용률이나 예산 비중과 혼동하면 안 된다.
- 외부 세부 공개값 합은 51%로 부모 53%와 2%p 차이; 반올림 전 값 미공개. 표시용 비례 조정은 실제값 추정이 아니다.
- 가중치 및 세부 표본은 미공개; 단순 연관이며 아웃소싱 효과를 입증하지 않는다.

## 대안
외부 유형 순위만 판단하면 가로 막대가 낫다. 실제 비용 분해라면 순증감 워터폴을 별도로 작성한다.

## 사용법
별도 폴더에 복사하여 data.csv와 config.json을 변경한다. `python chart.py --theme neutral --output neutral.png --geometry geometry.csv --dpi 200` 실행. 데이터와 도형을 별도로 검토한다.
