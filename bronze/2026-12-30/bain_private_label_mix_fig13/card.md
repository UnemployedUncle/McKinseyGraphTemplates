# Private label market share vs retailer penetration

**원문 요지 (사실):** 중국 FMCG 자체브랜드 시장은 2024년 3분기 누적부터 2026년 동기간까지 크게 확대되었다. 소매업체별 시장 내 비중과 각 업체의 자체브랜드 침투율은 서로 다른 속도로 변했다. 시장 선두 Sam’s Club의 점유율은 감소했지만 전체 시장은 성장했다.

**So what (해석):** 채널 투자 판단 시 시장 점유율의 감소를 매출 감소로 혼동하지 말고 전체 시장 규모와 업체 자체 매출 내 침투율을 구별해야 한다.

- 원본: [Bain China Shopper Report 2026 Vol.2](https://www.bain.cn/pdfs/202612111127251677.pdf), Figure 13, printed p.17, zero-based PDF page 18. 공식 게시 2026-12-10, 수집 2026-12-30. Worldpanel by Numerator, Bain analysis; 2024/25/26 Q3 YTD, 중국 도시 FMCG 자체브랜드 판매, RMB million; 세부 표본과 가중치 미공개.
- 판단 질문: 시장 확대 중 어느 업체가 점유율과 자체브랜드 전략을 동시에 강화하는가?
- 후보 축: period(시간), market share(경쟁 위치), market total(절대 금액), own-sales penetration(업체 전략), absolute sales(파생 규모). 채택: 기간·시장 구성비·업체 자체 침투율, 시장 총액은 주석. 동일 높이 100% 막대, 업체별 일관 색상, 기간별 점유율 순위, Other 상단; 오른쪽 수치표는 마지막 막대 중심 좌표로 연결된다.
- 선택 이유: 기간별 순위·정규화·막대 및 표의 위치를 손으로 반복하기 어렵다. 시장 규모를 표시하지 않는 구성비만 보면 절대 성장의 반대 방향을 놓친다. 코드로 정렬과 누적좌표, 오른쪽 표 위치가 자동 변경된다.

| latest retailer | market share | bottom/height/midpoint | own penetration 2024→26 | derived amount RMB m | 판단 |
|---|---:|---|---|---:|---|
| Sam’s Club | 31% | 0/31/15.5 | 33→34% | 11222.31 | 선두, 침투율 소폭 상승 |
| Freshippo | 23% | 31/23/42.5 | 28→44% | 8326.23 | 침투 확대 |
| Walmart | 12% | 54/12/60 | 1→22% | 4344.12 | 침투 +21%p |
| Pangdonglai | 6% | 66/6/69 | 9→28% | 2172.06 | 침투 확대 |
| Xiaoxiang | 3% | 72/3/73.5 | 5→20% | 1086.03 | 침투 확대 |
| Other | 25% | 75/25/87.5 | missing | 9050.25 | 합산 분류 |

전체 시장 13,924→21,566→36,201 RMB m, 공개 CAGR 61%, 계산 CAGR 약 61.2%. Sam’s Club 공개 점유율 43→31%, 단순 금액 추정 5,987.32→11,222.31 RMB m (+87.4%). 2024 합계 101%이므로 표시 높이만 정규화; 정규화 금액 5,928.04 RMB m(2024 Sam’s Club) 역시 추정이며 원자료가 아니다. 누락 업체는 0으로 처리하지 않는다. 시장점유율의 분모는 전체 자체브랜드 시장, 침투율의 분모는 각 업체 전체 판매; 비율을 직접 빼거나 곱하면 안 된다.

## data_recipe
1. 기간별 시장 총액과 업체별 구성비, 최신 업체의 동일 범위 시작/종료 자체 침투율을 수집. 2. `sort_values(['x','other','share_pct'],...)`로 기간별 내림차순 정렬, Other 끝 고정. 3. `height=100*share_pct/sum(share_pct)`로 표시 높이, `bottom=cumsum-height`, `midpoint=bottom+height/2`. 4. `amount_rmb_m_derived=share_pct/100*total_rmb_m`은 공개 반올림 기반 추정; normalized derived는 합계 일치용 별도 가정. 5. 최신 midpoint로 오른쪽 표를 정렬, 공통 색으로 연결. 6. 신규 데이터는 `growth_mode=derived`로 전환, periods/year_span/colors 설정 및 CSV 변경 후 실행.

성립 조건: 동일 시장/채널/기간 정의, 업체 정의 일관, 구성비 합계 반올림 범위. 데이터가 시장 성장 기여액을 직접 설명해야 한다면 별도 absolute waterfall이 적합; 여기서는 원본 100% 막대를 변경하지 않았다. 수익성·마진·증분 매출 인과는 미확인. 누락 비중이 큰 경우 Other 분해 필요.

```sh
pip install -r requirements.txt
python chart.py --theme neutral --output neutral.png --geometry geometry.csv --dpi 200
```
