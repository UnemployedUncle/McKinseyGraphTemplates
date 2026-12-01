# 2026-12-02 Consulting Graph Template — 준비 기록

신규 2/3, Bronze 101, Silver 0, Gold 0, 원본 비교 자체검증 34(신규 2). 목표 미달이지만 두 건 전달 가능. 사용자 검수 pending.

## Bain Figure 2 — 선호 서비스 이탈 이유
- [공식 원문](https://www.bain.com/insights/in-us-healthcare-consumer-loyalty-is-up-for-grabs-us-front-line-of-healthcare-2026/), 2026-11-16 게시. 2026년 6월 전체 조사 n=500, 해당 문항 유효 분모 미공개. Flourish 30558118 정적 원본 확인.
- 공개 비중: 접근 편의 32, 의료진 추천 32, 짧은 대기 26, 서비스 미제공 24, 평판·품질 18, 디지털 예약 편의 13, 과거 불편 13, 낮은 본인 부담 8, 기존 의료진 이탈 6, 기타 12(%). 다중 사유 비율, 합계 강제 없음.
- 선호와 유지 사이 간극을 분석한다. 상위 3개 강조, 기타 마지막인 가로 막대. Agent 이용자의 기존 도구 회귀 이유 분석에 재사용. 인과효과 또는 전체 이탈률로 해석 불가.
- [묶음](../../bronze/2026-12-02/bain_healthcare_switching_drivers_fig2/) · 4.57/5, 2회 렌더링. 제목·레이블 문구, 글꼴·여백 근사, 인터랙션 제외.

## BCG Exhibit 6 — 외부 파트너 AI 준비도와 개선 요구
- [공식 원문](https://www.bcg.com/publications/2026/agentic-ai-reshaping-marketing-team), 2026-11-20 게시. 2026년 5~7월 약 60명 CMO 조사, 문항별 유효 분모 미공개. ex06 원본 정량 썸네일 확인.
- 준비 부족: 크리에이티브 대행사 75%(-11%p YoY), 미디어 대행사 73%(+6%p YoY). 개선 요구(크리에이티브/미디어): 기술 투자 70/65%, 업스킬링 61/58%, 다른 인재 38/40%, 리더십·구조 38/31%, 상업 모델 개선 25/36%.
- 좌측 두 KPI와 우측 짝막대로 진단과 개선 요구 연결. Agent 개발·운영 벤더의 기술 및 역량 개선 비교에 재사용. 자기보고 인식으로 실제 역량이나 인과효과를 보장하지 않는다.
- [묶음](../../bronze/2026-12-02/bcg_agency_ai_readiness_ex6/) · 4.57/5, 2회 렌더링. 제목·글꼴·주석·여백 근사.

## 검증 및 제외
Python 3.13.5, matplotlib 3.10.8, pandas 2.2.3. PNG 4개 200dpi 실제 생성 및 확인. 격리 단위 테스트 6/6 통과. 현재 원격 medallion.py의 관련 함수 8개와 격리 실행 코드의 문자 길이 및 FNV-1a 지문 일치 확인 후 신규 manifest 및 색인 행 생성. 기존 99개 행 보존 병합, 원격 index/JSONL 101개 행 일치. 전체 저장소 로컬 검사는 미수행. 원격 파일 16/16 내용·Git blob SHA 일치, payload SHA256 2/2 일치. CI run 46714064897 마지막 조회 in_progress.

McKinsey: 최근 7/30일 탐색에서 Autonomous mobility 중복, Economic mobility Exhibit 3 SVGZ 미지원, Investing PDF 크기 제한, Beyond delivery PDF 링크 HTML 반환으로 신규 적격 원본 미확보.

Bronze 커밋 0c88d8a0ce3695d8e2398259dbddccf45ece1bc1. ZIP 27개 파일, SHA256 89ff923a4bfe90ae4a919721031e5c002f92ed03d5f4cea51a48a39f83c10751, 기존 Library 폴더에 보존 및 목록 재확인. 원본 도형은 저장하지 않음. 사용자 승인·승격·모델 학습 없음.
