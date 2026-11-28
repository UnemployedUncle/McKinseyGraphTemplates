# Consulting Graph Template — 2026-11-29

- 시작: 2026-11-29 03:10:20 KST. 로컬 검증 및 원격 Bronze 재조회 완료: 03:18:10 KST.
- 신규 2/3 (Bain, BCG); 누적 Bronze 95, Silver 0, Gold 0; 원본 재현 자체검증 28 (오늘 2). 자체검증과 사용자 승인 별개.
- 원격 적재 커밋: [036fce0cb1ce9fe8e59058e944cca477d7fcc209](https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/036fce0cb1ce9fe8e59058e944cca477d7fcc209). 부모 adc4c499c00afcea306da073d7f803df1ec83f62; expected_sha와 force=false로 업데이트. 원격 tree의 신규 16/16 Git blob SHA 및 manifest 2/2 본문 일치. 95행 원격 catalog/JSONL 일치. 기존 93개 행, Silver/Gold 유지.

## 1. Bain — 디지털 경험 상대 벤치마킹
[공식 보고서](https://www.bain.com/insights/in-us-healthcare-consumer-loyalty-is-up-for-grabs-us-front-line-of-healthcare-2026/), 2026-11-16, Figure 4. 최근 7일 내 적격 후보 미확보로 30일 확대. 미국 소비자 500명, 2026년 6월 조사.

다른 산업 대비 의료 디지털 경험이 뒤처짐 32%, 동등 48%, 앞섬 15%, 미사용 6%. 동등/우위 합계 63%는 본문에도 공개된 값이며 표시값 합은 101% (반올림). 원본은 의미 순서의 가로 막대, 회색과 빨강으로 동등·우위를 강조, 막대 끝 수치, 범례 없음. 개선 사각지대가 남아 있으므로 상대적 경험 수준과 미사용자를 분리 측정한다. Agent 도입의 기존 시스템 대비 경험 평가에 재사용 가능. 실제 만족도나 인과적 개선 효과는 측정하지 않는다.

[Bronze](https://github.com/UnemployedUncle/McKinseyGraphTemplates/tree/main/bronze/2026-11-29/bain_healthcare_digital_benchmark_fig4). 원본 Flourish thumbnail 직접 확인. source/neutral 각각 2000×602px, 200dpi. 2차 렌더링에서 레이블 여백 개선. 자체 4.71/5 (5,5,5,5,5,4,4), verified. 글꼴·레이블 표현·여백 근사, 인터랙티브 기능 제외.

## 2. BCG — 생산성 시나리오별 제조 고용 변화 브리지
[공식 보고서](https://www.bcg.com/publications/2026/ai-automation-reshape-manufacturing), 2026-11-23, Exhibit 5. 기준 2025년 세계 제조 부가가치 고정 재배치 모델. 서유럽 직접 23.4m, 간접 18.7m, 총 42.1m. 생산성 개선 없음 27.6m; 2.5배 개선 34.9m; 5배 개선 40.0m; 경제 전반 추가 효과 0–5m 포함 40–45m. 시나리오의 순 MVA 이전 변화 -991/+464/+1199 USD bn. 공개된 gross/net 변화와 독립 소계 보존. 소계에 0.1m 반올림 차이, +13–18m 주석은 표시 끝값의 차이 12.4–17.4m와 일치하지 않아 원문 그대로 기록. 불확실성 범위는 통계 신뢰구간 아님. 미래 특정 시점 예측 아님.

직접 노동절감과 생산 경쟁력에 따른 보호·창출 효과를 한 차트에서 구분하는 waterfall. 기준과 시나리오 소계를 명시하고 이전 시나리오 대비 gross/net 변화와 별도 단위의 MVA를 구분한다. Agent 도입에 따른 FTE 절약과 성장·신규업무 수요의 상쇄 효과에 응용 가능. 원본 499×353 공식 도형 직접 확인. source/neutral 각각 2800×1980px, 200dpi. 2차에서 MVA 배지 겹침 제거. 자체 4.57/5 (5,5,5,5,4,4,4), verified. 글꼴·주석 박스·여백 근사, 최종 범위의 상단은 반투명으로 표현. 상세 모형 계수 미공개.

[Bronze](https://github.com/UnemployedUncle/McKinseyGraphTemplates/tree/main/bronze/2026-11-29/bcg_western_europe_jobs_waterfall_ex5).

## 3. McKinsey — 제외
7일→30일 범위에서 확인. AI economics 최근 기사/Chart of the Week 등 SVGZ 접근 제한; 11월 Investing PDF 스크린샷은 크기 제한, 원글 6월 자료; AI-enabled risk PDF의 정량 Exhibit 1은 카탈로그에 이미 있고 Exhibit 2는 정량 차트가 아닌 운영모형. 은행 AI PDF의 정량 Exhibit 1/2/3은 기존 적재. 신규 적격 원본 미확보로 임의 대체하지 않음.

## 실행 및 검증
Python 3.13.5, matplotlib 3.10.8. 두 차트 두 테마 각각 실제 2회 실행 후 4개 최종 PNG 육안 확인. 격리 단위 테스트 5/5 통과(의미/반올림, provenance, 재사용, PNG, revision 및 변조). 원격 medallion.py 함수 8개와 격리 로컬 함수 SHA256 정확히 일치, ingest/catalog 실행. 저장소 전체 clone은 컨테이너 네트워크 제한으로 불가하여 신규 묶음만 격리 검증하고 기존 카탈로그를 보존하여 합쳤다. 14/14 파일 SHA256, 2/2 payload SHA256 일치. [CI run 46175066211](https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/46175066211) 조회 당시 in_progress, 완료 성공은 미확정.

두 신규 묶음 human_review=pending, training_eligible=false. 원본 이미지 및 로고 미저장. 승인·승격·재학습 없음.
