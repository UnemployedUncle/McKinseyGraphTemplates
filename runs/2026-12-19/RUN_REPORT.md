# Consulting Graph Template — 2026-12-19 준비 기록

신규 3/3, 자체 원본 검증 3/3, 원격 적재 3/3. Bronze 137, Silver 0, Gold 0, 원본 자체검증 70 (51.1%). 사용자 승인 아님. 시작 04:00:20 KST, 로컬 검증 완료 04:06:29 KST. [적재 커밋](https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/68f432dbb64e048a8604289dd47f3603f7bbb62b), [CI](https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/50369034354).

## McKinsey — 가치사슬별 경제적 이익 포착
[The State of Fashion 2027, 2026-11-30, PDF printed p.132](https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf#page=132). 원본 p.131 zero-based 스크린샷 확인. 최근 7일 후보 그래픽 접근 실패로 30일 범위 적용. 수집 12-19.

| Segment | n | 2025 EP index | EP development % | EBITA margin % |
|---|---:|---:|---:|---:|
| Manufacturing |62|13|17|11.8|
| Brands / mono-brand retail |171|156|1|15.2|
| Multi-brand / specialty retail |108|66|-19|9.4|
| Online retail |21|13|5|4.9|

브랜드·단일 브랜드 유통의 평균 EP 지수 156은 제조·온라인 유통 각 13보다 높다. 단계별 헤더·EP 지수 막대와 별도 변화율·마진 행을 결합. Trading 가치사슬의 단계별 이익 포착 및 자본효율 비교에 재사용. n=362는 재판매·대여 제외 표본, EP 지수 정확한 집계법과 EP development 계산법 미공개. 16개 공개값. 4.57/5. 정량 패널만 재현, 서술문·로고 제외, 헤더·색·글꼴·예시 기업명·여백 근사.

## BCG — 전체 이용률과 세그먼트 격차
[How AI Is Reshaping the Consumer Purchase Journey, 2026-12-10, Exhibit 1](https://www.bcg.com/publications/2026/how-consumers-use-ai-to-shop-and-buy). 공식 499×319 이미지 확인. 최근 7일 후보 중 중복 또는 수치·도형 판독 어려움으로 30일 적용. 수집 12-19.

2025 10%, 2026 31%; 고·중·저소득층 43%,31%,21%; Gen Z 42%, Millennials 42%, Gen X 30%, Baby Boomers 17%. 두 연도 세로 막대와 그룹별 가로 막대 및 최신 전체 비율 기준선. Agent 도입률 변화와 조직별 격차 비교에 재사용. 2026년 12개 시장 13,189명 조사, 세부 표본 및 가중치 미공개, 횡단면 비교이지 인과·동일인 변화가 아님. 9개 공개값, 4.57/5, 고해상도 원본 미확보.

## Bain — 업무 수행 방식의 예상 변화
[Rethinking Work Holistically Is the Key to Unlocking Results from AI, 2026-12-16, Figure 1](https://www.bain.com/insights/rethinking-work-holistically-is-key-to-unlocking-results-from-AI/). [원본 썸네일](https://public.flourish.studio/visualisation/30949758/thumbnail). 수집 12-19. 2026년 8월 n=610 조사.

| Work mode | Today | In 3 years |
|---|---:|---:|
| Human alone |56%|29%|
| Human with AI |34%|47%|
| Fully automated |10%|25%|

인간 단독 업무가 줄고 AI 보조·완전 자동화 업무가 늘 것으로 응답. 100% 누적 가로막대 두 시점 비교, 업무 방식 전환 계획에 재사용. 미래 합계 101%는 반올림, 막대 폭만 정규화. 업무량은 인원수가 아니며 미래 기대는 실적이 아님. 6개 공개값, 4.71/5, 정적 재현.

## 검증
공개 CSV 31개, 판독값·합성값 0. Python 3.13.5, matplotlib 3.10.8, pandas 2.2.3. 2회 렌더링 및 200dpi PNG 6개 직접 확인. 로컬 테스트 4/4, 독립 ZIP 테스트 5/5. 파일 24개 원격 Git blob 일치, 기존 비색인 1,171개 보존. 원격 manifest 및 카탈로그 재조회. 동일 출처·그림 신규 조합 각 1개. 현행 medallion.py 동일 SHA로 격리 ingest/validate; 전체 clone DNS 실패로 기존 원격 색인에 신규 스크립트 생성 항목 병합. 원격 CI 상태: in_progress, 미확정; 마지막 성공 단계 Run python scripts/medallion.py validate. ZIP 40개 파일 793417 bytes, SHA256 a1461fcc90ad3f1331c5c46f66ad90d333da510c26d19b303c95b6f3bb4c2c71. Library AccessDeny로 ZIP의 다음 실행 접근 불확실. ZIP 내 색인은 당일 3건 전용. 원본 이미지와 로고 및 폰트는 저장하지 않았다. 기존 미적재 15건은 포함하지 않았다. 모든 신규 human_review=pending, training_eligible=false. Silver/Gold 승격 및 사용자 승인 대행, 학습 없음. 전달 여부 false.
