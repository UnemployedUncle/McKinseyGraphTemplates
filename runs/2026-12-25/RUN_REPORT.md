# Consulting Graph Template — 2026-12-25 준비 기록

03:10:32 시작, 03:20:03 KST 준비 기록. 신규 3/3, 자체검증 3/3(각 4.57/5). Bronze 155, Silver 0, Gold 0, 원본 자체검증 누적 88(56.8%). 사용자 승인 없음.

## 신규 템플릿
- McKinsey, State of Fashion 2027 (2026-11-30), p.77 좌측: 세대별 브랜드 선택 요인의 전체 대비 편차. Gen Z 리뷰 +10%p, 광고 +11%p. 40개 공개값. 전체와 편차 축 분리. PDF 스크린샷 직접 확인. 표본·가중치 미확인. Agent 기능별 집단 특화 요구 분석에 재사용.
- BCG, Global Gaming Report 2027 (2026-12-09), Exhibit 8: UGC 지출 비중 0–10% 구간 40%, 11–20% 구간 22%, 합 62%; 전체 10구간 합 100%. 10개 공개 CSV 값 및 4개 공개 주석. 원본 499×282 확인. 전체 n=2,850, 문항별 분모 미공개. Agent 자동화 비중 분포에 재사용.
- Bain, You Can Trust Us (2026-12-21), Figure 2 Combined: 장편 영상 거부 의향 22%→36%(+14%p). 18개 점 중 10개 공개값, 8개 판독 추정값(±1%p). 원본 썸네일 확인. 반복 횡단면, 일부 범주 정의 변경. Agent 자동 실행 거부율 비교에 재사용.

McKinsey/BCG는 최근 7일 적격 원본 확보 실패로 30일 적용, Bain은 7일 자료. 각 상세 카드/CSV/설정/코드/검증은 Bronze 경로에서 확인. 글꼴·여백 근사; BCG 장식 아이콘 및 Bain 인터랙션 제외.

## 검증
Source/Neutral 6개, 200dpi, 각 2회 렌더링 후 직접 확인. 로컬 및 독립 ZIP 테스트 각 4/4, 독립 재렌더링 이미지 SHA256 6/6 일치. CSV 정량값 68(공개 60, 판독 8). 신규 원격 Git blob 24/24 일치. 기존 1,330개 blob 중 색인 3개만 변경. 원격 HEAD/카탈로그 재확인. 전체 clone DNS 실패로 동일 medallion.py로 격리 검증 및 색인 병합. 최초 도구 호출 한도 오류 이후 재시도 성공. ZIP 내부 색인은 당일 전용.

Bronze commit 9f59e270f897f396cdcce5dac90f2a12293fe47b. CI https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/51642342626 — 단위 테스트·전체 medallion 검사 통과, 전체 렌더링 진행 중, 이미지 업로드 미완료. ZIP 파일명과 SHA256은 prepared.json 참고. Library 업로드 성공. 전달 시 ZIP 재확보와 CI 재조회 필요. 기존 Bronze 수정/승격/재학습 없음.
