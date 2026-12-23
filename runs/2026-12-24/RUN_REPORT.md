# Consulting Graph Template | 2026-12-24 준비 기록

준비 시작 03:10:41 KST, 신규 bundle 로컬 ingest/validate 및 동일 입력 중복 방지 확인 03:15:45 KST, 독립 패키지 렌더링 재검증 03:19:24 KST 직전 완료. 신규 재현 3/3건, 원본 정량 패널 자체검증 3/3건, GitHub Bronze 3/3건 적재 및 원격 파일 재조회 성공. 기존 Bronze 149→152, Silver 0, Gold 0, 원본 자체검증 82→85 (55.9%). 검수 승인 없음; 모두 pending, training_eligible=false.

## 1. McKinsey: 신규 채널의 성장과 전망
- 발행 2026-11-30. The State of Fashion 2027, PDF p.76 좌측 하단 정량 패널(0-based 75). [공식 PDF](https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf#page=76).
- 2024 3, 2025 29, 2026E 약 54백만 방문. 원문 성장 주석 +88%. 54/29-1=86.2%이므로 공개 반올림값으로 재산출한 값과 원문 주석 차이를 명시. 2026은 전망이며 방문이 매출 또는 고유 사용자 수를 의미하지 않음. SEMrush 상위 500개 패션 사이트; 2026 YTD September. 원본 스크린샷 직접 확인. 원래 PDF의 대형 수치와 본문은 재현 범위에서 제외.
- 표현: 세로 막대, 과거/전망 색 분리, 0 기준선, 데이터 위치 기반 성장 화살표, 전망값 ~ 표시. 재사용: Agent 기능별 유입/완수 건수 실적과 전망을 연결. 정확한 증가율은 반올림 전 값으로 계산. 자체 점수 4.71/5.
- [템플릿](https://github.com/UnemployedUncle/McKinseyGraphTemplates/tree/main/bronze/2026-12-24/mckinsey_fashion_ai_referrals_p76)

## 2. BCG: 이용 감소의 이유와 우선순위
- 발행 2026-12-09. Global Gaming Report 2027, Exhibit 6 정량 막대 패널. [공식 보고서](https://www.bcg.com/publications/2026/video-gaming-report-revenue-per-hour).
- 2026/2025: 여가시간 부족 50/51, 관심 감소 33/28, 과다 이용 인식 28/29, 금전 부족 17/11, 원하는 게임 부재 6/14, 구독 취소 7/4, 친구 중단 4/5 (%). 분모는 이용시간 감소 예상자. 전체 표본은 2025 n=1,972, 2026 n=2,850이며 하위 집단 표본은 미공개. 복수 이유로 합계 100% 아님.
- 핵심: 시간 부족이 금전 부족보다 더 빈번하게 지목되므로 가격 정책과 함께 짧은 시간에 맞춘 경험 설계를 검토. 응답은 실측 행동/인과가 아님. 공식 499×318 이미지 직접 확인. 우측 해석 박스 제외, 둥근 막대 끝과 글꼴 근사.
- 표현: paired horizontal bar, 공통 0축, 2026/2025 순서 및 원래 항목 순서 유지, 값 직접 표시. 재사용: Agent 미사용·중단 사유를 이전 조사와 비교하여 개발 우선순위 및 사용자 수용 방안 선정. 자체 점수 4.57/5.
- [템플릿](https://github.com/UnemployedUncle/McKinseyGraphTemplates/tree/main/bronze/2026-12-24/bcg_gaming_reasons_less_ex6)

## 3. Bain: 평균이 가리는 AI 수용 태도의 양극화
- 발행 2026-12-21. You Can Trust Us: Established Media’s Edge in the AI Age, Figure 1 Combined US and UK. [공식 보고서](https://www.bain.com/insights/you-can-trust-us-established-medias-edge-in-the-ai-age/) · [공식 그래프](https://public.flourish.studio/visualisation/30833359/thumbnail).
- 2025/2026: 완전 거부 27/35, 덜 이용 32/25, 동일 31/25, 더 이용 6/9, 매우 이용 3/5 (%). 완전 거부 +8%p, 긍정 응답 합계 9→14% (+5%p). 모두 공개 반올림값; 두 행의 합은 각각 99%. 표시 폭만 100%로 정규화하고 레이블은 그대로 유지. 원본 공식 썸네일 직접 확인, 국가 탭/hover 미재현.
- 조사: 2025 May US n=5,089 UK n=3,071; 2026 June US n=1,000 UK n=1,000. 9개 미디어 형식의 비가중 평균, 개인 수준의 전환율이 아니며 일부 형식 분류 변경에 주의.
- 표현: 두 기간의 100% 누적 가로 막대, 부정 빨강·중립 회색·긍정 보라색, 구간 내부 숫자. 재사용: 기능별 AI 사용 의향 5점 분포의 변화와 극단 응답을 비교해 HITL 및 도입 방안을 검토. 자체 점수 4.71/5.
- [템플릿](https://github.com/UnemployedUncle/McKinseyGraphTemplates/tree/main/bronze/2026-12-24/bain_media_ai_polarization_fig1)

## 4. 검증 및 제한
- 최신 7일 우선 검색. McKinsey 12/18 경제 설문은 정량 표까지 확인했으나 링크가 PDF 원본을 반환하지 않아 시각 확인 실패; 30일 범위의 p.76으로 확장. BCG 12/14 DRAM Exhibit 1/2는 카탈로그 중복이고 최근 7일 검색에서 신규 적격 정량 차트 미확보, 30일 범위의 Gaming Exhibit 6으로 확장. Bain 12/21 Luxury Figure 6의 GIF 접근 실패 후 같은 날 Media Figure 1을 선정. 3개 출처/그림 조합 모두 기존 카탈로그 149건과 대조, 중복 없음.
- CSV 27개 공개값, 추가 McKinsey 공개 주석 1개는 설정에 provenance를 기록. 도형 판독값·합성 관측값 없음. Bain 정규화는 표시 폭에만 적용. 3개 chart.py의 공통 코드, Source/Neutral 6 PNG (200dpi) 각각 두 번 렌더링 및 직접 확인. 두 번째 실행에서 범례 순서와 제목 배치 및 화살표 재사용 방식 수정. 원본 자체점수 7항목은 각 validation.json에 기록. 원본 비교 대상은 명시된 정량 패널이며 전체 기사 레이아웃이나 인터랙티브 기능 재현 아님.
- Python 3.13.5, matplotlib 3.10.8, pandas 2.2.3. 로컬 데이터/렌더/재사용 시험 3/3 통과. 패키지 독립 시험 3/3 및 렌더 SHA256 6/6 일치. 독립 시험 최초 실행에서 import가 __pycache__를 생성하여 immutable bundle 검증 실패; 패키지 시험에 sys.dont_write_bytecode 및 -B 적용하고 생성 캐시 제거 후 재실행 성공. 원격 Bronze 파일 변경 없음.
- 전체 로컬 clone은 DNS 실패. 직전 패키지에서 확보한 medallion.py의 Git blob SHA ff0e1bc76f3b29732134f4e82cea29adb30fc788가 현재 원격 스크립트와 일치. 해당 코드로 격리 ingest/validate, 동일 입력 중복 방지 검사를 수행하고 스크립트 생성 신규 색인 행을 기존 색인에 병합. ZIP의 당일 전용 색인은 원격 전체 카탈로그 대체용이 아님.
- 연결 도구의 한 호출에서 호출 횟수 제한 발생하여 배치로 분리 후 정확한 SHA로 모든 Blob 생성 및 대조. 현재 HEAD를 부모로 expected_sha 및 force=false로 업데이트. 원격 tree 비교: 기존 1,304개 중 1,301개 보존, 기존 색인 3개 변경, 신규 파일 24개 추가, 신규 파일 원격 blob SHA 24/24 일치, Manifest 3개 재조회, 삭제 없음. 새 커밋 83a24f9aa2094de9e6cd887fe1dd629d8e90b08c.
- GitHub Actions [run 51404849428](https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/51404849428): 마지막 조회 단위 테스트 및 전체 메달리온 검사 성공, 전체 렌더 및 아티팩트 업로드는 미완료. 전체 CI 성공은 아직 주장하지 않음.
- 원본 이미지·로고·폰트·외부 모델 학습은 저장/실행하지 않았음. Silver/Gold 승격 없음. 사용자 검수 및 실제 수신 여부 미확인.

## 재사용 및 전달
`python chart.py --theme source --output source.png --dpi 200`, `--theme neutral` 사용. `data.csv`, `config.json`을 복사본에서 수정. `python -B test_templates.py` 및 `python scripts/medallion.py validate`로 당일 패키지 검증. Source/Neutral 이미지와 contact.png 포함.
[GitHub 적재 커밋](https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/83a24f9aa2094de9e6cd887fe1dd629d8e90b08c) · [카탈로그](https://github.com/UnemployedUncle/McKinseyGraphTemplates/blob/main/catalog/README.md).
