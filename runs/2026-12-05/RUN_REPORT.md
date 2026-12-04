# Consulting Graph Template | 2026-12-05

신규 3/3, Bronze 110, Silver 0, Gold 0, 원본 비교 자체검증 43건(신규 3건).

시작 03:19:20 KST, 로컬 검증 완료 03:24:02 KST. GitHub 신규 Bronze 커밋: a22bfb27272ab44163383042c6cd373c216b88f5. Actions 마지막 조회: in_progress / 미확정 (https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/47397648189).

## Industrial Companies Are Struggling to Capture AI Returns · Snap Chart (Flourish 30772749)

게시일 2026-12-03; 수집일 2026-12-05; 조사기간 2026 survey, prior 24 months.

공식 출처: https://www.bain.com/insights/industrial-companies-are-struggling-to-capture-ai-returns-shap-chart/

산업 기업의 AI 지출 확대 계획에도 비용 절감 실적은 목표에 못 미치는 경우가 많다. IT 우선순위 경쟁과 성과 책임의 부재가 실행의 제약으로 지목된다. 반복 가능한 업무 프로세스에 AI를 연결하고 사업 성과를 검증하는 접근이 중요하다.

**So what:** 11% 이상 비용 절감을 목표로 한 응답 비중은 53.8%, 실제 달성 비중은 41.4%로 12.4%p 낮다.

재사용: Agent 도입의 목표 생산성 개선률과 실제 개선률을 구간별로 비교하고 목표-실적 격차를 진단한다.

표현: grouped_barh; 동일 기간·동일 절감률 분모로 목표 및 실적을 구간화한다. 목표와 실적 각각의 유효 응답자 기준으로 구간 비중을 구한다. 범주 순서를 절감률 구간의 의미 순서로 유지하고 막대를 나란히 표시한다. 11% 이상 구간은 별도로 합산하여 차이를 계산한다.

한계: 목표 및 실적 분포는 개별 회사의 목표 달성 여부를 알려주지 않는다. 같은 표본 여부와 무응답 처리 기준을 확인해야 한다. 공개 목표 합계 98.4%, 실적 94.3%로 100%와 다르며 원문에서 잔여 범주 설명을 확인하지 못했다. 정규화하거나 기타 값을 임의 보간하지 않는다. 11% 이상 합계는 33.1+17.4+3.3=53.8%, 29.8+8.3+3.3=41.4%.

자체평가 4.71/5, verified. 원본 직접 레이블 10개 보존. 제목 및 범례 배치와 글꼴 근사. 원본 그림 자체의 값 합계 차이는 보존하고 잔여값 미공개로 표시.

데이터·코드: [bain_industrial_ai_savings_snap](../../bronze/2026-12-05/bain_industrial_ai_savings_snap/)

## Winning the AI-First Banking Customer · Exhibit 1

게시일 2026-12-03; 수집일 2026-12-05; 조사기간 August–November 2026.

공식 출처: https://www.bcg.com/publications/2026/ai-retail-banking-customer-behavior

AI가 금융상품 탐색과 비교 방식에 변화를 준다. 국가별 사용 경험과 시도 의향은 서로 다르다. 금융기관은 AI 매개 고객 접점에서 상품 경쟁력과 가시성을 함께 고려해야 한다.

**So what:** 금융 의사결정에 GenAI를 사용한 비율은 브라질 59%, 벨기에 19%이며 모든 시장에서 추가 시도 의향 집단이 존재한다.

재사용: 지역별 Agent 사용률 및 아직 미사용이지만 사용 의향이 있는 잠재 사용자 규모를 비교한다.

표현: stacked_column; 국가별 유효 응답자 가운데 사용 경험자와 미사용·시도 의향자를 상호배타적으로 집계한다. 사용 경험 비중으로 내림차순 정렬하며 동률은 기존 표시 순서를 유지한다. 두 집단을 누적하고 직접 레이블을 표기한다.

한계: 미사용·시도 의향이 실제 이용으로 전환된다는 보장은 없다. 두 범주 합계가 100%일 필요는 없고 나머지 응답은 그래프에 표시하지 않는다. 국가별 조사 차이와 표본오차를 확인해야 한다. 전체 표본 가중 평균은 계산하지 않는다.

자체평가 4.71/5, verified. 공식 썸네일에서 직접 확인한 18개 숫자를 사용. 색상과 글꼴 근사, 제목과 범례 문구 단축. 개별 국가 표본 수 작은 글씨는 정확한 전사를 보류.

데이터·코드: [bcg_banking_ai_adoption_ex1](../../bronze/2026-12-05/bcg_banking_ai_adoption_ex1/)

## The State of Fashion 2027 · PDF printed page 13 (zero-based page 12), left sales volume and price panel

게시일 2026-11-30; 수집일 2026-12-05; 조사기간 Executive Survey 2026 and 2027; expectations for 2027.

공식 출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf

패션 경영진은 성장과 비용 압력을 동시에 고려한다. 가격 인상 여력이 제한되면서 재고와 상품 구성 개선이 중요해졌다. 원본 좌측 패널은 물량 및 가격 기대 분포를 전년 대비 변화와 연결한다.

**So what:** 2027년 매출 물량 증가 기대는 68%, 가격 인상 기대는 66%이며, 가격 동결 응답은 전년 대비 9%p 증가했다.

재사용: Trading 제품별 판매량·판매단가 전망 설문을 비교하거나 매출 성장 전략과 가격 전가 가능성을 진단한다.

표현: grouped_barh; 동일한 변화 구간으로 물량·가격 전망을 분류하고, 질문별 유효 응답자 수로 나눈다. 전년도 조사 동일 구간 비중을 차감하여 %p 변화를 계산한다. 구간 순서는 성장률 크기대로 고정하고 수치와 변화 열을 함께 제시한다.

한계: 서로 다른 두 질문의 주변 분포이며 동일 개인의 물량·가격 조합이나 실제 성장률을 추정할 수 없다. 응답 기준과 표본 구성이 동일해야 전년 비교가 가능하다. 물량 합계 99%는 반올림을 보존한다. 가격 인상 기대는 20+46=66%, 물량은 27+41=68%.

자체평가 4.71/5, verified. 원본 좌측 정량 패널만 재현. 본문과 오른쪽 별도 순위 패널 제외. 제목을 새로 작성했으며 폰트·정확한 막대 간격은 근사.

데이터·코드: [mckinsey_fashion_price_volume_p13](../../bronze/2026-12-05/mckinsey_fashion_price_volume_p13/)

## 실제 검증

- Source·Neutral 6개 PNG 200dpi, 각각 두 번 렌더링 및 직접 확인.
- 격리 단위 테스트 6/6 성공. 원격 medallion.py 함수 8개 지문 일치, ingest/catalog 실행으로 신규 행 생성; 기존 원격 107개 행 보존 병합. 전체 저장소 로컬 복제는 DNS 제한으로 수행하지 못함.
- 구성 SHA256 21/21, payload 3/3, 원격 blob 24/24 일치. 카탈로그와 JSONL 110개 행 일치.
- ZIP Consulting_Graph_Template_2026-12-05_PREPARED.zip, 741774 bytes, 33 files, SHA256 9648ecfbdf9d8e739cf1e06c6e93130bd5f5ddc35958414f7221fc56218b23fc. 사용자 Library에 저장하고 목록 확인.
- 세 회사 모두 최근 7일 이내 적격 자료 확보. McKinsey 12월 1일 공급망 PDF는 HTML 반환으로 제외하고 11월 30일 보고서의 별도 패널 선정.
- human_review=pending; training_eligible=false. Silver/Gold 승격·모델 학습 없음.
