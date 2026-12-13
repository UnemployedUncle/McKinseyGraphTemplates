# Consulting Graph Template — 2026-12-14

- 시작: 03:13:22 KST, 로컬 검증: 03:18:09 KST, 패키지 확정: 03:23:43 KST.
- 오늘 재현 3/3, 원본 자체평가 통과 3/3, GitHub Bronze 적재 3/3. 누적 Bronze 122, Silver 0, Gold 0, 원본 자체평가 verified 55.
- 커밋: https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/2ec9807eb53514884532d969632c8a8a2c3b214a
- 원격 main HEAD·카탈로그·manifest 재조회 성공. 24개 신규 파일의 Git blob SHA가 로컬 검증본과 일치. 기존 색인 119건 및 기존 파일 1,041개 유지, 3개 색인 파일만 갱신. 이전 12월 9~13일의 로컬 후보 15건은 이번에 적재하지 않음.

## McKinsey — 지역별 기후 대응 의류 구매 증가
- 출처: https://www.mckinsey.com/industries/retail/our-insights/state-of-fashion (2026-11-30), PDF 인쇄 p.108 우측 패널. 최근 7일 후보 PDF 접근 실패로 30일 확대.
- 미국/영국/중국 순 공개 응답 비율: 경량·통기 51/48/64, 천연 소재 38/40/57, 흡습·속건 38/38/55, UV 차단 33/35/52, 방수 35/39/47, 보온·단열 27/34/44 (%).
- 메시지: 중국 응답자의 구매 증가 비율이 여섯 유형 모두 높다. 독립 문항, 2~3년 전 대비 자기보고, 실제 판매량 및 인과관계 아님.
- 설계: 공통 축, 국가별 그룹 막대, 직접 수치. Trading 지역×상품사양, 팀×Agent 기능별 이용 증가율 비교에 재사용. 자체 4.57/5.

## BCG — 상위 사분위 성과 지속성
- 출처: https://www.bcg.com/publications/2026/top-quartile-private-equity-managers (2026-12-09), Exhibit 1.
- 2008~2017 빈티지: 35.7, 20.0, 33.3, 38.9, 47.1, 40.0, 40.9, 40.7, 36.4, 48.1 (%). 2008~12 vs 2013~17 가중 평균 36.4 vs 41.0% (+4.6%p). 원문 가중 평균은 단순 평균이 아님.
- 설계: 연도별 선과 코호트 주석. 전임·후속 펀드 연결, 적격 빈티지, 동일 순위 정의가 필요. Agent 버전별 평가 성과 재현성이나 거래선 후속 계약 성과 비교에 활용. 과거 성과는 미래 성과의 보장이 아니며 원시 표본/가중치는 미공개. 자체 4.71/5.

## Bain — 블랙프라이데이 할인 깊이 변화
- 출처: https://www.bain.com/insights/value-seekers-shopping-trends-holiday-2026-infographic/ (2026-12-11), Promo depth panel (Flourish 31142380), https://public.flourish.studio/visualisation/31142380/thumbnail
- 2024–25/2025–26: Grocery −17/+39, Apparel +80/−63, Beauty and personal care +41/+66, Home −117/−42 (bp). 원문 부호 규칙상 음수는 할인 깊이 확대. −63bp는 0.63%p 확대.
- 설계: 양/음 방향, 공통 영점, 기간별 그룹 막대. Trading 가격 조건 및 운임 변화 비교에 활용. 할인 상품 비중 및 매출 변화와 구분. 자체 4.71/5.

## 검증·제한
- 공개값 38개, 추정/합성 0개. PNG 6개 200dpi 두 차례 렌더링, 최종 Source/Neutral 직접 확인. BCG 초기 레이블 겹침 수정.
- Python 3.13.5, matplotlib 3.10.8, pandas 2.2.3, numpy 2.3.5. 단위 테스트 6/6 및 패키지 독립 재실행 6/6. 현재 medallion.py 원격 blob과 로컬 Git hash 일치(ff0e1bc76f3b29732134f4e82cea29adb30fc788); ingest/validate 및 중복·revision·변조·승인 게이트 검사 통과.
- 전체 원격 카탈로그 중복 대조 및 접근 가능 과거 후보 15건 대조. 로컬 전체 clone은 DNS 오류로 불가하여 신규 묶음은 격리 검증하고 원격 색인은 기존 119행을 정확히 보존하여 병합.
- GitHub Actions Validate medallion: https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/49146389104 (상태: in_progress, conclusion: null). 준비 상태 JSON에 단계별 결과 기록. 원본 이미지·로고·폰트 없음. 자체 평가와 사용자 승인 별개. 모두 human_review=pending, training_eligible=false.
- ZIP에는 오늘의 3개 Bronze 후보만 포함. 원격 전체 카탈로그를 대체하지 말 것. 이미지 출력은 묶음 밖 artifacts/. Library 업로드 AccessDeny, Git 코드와 보고서는 원격 보존. 검증은 코드 실행·원본 비교·사용자 승인의 별도 상태.
