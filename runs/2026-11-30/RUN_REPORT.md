# Consulting Graph Template | 2026-11-30

## 결과
- 준비 시작: 2026-11-30 03:17:26 KST (실행 컨텍스트). 신규 Bronze 저장·재조회 완료: 03:25경 KST.
- 신규 완료 2/3, Bronze 97, Silver 0, Gold 0. 원본 비교 자체검증 신규 2, 누적 30. 사용자 승인 0.
- 원격 main의 초기 HEAD: `fce069cf96b5d94347956238625a9c76dee9676e`; 신규 커밋: `5d81531d3635f2ce58462374eadf3da3df6090e3`.

## Bain — Figure 6: 의료 채널의 선호와 비선호
- 공식 출처: https://www.bain.com/insights/in-us-healthcare-consumer-loyalty-is-up-for-grabs-us-front-line-of-healthcare-2026/ (2026-11-16 게시; 2025년 및 2026년 6월 각각 미국 소비자 500명 조사; 최근 30일 범위).
- 원본 Flourish 정적 썸네일을 직접 열어 16개 공개값을 확인했다. 4개 채널의 2025/2026 가장 선호·가장 비선호 비율을 4색 그룹 가로 막대로 구현했다.

| Channel | Most 2025 | Most 2026 | Least 2025 | Least 2026 |
|---|---:|---:|---:|---:|
| In-person clinical | 67% | 56% | 18% | 16% |
| Virtual appointment | 27% | 37% | 20% | 7% |
| In-person pharmacy/retailer | 3% | 3% | 13% | 17% |
| AI doctor chatbot | 3% | 4% | 49% | 60% |

**So what:** 비대면 진료에 대한 선호의 증가와 AI 단독 진료 수용성은 구분해야 한다. 같은 문항, 비슷한 모집단의 비교가 전제이며 실제 이용률, 동일 개인의 전환, 통계적 유의성은 알 수 없다.

재사용: Agent의 대화형·기존 UI·사람 지원 채널을 동시에 비교하는 설문에 적용. 색 계열은 선호/비선호, 명도는 연도를 표현하며 의미 순서와 공통 영점, 직접 수치 레이블을 유지한다. 자체점수 4.71/5; 정적 원본 비교이며 글꼴·제목·여백의 근사, 인터랙션 미구현.

## BCG — Exhibit 7: 생산성과 관세의 상호작용
- 공식 출처: https://www.bcg.com/publications/2026/ai-automation-reshape-manufacturing (2026-11-23 게시; 2025년 실질 MVA 기준 시뮬레이션; 최근 7일 범위).
- 원본 이미지를 직접 열어 표시값을 확인했다. 공통 기준점과 두 정책 시나리오 선, 직접 수치, 양방향 차이 화살표 및 오른쪽 번호 주석을 구현했다.

| Productivity scenario | No tariffs | Large tariff increase | Difference (derived) |
|---|---:|---:|---:|
| Baseline | 2,595 | 2,595 | 0 |
| Current 1.0x | 1,491 | 2,179 | +688 |
| Incremental 2.0x | 1,726 | 2,344 | +618 |
| Medium 2.5x | 1,963 | 2,428 | +465 |
| Accelerated 3.3x | 2,801 | 2,858 | +57 |
| Radical 5.0x | 3,603 | 3,288 | -315 |

단위: 2025년 실질 USD billion. 기준점은 동일 값의 공유점. 차이는 high_tariffs - no_tariffs.

**So what:** 생산성이 크게 높아지면 관세 보호의 모형상 상대적 가치가 양수에서 음수로 전환될 수 있다. 전 세계 2025년 MVA, 무역 불균형과 환율을 고정한 재배치 모형이며 미래 예측이나 인과 추정이 아니다. 시나리오 순서형 X축의 기울기를 실제 생산성 단위당 효과로 읽지 않는다.

재사용: Trading 원가 및 운임 개선 수준별 정책/소싱 대안 손익, Agent 생산성 수준별 구축 대안 비교. 자체점수 4.57/5; 원본 축 범위는 미표기라 근사, 설명문·주석·글꼴·여백 차이. 2차 렌더링에서 y축 설정 분리 및 가속 시나리오 주석 수정.

## McKinsey — 제외
최근 7일의 Global Economics Intelligence (11/24)와 30일 범위의 MGI global trade (11/12), US healthcare (11/11), Global Banking Annual Review (11/17)를 탐색했다. GEI 및 MGI의 신규 정량 원본 도형을 열어 확인하지 못했으며 MGI의 보고서 다운로드 링크는 기사 본문으로 돌아왔다. 은행 AI disruption PDF의 Exhibit 3(0-based page 8)은 스크린샷 확인했지만 기존 카탈로그와 중복; 다른 미등록 적격 원본을 확보하지 못했다. 부족분을 재설계나 임의 수치로 채우지 않았다.

## 검증 및 저장
- Python/matplotlib 실제 실행: 2개 차트 각각 source/neutral, 200dpi PNG 4개. 두 차례 렌더링 및 접촉 시트 육안 확인.
- 격리 단위 테스트 5/5 통과: Bain 합계, BCG 차이, PNG 해상도/정상 파일, 변경 입력 재사용, ingest 중복/revision/변조 검출. 검증 로그 포함.
- 원격 medallion.py의 ingest/validate_bundle/catalog 등 관련 함수를 격리 환경에서 실행해 신규 manifest와 색인 행을 생성. 전체 저장소의 로컬 복제는 DNS 제한으로 불가능하여 기존 원격 95개 행과 신규 2개 행을 병합했다. 기존 계층과 파일을 보존했다.
- 신규 tree의 16개 Git blob SHA가 실제 로컬 바이트의 Git blob SHA와 일치. main ref 비강제 업데이트 후 원격 manifest 2개 및 카탈로그/JSONL 재조회: 97개 고유 경로, 동일 행.
- GitHub Actions Validate medallion: https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/46295072106 (마지막 확인 당시 in_progress, 전체 CI 결과 미확정).
- 모든 신규 묶음은 human_review=pending, training_eligible=false. 원본 이미지/로고/폰트 파일 미포함. 승격 또는 모델 학습 없음.
