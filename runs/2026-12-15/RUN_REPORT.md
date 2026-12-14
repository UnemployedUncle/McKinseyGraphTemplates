# Consulting Graph Template — 2026-12-15

준비 시작 03:18:05 KST, 로컬 묶음 검증 03:23:17 KST, 패키지 재실행 검사 03:31:07 KST, ZIP 검증 03:31:52 KST. 신규 Bronze 3/3, 원본 비교 자체검증 3/3, 누적 Bronze 125 / Silver 0 / Gold 0, 원본 비교 자체검증 누적 58. 사용자 승인은 없음.

## McKinsey — 투자자가 우선시하는 가치제안
- [The State of Fashion 2027](https://www.mckinsey.com/industries/retail/our-insights/state-of-fashion), 2026-11-30, PDF 인쇄 p.120 오른쪽 패널(제로 기반 119). [공식 PDF](https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf#page=120).
- 최우선 투자 판단 기준 응답률: 가치제안 54%, 기업전략 21%, 자본 배분 13%, 실행 실적 7%, KPI 4%. 합계 99%를 정규화하지 않음. 2026년 1~2월 북미·유럽 투자자 112명, 패션에 한정되지 않음.
- So what: 가치제안과 전략을 먼저 명확히 하고 실행 KPI를 이에 연결한다. 가로 막대, 공통 영점, 원본 정렬과 직접 레이블. Agent 가치제안 우선순위 비교에 재사용.
- 자체검증 4.57/5, 원본 패널만 재현. 최근 7일 후보의 SVG/PDF 접근 한계로 30일 범위 적용.

## BCG — AI 활용 경험과 후속 구매 행동의 편차
- [How AI Is Reshaping the Consumer Purchase Journey](https://www.bcg.com/publications/2026/how-consumers-use-ai-to-shop-and-buy), 2026-12-10, Exhibit 3.
- 상품군별 AI 경험 / 경험자 중 반복 활용 / 반복 활용자 중 추천 구매(%): 럭셔리 패션 34/67/60, 여행 23/65/57, 스킨케어 19/61/70, 신선식품·생필품 8/67/60.
- 2026년 12개 시장 소비자 13,189명 조사. 단계별 분모가 다르며 상품군별 표본 수 미공개. 동일인의 종단 추적 또는 인과관계가 아님.
- So what: 최초 이용의 차이와 후속 결과 수용의 차이를 별도로 관리한다. 가로 막대와 두 점 패널의 혼합형, 원본 상품군 순서. Agent trial/repeat/acceptance 비교에 재사용.
- 자체검증 4.57/5. 499x315 공식 차트 확인; 고해상도 원본 접근 실패, 그룹 제목 단순화.

## Bain — 거래 목적 구성의 변화
- [Look Back at M&A in 2026](https://www.bain.com/insights/looking-back-m-and-a-report-2027/), 2026-12-14, Figure 3. [공식 도형](https://public.flourish.studio/story/3860424/thumbnail).
- 10억 달러 초과 전략적 M&A 발표 건수 중 범위·역량 확대 거래의 비중: 2015~2025년 41,46,50,50,52,51,49,51,48,46,64%; 2026년 1~3분기 67%. 나머지는 규모 확대 거래. 원문의 역사적 평균 51%는 공개값 그대로 유지; 산출 가중치 미공개.
- Dealogic 및 Bain 분석. 거래 금액 비중이 아니며 2026년 관측 기간이 다른 연도와 다름.
- So what: 대형 전략 거래 목적의 포트폴리오 변화를 기준선과 비교한다. 100% 누적 가로 막대, 직접 레이블, 역사적 기준선. Trading 계약 및 Agent 투자 목적별 구성에 재사용.
- 자체검증 4.57/5. 인터랙션과 원본 폰트·여백은 근사 또는 제외.

## 검증과 저장
- 42개 공개값, 합성·판독 추정값 0. 각 차트 source/neutral 200dpi PNG 2회 렌더 및 시각 확인. 최초 단위 테스트 3/3, 패키지에서 render/reuse/semantic 3/3와 무결성·중복/revision/변조 검사 2/2 통과. 파일 해시 21/21, payload 3/3, PNG 해시 6/6 확인.
- 메달리온 스크립트 blob ff0e1bc76f3b29732134f4e82cea29adb30fc788는 현재 원격과 동일. 로컬 전체 clone은 DNS 문제로 실패; 격리 ingest/validate와 스크립트 생성 색인 항목을 원격 기존 색인에 병합. 기존 122개 카탈로그 레코드와 기존 비색인 파일 1,067개 보존. 신규 24개 blob이 로컬과 일치하는 tree 확인 후 non-force expected HEAD 업데이트. 원격 HEAD와 3 manifest 및 카탈로그 재조회 성공.
- [Bronze commit](https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/c2c02cfeffc8efad642bfb21a5c6c9d15624a94c), [CI](https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/49360841957). CI 전체 저장소 단위 테스트·medallion 검증 성공 확인; 마지막 조회에서 전체 렌더 진행 중, 아티팩트 아직 없음. 전체 CI 성공을 아직 주장하지 않음.
- 중복 검사: 원격 122건 및 접근 가능한 이전 후보 15건, 동일 출처/그림 없음. 12월 9일 로컬 후보는 이번 대조에서 미확인. 12월 9~13일 미적재 후보 15건은 이번 커밋에 포함하지 않음. 과거 로컬 McKinsey 기사/PDF split_group 혼재는 수정하지 않음; 이번에는 원격의 PDF 기준 사용.
- 패키지에는 3개 새 묶음만 포함. 패키지 내 색인은 후보 3건의 로컬 검증용으로 기존 전체 원격 카탈로그를 대체하지 않는다. 원본 이미지, 로고, 폰트 및 원문 전문 제외. 외부 학습 이용 권리 확인/승인 없음. 사용자 검수 pending, training_eligible=false. Silver/Gold 승격 없음.
- Library 업로드는 AccessDeny로 실패. 코드와 기록은 Git에 저장하며 PNG 영구 접근은 CI 아티팩트 결과에 따름. 정시 전달 완료와 준비 완료는 구분한다.
