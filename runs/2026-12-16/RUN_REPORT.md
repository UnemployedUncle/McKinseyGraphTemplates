# Consulting Graph Template — 2026-12-16

신규 3/3건 재현 및 원본 자체 비교 통과, GitHub Bronze 3건 적재. 누적 Bronze 128, Silver 0, Gold 0, 원본 자체검증 61. 시작 03:13:27, 로컬 검증 03:18:04, ZIP 확정 03:25:41 (KST). 신규 커밋 97bfe6d684a4752ce5d5d52f739742527d10efd3. 원격 HEAD, 카탈로그, 3개 manifest 재조회 확인. 새 파일 24/24 Git blob SHA 일치, 기존 비색인 파일 1,093개 보존. 기존 125개 카탈로그 항목과 JSONL 보존.

## McKinsey
2026-11-30, The State of Fashion 2027, PDF 인쇄 p.126 우측. 경제적 이익 지수 2021~2025: 100, 95, 100, 91, 97; 2026E 100–104. EBITA margin 12.6% (2025), 12.7–12.9% (2026E). 자본비용 차감 후 수익성 추세와 전망 범위를 비교하는 템플릿. 표본 368개 상장사. 7일 후보 SVG/PDF 접근 실패로 30일 범위 확장. [원문](https://www.mckinsey.com/industries/retail/our-insights/state-of-fashion). 자체 4.57/5.

## BCG
2026-12-14, DRAM shortage response, Exhibit 1. 데이터 처리 DRAM 비중 2024년 44%, 2030년 전망 59%. 통신 -11%p, 소비자 -6%p, 자동차/산업 +1%p(원문 공개 그룹 변화). 7개 기간×8개 구성비, 2026~2030 전망. 반올림 합계 차이: 막대 높이만 정규화, 공개 수치 보존. 수요 용도별 믹스 재사용. Gartner, BCG analysis. 공식 499×298 도형 직접 확인, 고해상도 접근 실패. [원문](https://www.bcg.com/publications/2026/dram-memory-chip-shortage-response). 자체 4.57/5.

## Bain
2026-12-14, Look Back at M&A in 2026, Figure 5. 2026-01-01~11-15 AI 관련 전략적 발표 거래 240건, $466bn. 인프라 건수 57%, 금액 70%. 전체 전략적 거래 대비 건수 5%, 금액 14%. 원문 미표시 네 구간은 388px 막대 판독(±1%p)으로 4%, 2%, 6%, 1% 추정. 건수와 금액 분모 분리. Dealogic, Bain analysis. [원문](https://www.bain.com/insights/looking-back-m-and-a-report-2027/) · [도형](https://public.flourish.studio/visualisation/30911003/thumbnail). 자체 4.57/5.

## 검증과 제한
Python 3.13.5, matplotlib 3.10.8, pandas 2.2.3, numpy 2.3.5. 최종 6 PNG 200dpi 직접 확인, 3회 렌더링 반복, 단위 테스트 5/5, 실제 medallion ingest/validate/revision/tamper 테스트 통과. 현재 원격 스크립트 blob ff0e1bc76f3b29732134f4e82cea29adb30fc788과 로컬 동일. DNS 때문에 전체 clone 불가; 격리 스크립트로 새 색인을 생성하고 원격 기존 색인을 보존 병합. 최초 JSONL 바이트 대조에서 숫자 포맷 차이로 중단했고 이후 의미 일치 검사 후 기존 바이트를 그대로 보존. CI [49614473905](https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/49614473905) 단위 테스트 및 전체 메달리온 검사 성공, 전체 렌더링 진행 중. Library ZIP 업로드 AccessDeny 실패. 과거 15건 미적재 후보는 제외. 원문 제목 대신 차트별 요약 제목 사용, McKinsey 지표 자체 변경은 코드 일부 수정 필요. 모든 신규 후보 human_review=pending, training_eligible=false. 승인 또는 승격 수행 없음.

ZIP의 catalog/ 및 dataset/은 격리된 신규 3건 색인으로, 원격 전체 카탈로그 대체 금지.
