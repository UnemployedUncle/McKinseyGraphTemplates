# 2026-12-01 Consulting Graph Template — 준비 기록

2/3 완료. Bronze 99, Silver 0, Gold 0, 자체 원본 비교 통과 누적 32(신규 2). 준비 목표 미달, 두 건 전달 가능. 사용자 검수 pending.

## Bain Figure 1
- 2026-11-16 게시, 2026년 6월 미국 소비자 조사 전체 n=500; 해당 문항의 유효 분모 미공개.
- [공식 원문](https://www.bain.com/insights/in-us-healthcare-consumer-loyalty-is-up-for-grabs-us-front-line-of-healthcare-2026/) · Flourish 30558073 정적 도형 직접 확인.
- 선호 이유별 공개 비중: 신뢰 의료진 79, 이력 이해 65, 진료 품질/평판 60, 통합 기록 59, 서비스 경험 55, 진료 조율 50, 위치 47, 경제적 선택 25(%). 독립 응답 비중이며 합계 강제 없음.
- 내림차순 가로 막대, 상위 2개 강조. Agent 사용자 유지 및 선호 이유 분석에 재사용. 응답 비중은 인과효과나 유지율이 아님.
- [묶음](../../bronze/2026-12-01/bain_healthcare_preference_drivers_fig1/) · 4.57/5, 두 차례 렌더링; 레이블 줄바꿈 및 원본 인터랙션 차이.

## BCG Slideshow asset 02
- 2026-11-20 게시, 2026년 9월 모델. [공식 원문](https://www.bcg.com/publications/2026/ai-data-center-supply-demand-outlook). 실제 그림 파일명 nov-2026-02.png로 식별.
- 글로벌 DC 공급 총량 2025~2031: 88,107,132,161,197,238,286GW. 구성 4개 및 총량, 우측 driver CAGR 4개 공개값 보존. 2028–2030 표시 구성 합계와 총량 1GW 차이 유지.
- 공급 모델의 구성과 수요 동인 CAGR을 분리. 총량 CAGR은 끝값에서 계산한 약 22%. 중국 및 암호화폐 시스템 제외, critical IT load 기준. 전망은 확정 실적 아님.
- [묶음](../../bronze/2026-12-01/bcg_dc_supply_mix_slide2/) · 4.57/5, 두 차례 렌더링; 색상, 제목, 여백 근사. 인프라 용량과 워크로드 믹스 계획에 재사용.

## 실행 검증
실제 Python 실행과 200dpi PNG 4개 시각 확인, 격리 단위 테스트 6/6 통과, 구성 파일 SHA256 14개 및 payload 2개 일치, 원격 tree Git blob 16/16 일치. 원격 manifest 재조회 및 catalog/JSONL 99행 일치. 원격 전체 CI는 Actions run 46484308891의 조회 상태 in_progress/미확정. 로컬 전체 저장소 검사는 DNS 제한으로 미실행. 신규 행은 원격 medallion 함수 격리 실행 결과이며 기존 카탈로그와 보존 병합함.

McKinsey는 최근 7/30일 조사에서 적격 신규 원본 확보 실패. 은행 PDF 기존 그림 중복 및 다른 원본 접근 제한.

Bronze 커밋: 63cd038141541173f583452c980bcdfa62311165. 아카이브: Consulting_Graph_Template_2026-12-01_PREPARED.zip, SHA256 d607dc9c648eaa73ee0a5bc3413924af23d0585256ca98fb91cefaeb991a40be; 기존 Library 폴더에 보존. PNG는 Git에 올리지 않음. Silver/Gold 승격 및 학습 미수행.
