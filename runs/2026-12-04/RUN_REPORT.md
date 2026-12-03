# Consulting Graph Template — 2026-12-04

- 준비 시작 03:14:08 KST, 로컬 산출물 무결성 확인 03:21:46 KST.
- 신규 완료 3/3, Bronze 107, Silver 0, Gold 0, 원본 자체검증 누적 40(신규 3). 모든 신규 human_review pending / training_eligible false.
- [Bronze commit](https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/790ec120fa7c377c3b28f249e6134d8929d1a7f7). 원격 tree의 24개 Git blob SHA와 실제 로컬 파일의 SHA 일치 확인 후 expected_sha 및 force=false 갱신. main 재조회, manifest 3개와 카탈로그·JSONL 107개 행 일치 확인.
- [Actions](https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/47172821583) 마지막 확인 in_progress, 전체 CI 성공 미확정. 전체 저장소 로컬 복제 DNS 제한; 원격 medallion.py의 load/write/digest/hashes/bundle_path/validate_bundle/ingest/catalog 8개 함수와 격리 실행본의 문자 길이 및 FNV-1a 일치. 실제 ingest 및 catalog 실행으로 신규 manifest와 3개 행을 만들고 기존 104개 행을 보존 병합.
- Python 3.13.5 / matplotlib 3.10.8 / pandas 2.2.3. Source 및 Neutral 6개 PNG 200 dpi, 2회 렌더링 및 시각 확인. 단위 테스트 5/5(의미 검사, 렌더/PNG, 재사용, 잘못된 입력, revision/변조 검출) 통과. 21개 파일 SHA256 및 3개 payload 재검증 완료.

## McKinsey — 지역·제품군별 패션 시장 성장
[공식 글](https://www.mckinsey.com/industries/retail/our-insights/state-of-fashion), 2026-11-30. [PDF](https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf) 인쇄 p.11 (zero-based 10) 스크린샷 확인, 어제 p.10과 다른 도형.

| Region/segment | 2023 | 2024 | 2025 | 2026E | 2027E |
|---|---:|---:|---:|---:|---:|
| Europe Fashion |4|2|2|1–2|0–2|
| Europe Luxury |8|2|-2|-1–1|0–2|
| US Fashion |-1|3|3|2–3|1–3|
| US Luxury |5|2|2|4–5|3–5|
| China Fashion |9|2|3|4–5|3–5|
| China Luxury |12|-8|-3|1–2|0–2|

단위 % YoY, 2025 고정 환율 USD 명목 성장. 미래 구간의 중앙값은 막대 높이 계산용 파생값이지 공개 단일 예측치나 통계 신뢰구간이 아니다.
So what: 2027년 미국 럭셔리 전망 3–5%는 유럽·중국의 0–2%보다 높다. Small multiples, 실적과 전망 색상 차이, 범위 레이블, 공통 영점 및 축. 재사용: 지역×제품군 실적·예측 비교. 자체 4.57/5; 원문의 행/열 제목 대신 패널별 제목, 반복 연도 눈금·글꼴·여백 차이, 기사 본문 제외.

## BCG — APAC 에너지 믹스 전환
[공식 글](https://www.bcg.com/publications/2026/asia-pacific-energy-policy-shifts), 2026-11-30, Exhibit 2 실제 이미지 확인. IEA World Energy Outlook 2025 Current Policies Scenario.
| Region | Total EJ 2024/2040/2050 | Conventional share % 2024/2040/2050 | Clean/low-carbon share % |
|---|---|---|---|
| Asia-Pacific |318/366/384|79/60/51|21/40/49|
| China |179/183/178|84/60/48|16/40/52|
| India |54/79/91|69/57/50|31/43/50|
| Japan |16/14/13|81/61/53|19/39/47|
| ASEAN |38/53/62|70/63/57|30/37/43|
| Australia |6/4/4|91/57/38|9/43/62|

So what: APAC 화석연료 비중은 79%에서 51%로 줄어도 2050년 과반. 100% stacked small multiples와 막대 상단 총량 EJ 표시; 비중 및 절대 규모를 구분한다. 미래 시나리오이며 국가 표시분을 APAC 전체 합과 동일시하지 않는다. 재사용: 업무별 처리량 믹스 및 전체량 전망. 자체 4.57/5; 원본의 APAC 분리 점선·화살표 생략, 글꼴/여백 및 그룹 레이블 근사.

## Bain — 산업별 AI 교란 위험 인식
[공식 글](https://www.bain.com/insights/survey-workflow-redesign-is-key-to-ai-success/), 2026-11-18, 최근 7일 적격 신규 결과 없음으로 30일 확장. Figure 4 Flourish 30550253 실제 썸네일 확인. 전체 n=184/197/200, 업종별 유효 표본 수 미공개.

| Group | Q3 2024 total | Q3 2025 total | Q3 2026 total |
|---|---:|---:|---:|
| Tech |35%|44%|59%|
| Non-tech |28%|36%|32%|

원문 HTML alt와 실제 그림 수치가 불일치하므로 이미지의 직접 총량 레이블 및 본문 Tech 약 60%를 기준으로 판단. Very high risk 내부 구간 Tech 8/17/21%, Non-tech 6/5/5%는 도형 픽셀 비율 추정(±1%p); High risk는 공개 합계 차감. 실제 위험 확률이나 인과 효과가 아니다. So what: 2026 Q3 기술 집단 59%, 비기술 32%로 27%p 차이. 두 패널 누적 막대, 동일 축, 직접 합계 레이블. 재사용: 업무별 AI 변화 위험 인식의 시계열. 자체 4.57/5, 추정 분할·제목/범례/글꼴/여백 근사, 인터랙션 제외.

## Package
Consulting_Graph_Template_2026-12-04_PREPARED.zip (37 files, 918426 bytes, SHA256 079d87a4c0e863f7a4cf211d79762b53eafe9fd106c4436d207f0eb5f62ce10a). 기존 개인 파일 보관 위치 저장 및 목록 확인. 코드/CSV/config/card/record/validation/manifest 3묶음, Source/Neutral 6 PNG, contact sheet, test log, 실행 스크립트. 원본 이미지·로고·폰트 미포함. 사용자 승인, Silver/Gold 승격, 모델 재학습 없음.
