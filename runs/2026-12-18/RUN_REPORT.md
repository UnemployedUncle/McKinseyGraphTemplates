# Consulting Graph Template — 2026-12-18

Bronze 3/3, 원본 자체검증 3/3 (각 4.57/5), 원격 누적 Bronze 134 / Silver 0 / Gold 0 / 자체검증 67. 사용자 승인과 별개. 시작 03:13:38, 로컬 검증 완료 03:20:24, 독립 ZIP 검증 완료 03:32:35 KST.

[Bronze commit](https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/000a904a655865e8e885d827f060cb8081684352) · [CI](https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/50126932009)

## McKinsey — 수익성·변화·규모의 결합
2026-11-30 The State of Fashion 2027, 인쇄 p.130 우측 패널 스크린샷 직접 확인. Luxury 16%, 25.4→22.2→21.8% EBITA; Affordable luxury 1%, 13.3→13.4→13.2%; Premium/bridge 26%, 9.8→9.2→9.7%; Mid-market 45%, 10.4→11.0→11.1%; Value 12%, 10.3→11.2→11.6%. 2025 산업 평균 12.6%. 매출 비중 45%의 중가 시장은 2023년 대비 +0.7%p 개선됐지만 평균보다 낮다. Grouped horizontal bar + revenue bubble + margin change callout, 공통 영점 및 산업 평균. Trading 상품군별 EBITA·매출비중·개선폭에 재사용. MGFI 기반; 세부 표본 및 가중치 미공개. 공개 CSV 26개, Inditex 제외 주석 +0.6pp 별도 보존. 원 크기와 글꼴 근사. 최근 7일 MGI SVGZ/PDF 접근 제한으로 30일 적용.
https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf#page=130

## BCG — 공급·수요 전망과 부족량
2026-12-14 Managing the Memory Shortage in the Age of AI, Exhibit 2 공식 499×323 이미지 직접 확인. Gartner·BCG 분석, million GB. 1Q26~4Q27 공개 갭 -690,-800,-940,-930,-840,-750,-290,-80. 3Q26 최대 부족 9.4억 GB, 4Q27 0.8억 GB로 축소 전망. 두 선과 상단 양/음 갭 주석, 공통 축, 전망 괄호. Trading 공급/수요 전망에 재사용. 공개 갭 20개와 판독 기반 40개; 수요선 판독 및 공급=추정 수요+공개 갭. ±300 million GB는 판독 범위이며 예측 신뢰구간 아님. 원시 값 및 모델 미공개.
https://www.bcg.com/publications/2026/dram-memory-chip-shortage-response

## Bain — 지역별 거래액과 출발지 구성
2026-12-14 Look Back at M&A in 2026, Figure 2 공식 썸네일 확인. Dealogic, 각 연도 11월 15일까지의 발표 전략 거래 USD billion. 2024/25/26: US 944/1369/1704; EMEA 509/649/857; APAC 492/744/628; Americas ex US 143/219/224. US·EMEA 대상 거래 증가, APAC 감소. Grouped stacked column, 공통 영점과 총액 레이블, 5개 출발지 색. Trading 대상 지역/공급처별 계약액과 지역 의존도에 재사용. 공개 총액 12개, 세부 60개 추정 ±20 USD billion, 미세 구간 0 근사 가능성. 거래 완료 실적이나 수익성이 아님. 인터랙션 제외.
https://www.bain.com/insights/looking-back-m-and-a-report-2027/
https://public.flourish.studio/visualisation/31129609/thumbnail

## 검증
CSV 공개값 58, 판독 기반 100, 합성 0. Source/neutral PNG 6개 200dpi 실제 생성 및 직접 확인. Python 3.13.5, matplotlib 3.10.8, pandas 2.2.3. McKinsey/BCG 2회, Bain 3회. 초기 Bain 반올림 잔차 -0.1 문제 수정 후 전체 5/5 및 압축 해제 독립 테스트 5/5 통과. 원격 script blob SHA 일치, ingest/validate 실제 수행. 기존 원격 131개 및 접근 가능한 이전 ZIP record 15개 대조. 신규 파일 24개 SHA 일치, 기존 비색인 1145개 보존. 원격 카탈로그·manifest 재조회. 전체 clone DNS 실패; 신규 격리 색인을 기존 원격 색인에 병합. CI 전체 메달리온 검사 성공, render_all 진행 중. Library ZIP 업로드 AccessDeny. ZIP 40개, 911233 bytes, SHA256 ea82281bf1529824866b5858fa6802d0c1bd6f868be457e8a8bcdec94340e785; ZIP 당일 카탈로그는 원격 전체 카탈로그 대체 금지. 코드·데이터·분석 및 이 기록은 GitHub에 저장되며 다음 전달에서 이미지와 ZIP 접근성 확인 필요. 기존 미적재 15개 제외. human_review=pending, training_eligible=false. 승격 및 재학습 없음.
