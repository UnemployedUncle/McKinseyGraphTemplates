# mckinsey_fashion_ep_rank_p133

## 글 요지
2025년 경제적 이익 기준 상위 20개 기업을 비교한다. 상위 기업의 순위는 대체로 유지되었지만 일부 기업은 크게 상승했다. 이 순위는 매출 순위가 아니라 경제적 이익 순위다.

## So what
경제적 이익의 규모와 순위 변화는 별개의 정보이며 신규 진입 기업을 함께 표시하면 경쟁구도 변화를 파악할 수 있다.

## 비즈니스 질문과 시각 설계
원본 관찰: y=기업, x=경제적 이익 USD million, 공통 영점, 내림차순; 짙은 남색 막대와 신규 진입 연한 색, 우측 독립 순위 변화 열과 방향색. 재사용: 거래선별 수익 규모와 순위 이동.

## 공개 데이터와 기준
USD millions | FY2025; rank change relative to 2024. Source: McKinsey Global Fashion Index. FY-1 used when fiscal year ends before June.

## data_recipe
1. 동일 기준의 기업별 경제적 이익을 수집
2. 연도별 순위를 산출하고 전년 순위에서 현재 순위를 차감
3. 전년 상위 20위 밖 신규 진입 여부를 표시
4. 현재 경제적 이익 내림차순으로 표시

## 성립 조건과 한계
전체 모집단의 이익 분포 및 자본비용 계산법은 이 패널에 미공개. 전년 순위가 없는 기업에는 별도 표시 필요. FY 기준이 일부 다르며 인과 분석 불가.

## 사용 방법
`python chart.py --theme source --output source.png --dpi 200` 또는 neutral. CSV와 config를 별도 작업 폴더에서 수정한다.

## 출처
https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf
2026-11-30; PDF printed page 133 (zero-based page 132), right top-20 EP ranking panel
