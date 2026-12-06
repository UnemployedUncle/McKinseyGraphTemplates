# Consulting Graph Template — 2026-12-07

신규 3/3건, Bronze 116, Silver 0, Gold 0, 원본 재현 자체검증 49건(신규 3). 사용자 승인 없음. 실행 시작 03:18:30 KST(작업 환경 확인 03:19:10), 신규 파일·manifest 검증 03:25:07, 원격 신규 Bronze 커밋 `6063ecc43b8623f601247c8162c3a2e1f4ce66cc` 확인. 기존 113개 행 보존. 원본 재현 자체점수는 세 차트 모두 4.57/5. Source/Neutral 각각 200dpi.

## McKinsey — 도시·제품군별 점포 출점 강도
- [공식 보고서 PDF](https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf), 2026-11-30, 인쇄 p.21 좌측 패널. PDF 실제 스크린샷 확인. 최근 7일 범위(12월 7일 기준 11월 30일 포함).
- Dallas와 Houston 모두 인구 성장 배수 2.3×이나 Dallas 럭셔리 출점 강도는 상위 10개 도시 평균의 1.5배 초과, Houston은 평균 미만. 도시별·제품군별 차별화된 전략 필요. 10개 도시, 공개 숫자 30개와 색 범주 30개를 보존. 정확한 출점율은 미공개.
- Categorical heatmap + numeric columns: 인구 순서, 세 가지 범주 색상 고정, 인구·소득 지표를 별도 숫자로 표시. 범주 색을 연속값으로 취급하지 않음. 소득 명목/실질과 세부 산식 미확인. 약 200개 보고된 출점 사례(2023.1–2026.10), 전수조사가 아님. 인구 CAGR은 2023–26 도시 대비 2023–25 미국 CAGR.
- 재사용: 지역별·제품군별 거래 강도와 시장 성장·구매력 비교. 신규 Trade 보고서 후보의 인터랙티브 차트가 직접 판독되지 않아 PDF 대체. 원본 좌측 정량 패널만 재현. 글꼴·제목·범례 위치·여백 근사.
- [Bronze](https://github.com/UnemployedUncle/McKinseyGraphTemplates/tree/main/bronze/2026-12-07/mckinsey_fashion_store_openings_p21)

## BCG — 자동차 구매 과정의 AI 활용 편중
- [공식 원문](https://www.bcg.com/publications/2026/ai-car-buying-buyer-frustration), 2026-12-03, Exhibit 1. 원본 Exhibit 이미지 직접 확인.
- 모델/기능/제원 비교 44.1%, 가격/비용 비교 31.1%, 일반 정보 조사 17.0%, 리뷰/신뢰도 14.1%, 판매점/서비스 8.4%, 내비게이션/음성/차량 내 사용 5.1%, 금융/대출 3.3%, 기타/모호 7.9%. 공개값 8개. 금융은 가장 적게 언급된 명시적 활용 목적.
- Ranked horizontal bar + targeted highlight: 0 기준, 동일 비율 축, 초록색 기본, 금융만 주황색, 기타 회색·마지막. AI 활용 구매자 n=952, 자유응답 코딩·복수 언급 가능; 전체 구매자 조사 3,070명(독일·영국·미국). 합계 100%로 정규화하지 않음. 낮은 이용률은 미충족 수요나 개선 ROI가 아님.
- 재사용: 기능별 Agent 이용률 비교에서 중요한 저이용 업무를 강조. 제목·범주·폰트·여백 근사.
- [Bronze](https://github.com/UnemployedUncle/McKinseyGraphTemplates/tree/main/bronze/2026-12-07/bcg_car_buying_ai_use_ex1)

## Bain — LNG 공급능력과 수요 전망
- [공식 원문](https://www.bain.com/insights/lng-glut-how-to-win-when-trading-gets-crowded/), 2026-11-18, Figure 1, [원본 도형](https://public.flourish.studio/visualisation/30749363/thumbnail). 최근 7일 후보는 이미 적재된 차트가 있어 30일 범위로 확장. 같은 기사 Figure 2는 기존에 존재하나 Figure 1은 신규. 
- 공급능력을 운영 중(오프라인 포함), 건설 중, 계획(미승인)으로 나누고 동일 축에 수요선을 표현. 2030~2034년 확정 용량 가동률 75% 미만이라는 원문의 공급 과잉 시나리오를 밴드로 표시. 2030년 운영 약 565, 건설 약 170, 계획 약 35, 수요 약 545 Mtpa. 2034년 각각 560, 250, 300, 605 Mtpa. 원문 밴드는 자체 재계산으로 확정한 구간이 아님.
- 44개 값 모두 digitized_estimate, 정확한 수치 레이블 없음. 원본 1000×558 픽셀에서 영점 y=524, 200 Mtpa당 약 66px, 각 경계 차이를 0.33px/Mtpa로 나누고 5 Mtpa 단위 반올림. 단일 경계 ±10 Mtpa, 차분 구간 ±15 Mtpa의 보수적 판독 오차. 0은 시각적 부재. 수요/확정용량 비율은 근사상 2026년 90.8%, 2030년 74.1%, 2034년 74.7%; 판독오차가 임계치를 넘길 수 있어 실제 가동률로 해석하지 않음. GIIGNL, Bain Intersect, Bain 분석. 미래 확정치 아님.
- 재사용: Trading 제품군별 공급·수요 시나리오와 공급 과잉 구간 판단. 스택+수요선+밴드 구조 유지, 색상·레이블·범례 위치·여백 근사.
- [Bronze](https://github.com/UnemployedUncle/McKinseyGraphTemplates/tree/main/bronze/2026-12-07/bain_lng_capacity_demand_fig1)

## 검증·게시
- Python, matplotlib, pandas 실제 실행; source/neutral PNG 6개 200dpi, 1차 렌더링 후 6개 직접 시각 검사; 세 차트 7항목 평가 평균 4.57. McKinsey·BCG 5/5/5/5/4/4/4, Bain 5/4/5/5/5/4/4. 원본 픽셀 동일성 또는 사용자 승인과는 별개.
- 격리 단위테스트 5/5 및 Bronze 경로 재실행 5/5 통과. 원격 medallion.py의 관련 함수 8개와 격리본 문자 길이·FNV-1a 지문이 일치. 해당 ingest/catalog로 신규 manifest 및 카탈로그 행 생성. 파일 SHA256 21개, payload 3개 검증. 로컬 DNS 제한으로 전체 clone 검증 불가; 기존 원격 카탈로그 113개를 보존 병합. 원격 Git tree에서 신규 blob SHA 24/24 일치. 원격 main 재조회, manifest 3개와 payload 일치, index 및 JSONL 116행 완전 일치, README 전체 116개 경로 존재.
- main HEAD의 tree 기반 신규 파일만 추가, 기존 HEAD 부모, expected_sha 및 force=false로 갱신. 기존 Silver/Gold 변경 없음. 사용자 승인·재학습·새 예약 없음.
- [신규 커밋](https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/6063ecc43b8623f601247c8162c3a2e1f4ce66cc) · [Actions](https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/47685211493). 패키지 작성 시 CI 진행 중; 단위 테스트·메달리온 검사 완료 성공, 전체 렌더링/아티팩트는 미확정. 다음 전달 시 실제 상태 재조회.

추가 확인: ZIP 37개 파일, 1,042,179 bytes, SHA256 `117d40fffd6ff6f680f438b77f4e147a479b5cb7adfc12498b15f10e17b1b96a`; 실제 압축 해제 후 단위 테스트 5/5 통과. Library 저장 및 목록 재조회 성공. 준비 기록 작성 시 Actions in_progress / 미확정.
