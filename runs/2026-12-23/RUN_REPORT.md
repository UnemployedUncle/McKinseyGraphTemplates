# Consulting Graph Template | 2026-12-23 준비 기록

신규 3/3건 렌더링 및 원본 비교 자체검증 통과, GitHub Bronze 3건 적재. 누적 Bronze 149, Silver 0, Gold 0, 자체검증 통과 82 (55.0%). 사용자 검수 pending, training_eligible=false. GitHub Bronze 커밋: https://github.com/UnemployedUncle/McKinseyGraphTemplates/commit/f59078f45de58d23ee3c5b24e3ff4e97efb36c77.

## McKinsey — 상대 성장 추세 (4.57/5)
- [The State of Fashion 2027, p.74](https://www.mckinsey.com/~/media/mckinsey/industries/retail/our%20insights/state%20of%20fashion%202027/sof2027-pdf.pdf#page=74), 2026-11-30 발행, 2019–2025 지수. 미국 약 162, 브라질 150, 프랑스 143, 일본 134, 영국 120. 각국 자체 2019=100으로 상대적 추세만 비교. 5개 기준값은 reported, 30개는 화면 좌표 판독 ±2 index points; 원시 등록 수 미공개. 서로 다른 법적 등록 사건을 동일 지표로 단정하지 않는다.
- 5개 선의 종점 직접 레이블, 공통 90–170 축. 상품군·거래량·Agent 실행량 기준연도 대비 변화를 분석할 때 재사용.

## BCG — 집단별 소비 격차와 배수 (4.57/5)
- [Global Gaming Report 2027, Exhibit 3](https://www.bcg.com/publications/2026/video-gaming-report-revenue-per-hour), 2026-12-09 발행. 2025 지출, 2026년 7월 조사 11개 시장 2,850명. Gen Z 305→523 USD, Millennials 303→512, Gen X 201→377 (자녀 없음 vs 12세 미만 자녀의 부모); 공개 세대 평균 414, 424, 268. 배수는 1.7x, 1.7x, 1.9x. 6개 지출값과 3개 독립 평균값 reported. 평균값은 CSV에서 집단별 2회 반복되어 독립 관측값 9개다.
- 그룹 막대와 비교 배수, 별도 전체 평균 배지. 거래선·Agent 사용 집단별 인당/건당 경제적 가치 비교에 재사용. 부모의 자녀 지출 포함 가능성, 자기보고·집단 구성 차이, 세대별 표본수 미공개. 인과효과 아님. 원본의 정량 패널만 재현, 우측 설명 상자 제외.

## Bain — 시장 총량과 상품군 성장 격차 (4.71/5)
- [China Shopper Report 2026, Vol.2, Figure 3, 인쇄 p.6](https://www.bain.cn/pdfs/202612090837248635.pdf#page=8), [공식 게시 페이지](https://www.bain.cn/news_info.php?id=2220) 2026-12-10. 2026년 Q3 누적 전년 동기 대비 도시 FMCG 금액 성장률: 전체 +0.1%, 포장식품 +2.1%, 음료 −2.2%, 개인용품 +0.8%, 가정용품 −0.3%. 공개값 25개. 2026년 개인용품 칫솔 가중치 조정 유의.
- 부문별 그룹 막대와 공통 0축, 4개 과거 기간은 회색, 최신 YTD 적색. 거래 포트폴리오 상품군별 성장률 비교에 활용. 성장률 합산 금지, 전체는 전체 매출에서 계산.

## 검증 및 제한
세 회사 모두 최근 7일 후보에서 적격 신규 원본을 확보하지 못해 30일로 확장했다. McKinsey 최근 경제·은행 기사 원본 차트 접근 실패, BCG 최근 후보 개념도/중복 보고서, Bain 최근 후보 접근 제한 또는 이전 적재본 중복. 공식 원본 PDF 스크린샷 2개 및 BCG 공식 이미지 1개 직접 확인. 원본 이미지·로고·폰트 미저장. 총 독립 reported 값 39개(5+9+25), digitized_estimate 30개, synthetic 0개. 6개 PNG를 200dpi 실제 렌더링하고 두 테마를 모두 시각 점검했다. 초기 McKinsey 연도 문자열/정수 타입 불일치 수정, BCG 배수 화살표·막대 배치 개선. 두 차례 성공 렌더링(맥킨지 최초 실패 1회 별도). 로컬 unittest 2/2 통과(세 차트별 하위검사, 데이터/렌더·PNG 검증 및 의미검사). 현행 원격 medallion.py blob SHA 일치 확인 후 격리 ingest/validate 및 동일 입력 재적재 방지 검사 완료. 신규 24개 원격 blob SHA 일치, 기존 비색인 blob 1,275개 보존. 전체 clone은 DNS 문제로 실패했으므로 카탈로그의 기존 항목을 유지하고 로컬 스크립트 생성 신규 항목만 병합했다. GitHub Actions #140: https://github.com/UnemployedUncle/McKinseyGraphTemplates/actions/runs/51135097609 (마지막 원격 조회 당시 queued; 전체 CI 성공 미확인). 원본 검수는 사용자 승인과 별개다.

## 준비본 영구 보존 및 CI 상태
ZIP을 Library에 저장하고 재다운로드한 실제 SHA256이 로컬 ZIP과 일치했다. 개별 contact.png의 Library 업로드는 403으로 실패했지만 ZIP 내부에 미리보기 및 생성 PNG 6개가 모두 있다. ZIP은 당일 후보 3건의 격리 카탈로그를 포함하므로 전체 GitHub 카탈로그 대체에 사용하지 않는다. CI 최신 조회: in_progress / 결론 미확정. 단위 테스트 및 메달리온 검사는 성공 확인, 전체 렌더/아티팩트는 개별 단계 기록 참조. 사용자 실제 수신 미확인.
