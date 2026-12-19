# Consulting Graph Template | 2026-12-20 준비 기록

신규 3/3, 원본 자체검증 3/3, Bronze 원격 적재 3/3. 누적 Bronze 140 / Silver 0 / Gold 0 / 원본 자체검증 73. 준비 시작 03:13:32 KST, 로컬 ingest 완료 03:18:24, 독립 ZIP 검증 완료 03:27:06. 사용자 검수 없음.

## McKinsey — 순위와 규모를 결합한 경쟁 구도

2026-11-30 The State of Fashion 2027 인쇄 p.133 우측 패널. 2025년 EP 상위 20개 기업: Inditex 6,050, Hermès 4,719, LVMH 4,469 (USD million). Adidas +27위, Laopu Gold +32위 신규 진입. 절대 이익 막대와 독립 순위 변화 열, 신규 진입 강조 결합. 거래선별 이익 순위에 재사용. 전체 이익 분포 및 세부 EP 산식 미공개. 정량 패널만 재현. 자체점수 4.71/5. 최근 7일 원본 그래픽 접근 제한으로 30일 범위. [공식 PDF](https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf#page=133)

## BCG — 추천 신뢰와 실행 위임 신뢰 사이의 격차

2026-12-10 How AI Is Reshaping the Consumer Purchase Journey Exhibit 5. AI 쇼핑 이용자 추천 신뢰 52%, 실행 위임 신뢰 39%로 13%p 차이. 세대·소득별 horizontal dumbbell chart. Agent 추천 수용과 실행 권한 위임 의향 비교에 재사용. 소비자 전체 조사 13,189명, AI 사용자 및 세부집단 유효 표본 미공개. 행동·인과효과 아님. 원본 499×354, 세부 디자인 근사. 자체점수 4.57/5. 최신 후보는 개념도 또는 그래프 접근 한계로 30일 범위. [공식 보고서](https://www.bcg.com/publications/2026/how-consumers-use-ai-to-shop-and-buy)

## Bain — 거래 유형별 장기 M&A 규모와 전망

2026-12-14 Look Back at M&A in 2026 Figure 1, deal value view. 2026년 연간 전망 5.6조 USD, 11월 15일까지 전년 동기 대비 전체 +16%, VC +143%, 금융 투자자 −20%, 전략적 +14%. 유형별 누적 막대와 전망 잔여 구간, 총액·YTD 콜아웃. Trading 거래 유형별 금액과 전망에 재사용. 공개 연간 총액 20개, YTD 콜아웃 4개, 세부 구간 61개 도형 판독 추정값 ±0.12조 USD, 전망 없는 19개 구조적 0. 오차는 통계 신뢰구간 아님. 거래 건수 탭 미재현. 자체점수 4.57/5. 최근 7일 적격 자료. [공식 보고서](https://www.bain.com/insights/looking-back-m-and-a-report-2027/) · [원본](https://public.flourish.studio/visualisation/30932623/thumbnail)

## 검증과 보존

Python 3.13.5 / matplotlib 3.10.8 / pandas 2.2.3. 각 차트 source/neutral 200dpi 두 차례 렌더링 후 시각 확인. 로컬 5/5, 독립 압축 해제 테스트 5/5. 원격과 동일한 medallion.py SHA1 ff0e1bc76f3b29732134f4e82cea29adb30fc788로 ingest/validate. 전체 clone DNS 실패로 격리된 신규 색인을 기존 원격 색인과 병합. 기존 비색인 파일 1197개 보존. 24/24 신규 blob 정확히 일치, 3/3 manifest와 HEAD 및 카탈로그 재조회. 모든 신규 Bronze human_review=pending, training_eligible=false. 원본 이미지, 로고, 폰트, 사내 자료를 저장하지 않음.

[Bronze 커밋](https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/28f3f3da5f8f35d42f932349d597f2aa44b0f477) · [CI](https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/50523431971) — 단위 테스트 및 전체 메달리온 검사 성공, 렌더링 진행 중 마지막 조회. ZIP 41개, 880422 bytes, SHA256 d99ffca1603833a156775da14b202290ee71026f214055163fa5b28075bf64d6. Library 업로드 오류, 다음 실행 접근성 미확인. ZIP 색인은 당일 3건 전용. 기존 미적재 후보 15건 미포함. 준비 완료와 전달 완료는 구분.
