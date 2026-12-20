# Consulting Graph Template — 2026-12-21

신규 재현 3/3, 자체 원본 비교 통과 3/3, GitHub Bronze 적재 3/3. 누적 Bronze 143, Silver 0, Gold 0, 자체검증 76 (53.1%). 사용자 승인 없음.
준비 시작 03:16:45 KST, 로컬 검증 03:22:09, 독립 ZIP 검증 03:27:45. [Bronze commit](https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/1b2b9cc02ee20db444169f634b293c13bf1ec5d3).

## McKinsey
[The State of Fashion 2027 p.127](https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf#page=127) (2026-11-30). 2024→2025 EP 지수 91→97, fashion +7, luxury -1. 2026E 100–104. 누적 막대와 변화량 원으로 부문 기여를 설명한다. Trading 부문별 수익성 변화에 재사용. 4.57/5. PDF 스크린샷 p126 zero-based 직접 확인. 첫 변화는 2021–23 평균 대비, 전망 높이는 중앙값으로 표현. 최근 7일 자료 그래픽 접근 한계로 30일 확장.

## BCG
[AI consumer purchase journey Exhibit 4](https://www.bcg.com/publications/2026/how-consumers-use-ai-to-shop-and-buy) (2026-12-10). 13개 상품군에서 더 많은 브랜드 검토 응답 57–67%, 더 적은 브랜드 7–11%, AI 이용자/비이용자 가격 가치 인식 격차 1–34%p. 점과 막대의 두 패널로 분모·단위 구분. Agent 탐색 범위·결과 인식 비교에 활용. 4.57/5. 499×370 원본 직접 확인. 설문 12개 시장 13,189명, 상품군 675–1,785명, 가중치 미공개. 인과 추정 아님. 최근 7일 후보 정량 차트 부족·접근 제한으로 30일 확장.

## Bain
[2026 Holiday Shopping Trends](https://www.bain.com/insights/value-seekers-shopping-trends-holiday-2026-infographic/) (2026-12-11), [grocery panel](https://public.flourish.studio/visualisation/31041195/thumbnail). 2023–26 가치형 소매점 비중 변화(지출/방문/고객, %p): 저소득 3.9/4.4/1.6, 중저 3.9/4.9/1.4, 중고 4.4/5.6/1.4, 고소득 4.2/5.7/1.2. 방문 비중 증가가 모든 소득군에서 가장 큼. 그룹 막대. Agent별 실행량·사용자·비용 비중 비교에 활용. 4.71/5. NielsenIQ panel, 표본·가중치 미공개. 방문 비중이 구매빈도나 수익성 상승의 직접 증거 아님. 최근 7일 후보 접근 제한·중복으로 30일 확장.

## 검증과 한계
Python 3.13.5, matplotlib 3.10.8, pandas 2.2.3. Source/neutral 200dpi 이미지 6개, 두 차례 실행 후 직접 확인. 공개 CSV 숫자 셀 87개(동일 범위 상하한 반복 포함), 구조적 N/A 4개, 판독 추정 및 합성 0개. 단위 테스트 5/5, ZIP 독립 검증 5/5. 현행 원격 medallion.py SHA 일치, ingest/validate. Clone DNS 오류로 신규 묶음 격리 검증 및 기존 색인 병합. 신규 24개 파일 Git SHA 일치, 기존 1,223개 비색인 blob 보존. 원격 CI 단위 테스트 및 medallion 검사 성공, 전체 렌더 진행 중 [Actions](https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/50663094665). 전체 CI 완료 아님. ZIP 40개 파일, 747697 bytes, SHA256 0155ee9f7da3e6c68037c87267df9fcea6b437c2505961c1a4025203c1264d3d. Library ZIP upload AccessDeny; 다음 실행 접근 미확인. ZIP 색인은 당일 후보만 포함. Git의 전체 색인을 대체하지 않음. 원본 이미지·로고·폰트 미포함. 모든 신규 human_review=pending, training_eligible=false. Silver/Gold 승격·외부 학습 없음.
