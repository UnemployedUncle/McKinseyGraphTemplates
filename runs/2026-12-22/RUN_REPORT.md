# Consulting Graph Template | 2026-12-22 준비 기록

신규 차트 3/3건 재현·자체검증 통과, 원격 Bronze 3건 적재. 누적 Bronze 146 / Silver 0 / Gold 0 / 원본 자체검증 79건. 시작 03:15:34, 로컬 검증 03:21:31, 독립 패키지 검증 03:26:29 KST.

| Firm | 원본 위치 | 핵심 메시지 | 표현 | 점수 |
|---|---|---|---|---:|
| McKinsey | [2026-11-30 PDF p13 중앙](https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf#page=13) | AI·디지털 투자 우선순위 35%, 이전 조사 대비 +17%p (표시된 항목 중 최대) | Rank table + equal circles + delta | 4.57 |
| BCG | [2026-12-07 Exhibit 3](https://www.bcg.com/publications/2026/ai-transforming-strategic-foresight) | AI-native 감지 92%, 집단적 해석 0% | 100% stacked horizontal bar | 4.57 |
| Bain | [2026-12-16 Figure 2](https://www.bain.com/insights/rethinking-work-holistically-is-key-to-unlocking-results-from-AI/) | 효율·비용 절감 목표 60%, 상당한 효과 19%, 차이 41%p | Paired horizontal bar | 4.71 |

각 차트의 데이터·설계·제약·재사용 방법은 해당 Bronze의 card.md 및 record.json 참조. McKinsey와 BCG는 30일, Bain은 7일 범위. 최근 McKinsey SVGZ는 접근 실패; BCG 최신 검색 결과에서 적격 7일 차트 미확보, 쇼핑 Exhibit 3은 기존 적재 확인. McKinsey p13 중앙 패널은 기존 좌측 패널과 다름. 원본 정량 그래프 직접 확인, PDF 스크린샷 확인 완료.

공개값 37개와 파생 0값 2개, 추정·합성 0개. 각 테마 세 차례 실행, 최종 PNG 6개 200dpi 직접 확인. Python 3.13.5, matplotlib 3.10.8, pandas 2.2.3. 로컬 및 독립 패키지 단위 테스트 각 6/6, 독립 재렌더링 PNG SHA256 6/6 일치. medallion.py 원격 blob 일치, 신규 격리 ingest/validate, 신규 파일 24/24 blob SHA 일치. 기존 비색인 파일 1,249개 모두 보존. 원격 main 재조회 및 신규 manifest 3개·중복 여부 확인.

[적재 커밋](https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/a9ba4033598738db728b817a37e4da025c896932) · [CI](https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/50868913357): 단위 테스트와 전체 medallion validate 성공; 전체 렌더링 진행 중, 이미지 아티팩트 미완료. 전체 CI 성공 미확인.

ZIP 40개 파일, 846,609 bytes, SHA256 f830711e2284fde7cd52000d7f8a76ee184001df6cfb7bff238902afea21aa5a. ZIP Library 저장 실패(AccessDeny), 다음 실행 접근성 미확인. 코드·데이터·검증은 원격 저장. ZIP 후보 전용 색인은 원격 전체 카탈로그를 대체하지 말 것. 모든 신규 Bronze human_review=pending 및 training_eligible=false. 원본 이미지·로고·폰트 미포함, Silver/Gold 변경 없음.
