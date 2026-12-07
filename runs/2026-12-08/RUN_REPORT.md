# Consulting Graph Template | 2026-12-08

시작 2026-12-08T03:10:41+09:00; 로컬 완료 2026-12-08T03:16:27.391812+09:00. 신규 3/3, 원본 비교 자체검증 3/3, 사용자 승인 0. 원격 main은 시작 기준 Bronze 116/Silver 0/Gold 0, 자체검증 49.

## mckinsey_fashion_spend_lifecycle_p39
의류 지출 증가 순응답은 치료기간 2~12개월 집단에서 +41%p로 가장 높고 18개월 이상에서는 +30%p이다.

Agent 이용 기간별 만족도 분포 및 순긍정 응답 비교. 상단 정량 패널만 재현, 하단 단계별 설명 및 원본 브래킷 생략, 제목·글꼴·여백 근사.

출처: https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf · PDF printed page 39 (zero-based page 38), stacked fashion spending panel · 2026-11-30
자체 충실도 4.57/5.

## bcg_car_buying_satisfaction_ex2
AI 이용 구매자의 단계별 만족도는 모든 표시 단계에서 높으며 격차는 재구매/충성도 단계 +5.6%p, 가격협상 +1.3%p이다.

Agent 이용/비이용 현업의 업무 단계별 만족도 및 격차 분석. 공개 수치 12개 보존, 6개 격차는 계산. 제목·글꼴·간격과 브래킷 근사. 원본은 화살촉 포함, 재현은 선 브래킷.

출처: https://www.bcg.com/publications/2026/ai-car-buying-buyer-frustration · Exhibit 2 · 2026-12-03
자체 충실도 4.57/5.

## bain_banking_roe_fig1
2025년 표시된 4개 ROE 계열은 2006년 고점보다 낮다. 미국권은 2025년 가장 높은 표시 계열이다.

산업/사업별 수익률 장기 추세와 구조 변화 구간 비교. 84개 값 모두 썸네일 픽셀 수동 판독. 축 y=424 at 0%, y=100 at 20%; 16.2px/pp; x=51+42.35*(year−2005). 보수적으로 모든 점 ±0.8pp. 정확한 원본 값과 인터랙티브 툴팁은 미확보. 국면 경계 2008/2013/2022. 제목·여백·색 근사.

출처: https://www.bain.com/insights/future-of-banking-strategy-for-ai-era/ · Figure 1 (Flourish 30542253) · 2026-11-12
자체 충실도 4.57/5.

## 검증 및 제외
McKinsey: 12월 1일 공급망 PDF 링크가 HTML을 반환하여 최근 30일로 확대, 11월 30일 PDF 신규 p39를 선정. BCG: 12월 3일 Exhibit 2 신규; 12월 4일 공장 비용 절감 표도 확인했으나 이번에는 비교 막대를 선정. Bain: 7일 내 확인한 소비/산업 AI 차트는 기존 적재와 중복; 30일로 확대하여 11월 12일 Figure 1을 선정. 84개 판독 추정값은 원문 수치가 아니다.

두 테마 6개 PNG, 200dpi. 3개 단위 테스트 및 세 묶음의 ingest/중복/revision/변조 검사 통과. 첫 시각 검사에서 McKinsey 레이블 잘림을 발견해 수정. 두 번째 출력 직접 확인. DNS 제한으로 전체 저장소 복제 불가: 원격 medallion.py 8개 관련 함수의 문자 길이와 FNV-1a 지문이 동일한 격리본을 사용했다. 기존 카탈로그와 병합/원격 게시·CI는 별도 확인 필요. Silver/Gold 승격 또는 학습 없음.
