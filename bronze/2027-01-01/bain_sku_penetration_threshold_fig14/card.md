# bain_sku_penetration_threshold_fig14

출처: [China Shopper Report 2026, Vol. 2](https://www.bain.cn/pdfs/202612111127251677.pdf) · Figure 14 lower panel, printed p.18 (zero-based 19) · 게시 2026-12-10 · 수집 2027-01-01. [공식 게시일](https://www.bain.cn/news_info.php?id=2220)

## 원문 요지
신규 SKU 출시 활동이 활발한 반면 출시 후 시장 침투 성과는 제한적이다. 2026P6에는 낮은 침투율 기준에서도 성공 비중이 이전 비교 시점보다 작았다. 높은 침투율에 도달하는 신제품은 매우 드물다.

**So what:** 출시 1년 후 침투율 1% 이상을 달성한 신규 SKU 비중은 2024P6 4%에서 2026P6 3%로 감소했다.

## 선정 및 판단
원자료에서 반복적으로 중첩 임계값별 초과비율을 계산하고 코호트·분모를 통제해야 한다. 평균 성공률이 숨기는 높은 성과의 꼬리와 임계값별 감소를 읽는다. 새 임계값·코호트의 정렬과 좌표를 자동화한다.
질문: 신규 기능의 출시 건수보다 어떤 침투율 임계값을 성공 기준으로 잡아야 사업 가치와 연결될까?
후보: 침투율 기준, 달성 SKU 비중, 출시 코호트, SKU 출시량, 이익. 채택: 임계값(x), 달성 비중(y), 코호트(색). 나머지는 별도 질문.

## 데이터
Unit: % of new SKUs; 2024P6 and 2026P6; penetration = % sampled households purchasing within one year; denominator exact n unpublished; all 12 rates reported.

## 계산과 도형
For each period and threshold, value_pct = 100 × success_count / eligible_count when counts supplied; exclusive_pct = survival(t) − survival(next t); x = threshold_index + centered period offset.

## 시각 설계
- 임계값 오름차순, 두 코호트의 공통 축.
- 누적 초과확률과 상호배타적인 구간 비중을 구분.
- 공개 임계값을 그대로 표시하고 반복 생성에 필요한 단조성 검사를 포함.

## 재사용 data_recipe
1. 동일 관측창(출시 후 1년)에서 신규 SKU별 구매 가구 비율을 계산한다.
2. 코호트별 동일 유효 SKU 분모를 사용한다.
3. 각 임계값 이상의 SKU 수를 전체 코호트 SKU 수로 나누어 누적 초과비율을 계산한다.
4. 기간별 임계값 정렬, 단조 감소 및 동일 분모를 확인한 뒤 그룹 막대 좌표를 계산한다.

## 성립 조건·한계
- 임계값은 중첩된다. 구성비 막대처럼 합산하면 안 된다.
- 출시 시점·관측창·표본 정의가 같아야 한다. SKU별 원자료와 코호트 분모 미공개.
- 관측 변화가 혁신 투자 감소나 실패 원인을 입증하지 않는다.

## 대안
연속 임계값의 순위·꼬리 자체가 핵심이면 empirical survival curve가 적합하다. 여기서는 원본의 선택된 임계값 그룹 막대를 유지.

## 사용법
별도 폴더에 복사하여 data.csv와 config.json을 변경한다. `python chart.py --theme neutral --output neutral.png --geometry geometry.csv --dpi 200` 실행. 데이터와 도형을 별도로 검토한다.
