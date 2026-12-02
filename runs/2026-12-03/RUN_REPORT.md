# Consulting Graph Template — 2026-12-03

- 준비 시작: 2026-12-03 03:16:27 KST (실행 컨텍스트)
- 신규 완료/목표: 3/3, 신규 원본 재현 자체검증 통과 3건
- 원격 카탈로그: Bronze 104, Silver 0, Gold 0, verified 37 (사용자 검수와 별개)
- 신규 Bronze 커밋: https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/85c14802239357a975e6259a4c78b04d3aef32a3
- 이전 HEAD: 428b500362a8a7da875bb0c89a274d060127445e
- 신규 파일의 원격 Git tree blob SHA 24/24 일치, 세 manifest의 payload SHA와 원격 카탈로그 일치, JSONL 104개 행 전체 일치. 기존 항목 보존. 원격 Actions 조회 결과 해당 커밋 실행 0건 반환; 전체 CI 성공 여부 미확정.

## McKinsey — 지역 성장 전망의 구성과 순전망
- 게시일: 2026-11-30. 7일 내. [공식 글](https://www.mckinsey.com/industries/retail/our-insights/state-of-fashion), [공식 PDF](https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf), printed p.10 / PDF zero-based p.9 스크린샷 직접 확인. 정량 패널만 재현, 우측 기사 본문 미포함.
- So what: 인도의 순전망이 +65%p로 가장 높고 북미는 전년 대비 +44%p 개선; 서유럽은 −10%p.

| Region | Promising % | Same % | Unpromising % | Net pp | Change pp |
|---|---:|---:|---:|---:|---:|
| Western Europe |26|38|36|-10|-13|
| Middle East |50|27|23|27|-52|
| China |50|35|15|35|30|
| North America |57|27|16|41|44|
| Other APAC |53|38|9|44|-4|
| India |71|23|6|65|7|

100% 가로 구성막대와 원형 순전망 레이블, 변화량 별도 열을 결합. 순전망=긍정−부정. BoF–McKinsey Executive Survey 2026/2027, 문항별 n 미공개. 실제 매출 성장률이 아님. Trading 지역별 성장 기대 또는 Agent 기능별 순평가로 재사용. 자체점수 4.71/5; 제목·비율·여백 근사.

## BCG — 홍수 회복탄력성 투자 필요액의 지역 집중도
- 게시일: 2026-11-25. 30일 범위 확장. [공식 보고서](https://www.bcg.com/publications/2026/africa-from-crisis-to-resilience-sustainable-water-opportunity), Exhibit 2 원본 이미지 직접 확인.
- So what: 2030년까지 필요한 누적 투자 309.8억 달러 중 이집트 178.6억 달러(약 58%).

| Country | USD bn |
|---|---:|
| Egypt |17.86|
| Nigeria |4.76|
| Sudan |2.19|
| South Africa |1.90|
| Tunisia |0.83|
| Somalia |0.77|
| Senegal |0.32|
| Mozambique |1.07|
| Libya |0.14|
| Morocco |1.14|
| Total |30.98|

원문 순서, 누적 양의 부동 막대와 주황 총량, 직접 금액 및 비중. 10개 구성 금액 합계=30.98, 비중은 금액/총량. WRI·World Bank·BCG analysis; 상위 홍수위험 국가 10곳에 대한 모형상의 필요 투자이지 실제 투자·수익률이 아님. 명목/실질 미공개. 지역별 리스크 대응 예산 또는 신규 시장 투자 집중도 재사용. 자체점수 4.57/5; 글꼴·제목·해설·여백 근사.

## Bain — 재설계 깊이와 목표 초과 성과
- 게시일: 2026-11-18. 30일 범위 확장. [공식 보고서](https://www.bain.com/insights/survey-workflow-redesign-is-key-to-ai-success/), Figure 2 Flourish 30552546 썸네일 직접 확인.
- So what: 업무 흐름 전면 재구축 집단의 목표 초과 비중 48%는 그 외 집단 23%의 약 2.09배.

| Level | Share % |
|---|---:|
| Workflow rebuilt |25|
| Steps redesigned |39|
| Tasks reassigned |28|
| Tools added |8|

| Group | Exceeded total % | Far exceeded % | Exceeded % |
|---|---:|---:|---:|
| Tools/tasks/steps |23|2 ±1 (digitized estimate)|21 ±1 (derived)|
| Workflow rebuilt |48|10 (reported)|38 (reported)|

상단 100% 구성막대(적색 명도)와 하단 두 누적 세로 막대. 첫 집단 내부 분할은 7px/79px ×23≈2%p, ±1%p 추정이며 21%는 차감값. 공개 총량과 추정 분할을 구분. Q3 2026 n=200 전체, 문항·집단별 분모 미공개. 자기보고 설문으로 인과추론 불가. Agent 재설계 성숙도별 성과 비교에 재사용. 자체점수 4.57/5; 내부 분할 추정, 제목·글꼴·여백 근사, 인터랙션 미포함.

## 실행 검증
- Python 3.13.5, matplotlib 3.10.8, pandas 2.2.3. 실제 렌더 2회(각 3개 차트 × 2 themes), 최종 Source/Neutral 6개 PNG 200dpi 직접 확인. 단위 테스트 5/5 통과. PNG와 로그는 Bronze 외부 보존.
- 원격 medallion.py의 load/write/digest/hashes/bundle_path/validate_bundle/ingest/catalog 함수와 격리 실행본의 문자 길이 및 FNV-1a 지문 모두 일치. 해당 코드로 신규 3개 manifest 및 신규 카탈로그 행을 생성했다. 네트워크 DNS 제한으로 전체 저장소 로컬 검증은 미수행, 기존 원격 행을 보존 병합. 전체 CI 성공 미확정.
- 기존 Bronze와 Silver/Gold 무변경. 모든 신규 묶음 human_review pending, training_eligible false. 모델 재학습/승격 없음.
- 회사별 3건 완료로 제외 없음. 최신 BCG 자료 중 NGO, retail availability 등의 정량 도형 부적격 후보와 Bain 날짜 불명 자료는 선택하지 않음.
