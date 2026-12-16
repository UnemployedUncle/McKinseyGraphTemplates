# Consulting Graph Template | 2026-12-17

준비 시작 03:15:16, 로컬 ingest 완료 03:20:19, 독립 ZIP 검증 완료 03:26:31 (KST). 신규 3/3 재현·자체검증·Bronze 적재 성공. 누적 Bronze 131, Silver 0, Gold 0; 원본 재현 자체검증 통과 64. 사용자 승인 없음.

[적재 커밋](https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/e16962321382cd5c6c35f04061f741846dcbff7e) · [CI 실행](https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/49871547608)

## McKinsey — 경제적 이익 동인과 규모
[The State of Fashion 2027](https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf), 2026-11-30 게시. 인쇄 p128 오른쪽 패널 (PDF index127) 스크린샷 확인. McKinsey Global Fashion Index, 2024–2025. 매출 비중은 2025년.

| Segment | Revenue share % | Revenue growth % | Profitability change pp | Capital intensity change pp | EP index change |
|---|---:|---:|---:|---:|---:|
| Luxury | 16 | -0.3 | -0.3 | 0.2 | -2 |
| Affordable luxury | 1 | 15 | -0.2 | -0.9 | 1 |
| Premium/bridge | 26 | 3.7 | 0.4 | 0.1 | 2 |
| Mid-market | 45 | 4.8 | 0.1 | 0 | 3 |
| Value | 12 | 6.8 | 0.4 | 0.1 | 2 |

중가 시장의 경제적 이익 지수 변화가 +3으로 가장 높으며 매출 비중 45%. Bubble + colored matrix는 규모와 여러 동인을 동시에 비교한다. Trading 상품군별 이익 동인 비교에 재사용. 다른 단위의 지표 합산 금지, 정확한 가중치 미공개, 인과 해석 금지. 원 면적 스케일과 셀 명암 근사. 자체 4.57/5. [코드·데이터·분석](https://github.com/UnemployedUncle/McKinseyGraphTemplates/tree/e16962321382cd5c6c35f04061f741846dcbff7e/bronze/2026-12-17/mckinsey_fashion_ep_drivers_p128).

## BCG — AI 구매 여정
[How AI Is Reshaping the Consumer Purchase Journey](https://www.bcg.com/publications/2026/how-consumers-use-ai-to-shop-and-buy), 2026-12-10 게시. Exhibit 2 공식 499×295 이미지 확인. 2026 조사 13,189명(선진 8,862, 개발도상 4,327), 12개 시장.

| Stage | Developed % | Developing % |
|---|---:|---:|
| AI tried | 26 | 50 |
| Regular use | 15 | 36 |
| Recommendation purchase | 9 | 26 |

개발도상 시장에서 AI 추천 구매 26%, 선진 시장 9%. 동일 분모의 단계별 가로 막대와 조건부 비율 주석(58/72%, 60/72%)을 함께 표시. Agent 도입 병목의 업무별·조직별 분석에 적합. 반올림 공개값 기반 조건부 계산이며 종단 추적·인과 추정이 아님. 고해상도 원본 미확보, 각주 및 글꼴 근사. 자체 4.57/5. [코드·데이터·분석](https://github.com/UnemployedUncle/McKinseyGraphTemplates/tree/e16962321382cd5c6c35f04061f741846dcbff7e/bronze/2026-12-17/bcg_ai_shopping_market_funnel_ex2).

## Bain — 산업별 대형 M&A
[Look Back at M&A in 2026](https://www.bain.com/insights/looking-back-m-and-a-report-2027/), 2026-12-14 게시, [Figure 4](https://public.flourish.studio/story/3874589/thumbnail) 확인. Dealogic/Bain analysis, 각 연도 11월 15일까지 발표된 전략 거래. 명목 USD billion.

| Industry | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| Energy and natural resources | 487 | 561 | 719 |
| Technology | 266 | 486 | 610 |
| Industrials | 379 | 616 | 538 |
| Healthcare and life sciences | 230 | 306 | 423 |
| Financial services | 225 | 348 | 327 |
| Retail | 82 | 90 | 180 |
| Telecom | 114 | 150 | 120 |
| Consumer products | 103 | 159 | 108 |
| Media | 46 | 45 | 102 |

에너지·자원과 기술의 거래액 증가. Grouped stacked columns는 기간과 대형 거래 기여를 함께 비교한다. 27개 공개 총액, 27개 >$10B 거래 기여 판독 추정(각 ±$10B, 0~총액으로 제한), 기타 거래액=총액−추정 기여. 거래 금액·대형 계약 의존도 비교에 재사용. 정확한 구성값 미공개, 인터랙티브 기능 미복제. 자체 4.57/5. [코드·데이터·분석](https://github.com/UnemployedUncle/McKinseyGraphTemplates/tree/e16962321382cd5c6c35f04061f741846dcbff7e/bronze/2026-12-17/bain_ma_megadeal_industry_fig4).

## 검증 및 제한
공개값 58개, 판독값 27개, 합성 관측값 없음. 실제 source/neutral PNG 6개 200dpi 생성 및 직접 확인, 성공 렌더링 각 2회. 초기 McKinsey IndexError 및 제목-범례 겹침 수정. Python 3.13.5, matplotlib 3.10.8, pandas 2.2.3. 단위 검사 5/5, 패키지 독립 재실행 5/5, 현행 medallion.py로 격리 ingest/validate 및 중복·revision·변조 검사 성공. 초기 패키지 import가 생성한 __pycache__ 제거 및 바이트코드 차단 후 검증 성공. 원격 기존 128개 및 접근 가능한 과거 15개 record 대조. 신규 24개 blob SHA 로컬과 일치, 비색인 기존 1,119개 blob 보존. non-force 게시 및 원격 manifest 재조회. CI 단위 테스트와 전체 메달리온 검증 완료; 전체 렌더링 진행 중.

McKinsey 최근 7일 원본 SVGZ/PDF 접근 실패로 30일 확장, BCG 최근 Nigeria 후보 판독 어려워 제외. 전체 clone DNS 실패로 격리 스크립트 사용 후 기존 원격 색인 보존·병합. ZIP 41개 파일, 1,078,680 bytes; 해시 및 접근성 상태는 prepared.json 참조. Library 업로드 AccessDeny; 다음 실행에서 ZIP 접근 및 CI 상태 재확인 필요. ZIP의 색인은 당일 3개만 포함하므로 전체 원격 카탈로그를 대체하지 말 것. 과거 미적재 15건 미포함. 사용자 승인, Silver/Gold 승격, 학습 없음.
