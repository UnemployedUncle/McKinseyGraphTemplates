# Consulting Graph Template — 2026-12-06

신규 3/3건, Bronze 113, Silver 0, Gold 0, 원본 자체검증 46건(신규 3). 사용자 승인 없음. 최근 7일 이내 게시된 세 회사 자료 모두 선정. 시작 03:15:26 KST, 로컬 렌더링·단위 테스트·manifest 검증은 03:21:30경 완료. 신규 Bronze 커밋 `25d50f03737ad6d7dca16104dfcf9c8c2fe079a7`. 기존 110개 카탈로그 행 보존, 신규 3개 추가. 기존 준비 기록은 수정하지 않음.

## McKinsey — wealth cohort bubble matrix
- [공식 원문](https://www.mckinsey.com/industries/retail/our-insights/state-of-fashion) (2026-11-30), PDF 인쇄 p.20 오른쪽. 원본 스크린샷 확인.
- 가구당 자산(백만 USD) Q4 2019 → Q1 2026 및 공개 CAGR: Top 1% 25→40, 8%; 90–99% 4→5, 6%; 50–90% 0.6→1, 8%; Bottom 50% 0.03→0.06, 13%. 12개 공개값. 상위 1%는 절대 자산이 압도적이나 하위 50%의 공개 CAGR은 더 높다.
- 동일 크기 척도의 원, 직접 라벨, CAGR 열 및 전략 시사점 결합. 원 크기 함수 미공개로 면적 비례 및 최소 크기 근사. 자산은 소득이나 소비지출이 아님. 자산 반올림으로 CAGR 재계산값 차이 가능. 명목/실질 및 계층별 가구수는 패널 미공개.
- 고객군별 매출·자산 규모와 성장 비교에 재사용. 자체 점수 4.57/5 (verified), 사용자 검수 pending.

## BCG — banking revenue in play
- [공식 원문](https://www.bcg.com/publications/2026/ai-retail-banking-customer-behavior) (2026-12-03), Exhibit 2 공식 도형 직접 확인.
- 2025→2030, USD billion 및 공개 CAGR: Total in play 636→967, 8.7%; not in play 2030→2531, 4.5%. Americas 382→567, 8.2% / 1294→1590, 4.2%; EMEA 144→212, 8.1% / 465→562, 3.9%; APAC excluding China 110→188, 11.2% / 271→379, 7.0%. 24개 공개값. 모든 표시 지역에서 경쟁 노출 수익의 성장률이 더 높다.
- 2×4 소형 그룹 세로 막대, 공통 척도, CAGR 카드. 경쟁에 노출되는 매출 규모와 성장 전망을 동시 비교. 원본 썸네일의 실제 도형을 대체텍스트보다 우선. 2030은 모형 시나리오이며 손실 예상액이 아님. 2025 평균 환율, 중국 제외. 명목/실질 미공개. 지역 합계는 총량과 일치.
- 경쟁 노출/비노출 매출이나 자동화 가능/불가능 업무량 비교에 재사용. 자체 점수 4.57/5 (verified), 사용자 검수 pending.

## Bain — discretionary bonus consumer choices
- [공식 원문](https://www.bain.com/insights/how-consumers-would-indulge-themselves-after-a-windfall-bonus-snap-chart/) (2026-12-01), Snap Chart Flourish 30403003 실제 썸네일 직접 확인.
- 여행은 중국을 제외한 11/12 표시 패널에서 최다 선택. 중국 외식 43%, 개인 쇼핑 42%, 여행 36%. 이탈리아 여행 56%, 스페인 53%. 전체 36개 공개값. Bain Consumer Pulse Survey 2026년 5월: US n=1496, Mexico n=1434, APAC n=4528, Europe n=8965. 가상 일주일 소득 보너스, 즐거움을 위한 최대 3개 선택. 표시된 상위 3개만 보존하고 기타 값을 채우지 않음.
- 3×4 소형 차트, 패널마다 순위가 달라져도 동일 카테고리 색 유지. 전체 응답 중 비율이며 합계 100% 강제하지 않음. Europe average는 별도 집계로 개별 국가와 합산 금지. 실제 지출 금액이나 행동이 아님.
- 조직별 선호 기능 상위 3개 및 순위 역전 비교에 재사용. 자체 점수 4.57/5 (verified), 사용자 검수 pending.

## 검증과 제한
- Source/Neutral 6개 200dpi, 3차 실행 및 두 테마 시각 확인. 격리 단위 테스트 5/5 통과; 재사용 테스트에 pandas dtype FutureWarning (현재 실행 성공, 향후 테스트 입력 float 변환 필요). 데이터값/순서/단위/기간/분모, 중복·음수·비율 범위·지역합계·PNG·revision·변조 검출 확인.
- 원격 medallion.py 함수 8개와 격리본 문자 길이 및 FNV-1a 지문 동일. ingest/catalog로 신규 3개 manifest 및 신규 카탈로그 행 생성. DNS 제한으로 전체 저장소 로컬 clone/검증 불가. 기존 원격 110개 행 보존 병합; 원격 index와 JSONL 113행 일치, README 항목 모두 확인. 신규 24개 Git blob SHA 원격 tree에서 로컬과 일치; 원격 manifest payload 3/3 일치.
- GitHub main expected_sha / force=false 갱신 성공, main 재조회 확인. Actions run 47553415962 마지막 조회 in_progress (전체 CI 미확정). Silver/Gold 변경 없음; 모델 재학습·승인 대행 없음.
- 원본 이미지·로고·폰트 파일은 저장하지 않음. 재현은 픽셀 동일성 보증 아님. 제목/해설/폰트/여백 근사. BCG 경계선 생략, McKinsey 원 크기 근사. 세 차트 점수 5/5/5/5/4/4/4 = 4.57.

패키지 재실행 테스트 5/5 추가 통과. ZIP 36개 파일, SHA256 `b5b25ba77fa36b21759bbad03dc1b8d5d6ba1d0cf9f17a53d1b9dae8ff4204a8` 확인. Library 저장 및 목록 재조회 성공. Actions 최종 준비 기록 시 상태: completed / success.
