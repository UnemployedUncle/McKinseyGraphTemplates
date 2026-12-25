# Consulting Graph Template — 2026-12-26 준비 기록

- 시작: 2026-12-26 03:11:24 KST (실행 컨텍스트)
- 신규 Bronze: 3/3; 원본 재현 자체검증: 3/3; 사용자 승인: 없음
- 원격 저장소: 158 Bronze / 0 Silver / 0 Gold, 원본 자체검증 91 (이전 155 / 0 / 0, 88)
- 커밋: https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/69e1f65c958f233b4fa7965a16ca5da7f62d7030
- 이전 HEAD: a594db604e56fad6d5a3765003332e116de4d0c5
- CI: https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/51828092164 (준비 시점 진행 중, 전체 성공 미확인)

## 1. McKinsey — 거래 구조 구성비 변화
- 2026-11-30, The State of Fashion 2027, PDF 인쇄 p.82 우측 패널(0-based p.81). https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf#page=82
- 상위 200건(기간별 거래가치 기준 순위)의 구매자 유형 비중: 2016–20 vs 2021–26. 다브랜드 그룹 43→40%, 금융투자자 36→35%, 브랜드 라이선싱 11→19%, 단일 브랜드 소유자 8→4%, 공개시장 3→2%.
- 핵심: 라이선싱 기업 비중 +8%p. 100% 누적 세로 막대와 유형별 %p 변화 주석을 연결한다. 첫 기간 반올림 합계 101%는 공개값을 보존하고 기하학적 표시만 100%로 정규화한다.
- 재사용: 거래 유형별 계약 건수 구성 및 변화 분석; 두 기간의 모집단·분류 정의·기준이 동일해야 한다. 전체 거래시장/거래액 비중으로 일반화하지 않는다.
- 자체 점수 4.57/5; 공개값 10개. 원본 비율·글꼴·레이블 위치 근사.

## 2. BCG — 이용시간당 실질 수익
- 2026-12-09, Global Gaming Report 2027, Exhibit 7. https://www.bcg.com/publications/2026/video-gaming-report-revenue-per-hour
- 2017–2026E 미국 시간당 실질 게임 매출은 2017년 달러 기준. 2021 $1.81 → 2026E $1.44, −20.44%. 2017 $1.38. 하단 인플레이션 수치와 기간별 CAGR 화살표(2017–21 약 +7%, 2022–26E 약 −1%)를 보존.
- 핵심: 이용량 확대와 단위 경제성 개선은 별개다. 재사용: Agent 성공 건당 비용이나 업무시간당 가치의 시계열; 분모와 비용 범위를 고정하고 실제 및 전망을 구분.
- 자체 점수 4.57/5; 공개값 20개. 음영/장식 아이콘·글꼴 근사. 표본수·세부 추정 모델은 미공개.

## 3. Bain — 매출과 판매량·평균판매가격 분해
- 2026-12-10, China Shopper Report 2026 Vol.2, Figure 2, 인쇄 p.5(0-based p.6). https://www.bain.cn/pdfs/202612090837248635.pdf#page=7
- 2025Q3 YTD→2026Q3 YTD: 시장금액 +0.1%, 판매량 +1.5%, ASP −1.4%. 3패널 동일 기간 순서와 0 기준축, 최신 기간 강조, ASP 패널 CPI 선분.
- 핵심: 가격 하락이 물량 증가를 거의 상쇄. (1+0.015)(1−0.014)−1=0.079%로 공개값 +0.1%와 반올림 수준 일치. 단순 합은 근사이며 제품 믹스와 단위 정의에 주의한다. 재사용: Trading 상품별 매출 성장의 물량·단가 요인 분해.
- 자체 점수 4.57/5; 공개값 15개, CPI 선분 5개 판독 추정(±0.2%p, 통계 신뢰구간 아님). 색상·간격 근사.

## 실행 및 무결성
- Python 3.13.5 / matplotlib 3.10.8 / pandas 2.2.3. 세 템플릿 source/neutral 6 PNG, dpi200. 두 차례 렌더링 및 원본과 비교 확인. 위치 정렬·동적 주석 개선 후 재실행.
- 신규 단위 테스트 4/4 성공. 현행 GitHub medallion.py와 같은 blob의 스크립트로 격리 ingest/validate 및 동일 묶음 재적재 멱등성 확인. 기존 카탈로그 155건과 URL/figure_ref 중복 확인: 신규 3건 모두 중복 없음.
- 원격 tree 확인: 신규 24/24 blob SHA 일치, 기존 blob 1,356개 중 3개 색인 외 1,353개 보존. expected_sha, force=false로 main 업데이트하고 HEAD/카탈로그 재조회. 승인·승격 없음.
- CSV 정량값 45개 reported, 5개 digitized_estimate. 연도/기간 및 provenance 오차 필드는 관측값 수에서 제외. 합성값 없음.
- ZIP 안의 catalog/dataset은 당일 3건 격리본이며 전체 원격 색인을 대체하면 안 된다.

## 제한 및 자료 선정
- 7일 내 적격 미적재 원본을 확보하지 못해 세 회사 모두 30일 범위에서 선정했다. 최근 기사 후보는 정량 원본 확보 제한 또는 기존 차트 중복으로 배제. 이번 선택은 새 보고서가 아니라 이미 조사한 보고서의 미적재 정량 패널이다.
- 전체 로컬 Git clone이 DNS 오류로 불가능하여 원격 현행 스크립트의 격리 실행, 스크립트 생성 색인 항목을 기존 원격 색인에 병합하는 방법을 선택했다. 전체 CI는 별도 확인 필요.
- 사용자 검수 전(human_review=pending, training_eligible=false). Bronze 파일 변경·Silver/Gold 승격·실제 학습은 수행하지 않았다.

## 준비 완료 시점 확인
- 03:20 KST까지 ZIP 40개 파일(793,512 bytes), SHA256 `17d5b98d5848299049ac26ece3d9aaf4ac8d2a7f6ef8968ab6f684614601ec74`를 생성했다. 압축 해제 후 독립 단위 테스트 4/4, medallion validate 3/3, 6개 이미지 독립 재렌더링 SHA256 6/6 일치. Library 업로드 및 재다운로드 해시 일치.
- 원격 CI의 단위 테스트·전체 medallion 검사 성공을 확인했다. 전체 렌더링은 진행 중, 아티팩트 업로드 미완료. 전체 CI 성공으로 기록하지 않는다.
- 준비 완료와 전달 여부를 분리한다. ZIP과 원격 기록을 다음 실행에서 확인하고 신규 조사 및 중복 적재 없이 전달한다.
