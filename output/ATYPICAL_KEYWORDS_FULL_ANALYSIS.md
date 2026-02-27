# 글로벌번장 비정형 키워드 분류·분석 결과 (전체)

> 분석 대상: 레이어A/B/C 재검색 10만건 + Zero Result 1천건  
> 목적: 검색 품질 개선을 위한 비정형 키워드(약어/신조어/별칭/동의어/유의어/언어차이/표기차이) 누락 없이 분류

---

## 1. 요약 통계

| 구분 | 건수 |
|------|------|
| 총 분석 쿼리 | 84,027 |
| 규칙 기반 분류 완료 | 19,138 |
| 수동 검토 대상 (LOW) | 64,889 |

### 카테고리별 규칙 매칭 건수
| CAT | 카테고리명 | 건수 |
|-----|-----------|------|
| CAT-01 | 굿즈/물건 명칭 약어 | 6,231 |
| CAT-02 | 아티스트/그룹 별칭 및 약어 | 9,751 |
| CAT-05 | 콘서트/이벤트명 약어 | 698 |
| CAT-06 | 팬덤 활동 용어 | 766 |
| CAT-07 | 앨범/콘텐츠 약어 | 453 |
| CAT-10 | 오타 / 표기 혼용 | 15 |
| CAT-11 | 플랫폼/유통 채널 특정 | 646 |
| CAT-13 | 특수문자 포함 | 578 |

---

## 2. CAT-01. 굿즈/물건 명칭 약어

검색 시스템에 등록된 공식 상품명과 달라 매칭 실패하는 팬덤 통용 약어.

| 검색어(문제) | 의미(정규화) | 비고 |
|-------------|-------------|------|
| 포카 | 포토카드 | 최빈도 |
| poca | photocard | 영어권/라틴계 |
| pc / pcs | photocard(s) | |
| 미공포 | 미공개 포토카드 | |
| 스밍포카 | 스트리밍 달성 포토카드 | 플랫폼 이벤트 |
| 응봉 | 응원봉 | |
| 라스 | 라이트스틱 | |
| 슬로 | 슬로건 | |
| 우치와 | 부채형 응원도구 (うちわ) | 일본어 유래 |
| pola / 폴라 | 폴라로이드 | |
| Polaroid | 폴라로이드 | 영문 표기 |
| MD / md | 굿즈, merchandise | |
| merch | 굿즈 | 영어권 |
| 키링 | 키체인, keychain | |
| 쿠션키링 | 쿠션형 키체인 | |
| 스탠디 | 아크릴 스탠드 | |
| 캔뱃지 | 캔 배지 | |
| 뱃지 | 배지, 핀버튼 | |
| 스트랩 | 폰/가방 스트랩 | |
| 엽서 | 엽서형 굿즈 | |
| 트레카 | 트레이딩 카드 | 일본 トレカ |
| 바인더 | 포카 홀더/바인더 | |
| 짭폴/짭폴라 | 짝퉁 폴라로이드 | |
| 리얼터치포카 | 리얼터치 포토카드 | 스키즈 특정 |
| 立牌 | 아크릴 스탠드 | 중국어 직수입 |
| ぬいぐるみ | 봉제인형 | 일본어 |
| バインダー | 바인더 | 일본어 |
| トレカ | 트레이딩 카드 | 일본어 |

---

## 3. CAT-02. 아티스트/그룹 별칭 및 약어

| 검색어(문제) | 의미(정규화) | 비고 |
|-------------|-------------|------|
| 블핑 / 블랙핑크 | BLACKPINK | |
| 스키즈 / skz | Stray Kids | |
| 몬엑 / 몬스타x | MONSTA X | |
| 제베원 / zb1 / zerobaseone | ZEROBASEONE | |
| 슈쥬 / 슈주 / sj | SUPER JUNIOR | |
| 방탄 / bts | BTS | |
| 세줄 / 세븐틴 | SEVENTEEN | |
| 투바투 / txt | TOMORROW X TOGETHER | |
| 엑소 / exo | EXO | |
| 뉴진스 / newjeans | NewJeans | |
| 에스파 / aespa | aespa | |
| 르세라핌 / le sserafim | LE SSERAFIM | |
| 아이브 / ive | IVE | |
| 엔믹스 / nmixx | NMIXX | |
| 프로미스나인 / fromis | fromis_9 | |
| 트레저 / 트루즈 | TREASURE | |
| 있지 / itzy | ITZY | |
| 갓세븐 / got7 | GOT7 | |
| 샤이니 / shinee | SHINee | |
| 빅뱅 / bigbang | BIGBANG | |
| 소녀시대 / girls generation | Girls' Generation | |
| 少女時代 | 소녀시대 | 한자 |
| (G)I-DLE / (g)i-dle / 기드릴 | (G)I-DLE | 괄호·대소문자 혼용 |
| 앤팀 / &team / &TEAM | &TEAM | 특수문자 |
| kiss of life | KISS OF LIFE | |
| loona | 이달의 소녀 | 영문 활동명 |
| day6 | DAY6 | |
| the boyz / 더보이즈 | THE BOYZ | |

---

## 4. CAT-03. 멤버 애칭/별명

| 검색어(문제) | 의미(정규화) | 비고 |
|-------------|-------------|------|
| rosie / 로제 | ROSÉ (블랙핑크) | |
| 태태 | V (방탄) | |
| tbl | The Black Label | 로제 소속 |
| MJ | 차민준 (ASTRO) | 이니셜 |
| 원웅냥 | 원우 (세븐틴) | |
| 구마유시 / gumayusi | T1 구마유시 | |

---

## 5. CAT-04. 유닛/멤버 조합 신조어

| 검색어(문제) | 의미(정규화) | 비고 |
|-------------|-------------|------|
| 95즈 | 95년생 멤버 조합 | |
| OT7 / OT9 | 그룹 전체 멤버 | |
| BSS | 세븐틴 유닛 | |

---

## 6. CAT-05. 콘서트/이벤트명 약어 및 신조어

| 검색어(문제) | 의미(정규화) | 비고 |
|-------------|-------------|------|
| 슴콘 | SM콘서트 / SM타운 | |
| 럽셀콘 | Love Yourself 투어 | BTS |
| tmi콘 | 태민 TMI 콘서트 | |
| 팝업 | 팝업스토어 | |
| 팬싸 / 팬사인 | 팬 사인회 | |
| 팬콘 / fancon | 팬콘서트 | |
| 팬미 / fanmeet | 팬미팅 | |
| 공방 | 공개방송 | |
| 생박 | 생일 파티/박스 | |
| 생카 | 생일 카페 | |
| muster / 머사터 / 머스터 | BTS 팬미팅 | |
| 럭드 / 럭키드로우 | Lucky Draw | |
| 타임캡슐 | SM 타임캡슐 콘서트 | |
| 드림쇼 | NCT DREAM 콘서트 | |

---

## 7. CAT-06. 팬덤 활동 용어

| 검색어(문제) | 의미(정규화) | 비고 |
|-------------|-------------|------|
| 영통 | 영상통화 팬사인회 | |
| 증사 | 증정 사인 | |
| 싸포 | 싸인포토 | |
| 싸폴 | 싸인 폴라로이드 | |
| 특전 | 특별 전시/구매 특전 | |
| POB / pob | Purchase On Benefit | |
| 역조공 | 역방향 조공 | |
| 양도 | 굿즈 양도 | |
| 합 | 합포/합사 | |
| 네모즈샵 | 네모 앨범 구매처 | 스키즈 |
| 네모앨범 | NEMO 앨범 | 스키즈 |

---

## 8. CAT-07. 앨범/콘텐츠 약어

| 검색어(문제) | 의미(정규화) | 비고 |
|-------------|-------------|------|
| cle / clè | Map of the Soul: Persona | BTS |
| 데못죽 | 데뷔 못 해도 괜찮아 | 드라마 |
| 논제로섬 | Non-Zero Sum | 앨범/곡 |
| proof | BTS Proof 앨범 | |
| muse | BTS Jimin MUSE | 앨범 |
| 불우한 삶 | 웹툰/드라마 | |
| 열여덟의 침대 | 웹툰 | |

---

## 9. CAT-08. 국가별/언어별 표기 차이

| 검색어(문제) | 의미(정규화) | 비고 |
|-------------|-------------|------|
| 원피스 코라존 / corazon / 코라손 / 로시낭트 | 원피스 캐릭터명 | 스페인어↔한글 |
| 소울 이터 / 영혼 먹는 사람 | Soul Eater | 영↔한 |
| Born Gene | 김재중 앨범 | |
| Corazon | 원피스 캐릭터 | |
| koichi | 태양 협업 아티스트 | |
| 트루즈 | TREASURE (트레저) | 발음 표기 |
| nct wish / NCT WISH | NCT WISH | 공식명 |
| uichiwa | 우치와(うちわ) | 로마자 표기 |
| サカモトデイズ | 사카모토 데이즈 | 일본어 |
| JungKook / JeongKuk | 정국 | 로마자 혼용 |
| monsta x / monsta-x | MONSTA X | 하이픈 |

---

## 10. CAT-09. 단어 순서 역전 / Semantic Drop

맥락 추가·순서 변경 시 검색 결과 소멸.

| query_before (실패) | query_after (성공) | 유형 |
|---------------------|-------------------|------|
| Samsonite x c lite | Samsonite c lite | 불필요 토큰 제거 |
| 태민 Polaroid | 태민 move | 앨범/굿즈 변경 |
| 트레저 공방 | 점보 트루즈 | 완전 재검색 |
| unit photocard | 태연 sm | 그룹·멤버 변경 |
| 리얼터치포카 방찬 | nemo | 약어→공식명 |
| 스키즈 산타 포카 합 | 스키즈 포카 합 | 조합 단순화 |
| GQ Lee Kang In | GQ Kang In | 이름 축약 |
| BLUELOCK plush Isagi | BLUELOCK plush yoichi | 캐릭터 변경 |

---

## 11. CAT-10. 오타 / 표기 혼용

| 검색어(문제) | 의미(정규화) | 비고 |
|-------------|-------------|------|
| teamin / teamib / teaming | taemin | 오타 |
| T1 fei / t1 paker | T1 faker | 오타 |
| Aniteez | ATEEZ | 오타 |
| Undercover scrab / srab / scab | Undercover scarf | 연속 오타 |
| Seonghwa seonghaa / seonghqa | Seonghwa | 오타 |
| Signed album park jiBook / j'inond | 박지훈 | 오타 |
| POLARIOD | POLAROID | 오타 |
| lighstick | lightstick | 오타 |
| stiker | sticker | 오타 |
| photocard / photcar | photocard | 오타 |
| Nct rẹnjun | NCT Renjun | 특수문자 오타 |
| Chuang asiq | Chuang Asia | 오타 |
| bigban | BigBang | 탈락 |
| Mamamoo anniversarys | anniversary | 오타 |
| Kyochon / kyochon | 교촌 (변우석 브랜드) | |

---

## 12. CAT-11. 플랫폼/유통 채널 특정 표현

| 검색어(문제) | 의미(정규화) | 비고 |
|-------------|-------------|------|
| 위드뮤 / withd | With:D | 음악 플랫폼 |
| soundwave | 사운드웨이브 | 유통사 |
| ktown / ktown4u | Ktown4U | K-pop 유통 |
| weverse / Weversec | Weverse | HYBE |
| melon | 멜론 | 음원사 |
| makestar / 메이크스타 | Makestar | 크라우드펀딩 |
| whosfan / fanplee | Whosfan / Fanplee | 팬 플랫폼 |
| hmv | HMV | 일본 유통 |
| oliveyoung | 올리브영 | |
| tower record | 타워레코드 | |
| 네이버 / naver | 네이버 | |
| gs25 | GS25 | 편의점 한정 |

---

## 13. CAT-12. 외래어/다국어 직수입 표현

| 검색어(문제) | 의미(정규화) | 비고 |
|-------------|-------------|------|
| 立牌 | 아크릴 스탠드 | 중국어 |
| ぬいぐるみ | 봉제인형 | 일본어 |
| うちわ | 부채 | 일본어 |
| トレカ | 트레이딩 카드 | 일본어 |
| 店舗特典 | 점포 특전 | 일본어 |
| 一番くじ | 일번쿠지 | 일본어 |
| 楽-STAR | 스키즈 앨범 | 한자 |
| Bông tai / Hoa tai | 귀걸이 (베트남어) | |
| 创造营亚洲 | Chuang Asia | 중국어 |
| 少女時代 | 소녀시대 | 한자 |

---

## 14. CAT-13. 특수문자 포함

| 검색어(문제) | 의미(정규화) | 비고 |
|-------------|-------------|------|
| (G)I-DLE | (G)I-DLE | 괄호 |
| &team | &TEAM | 앤드 |
| Girls' generation | Girls' Generation | 아포스트로피 |
| D-Day | BTS D-DAY | 하이픈 |
| BTS me myself & i | 앨범명 | 특수문자 |
| #WHIPLASH | 해시태그 | |
| \[미개봉\] | 상태 표기 | 대괄호 |

---

## 15. Zero Result 데이터에서 발견된 추가 패턴

| 검색어 | 분류 | 의미 |
|--------|------|------|
| nct wish uichiwa | CAT-08 | 우치와 로마자 |
| 少女時代 | CAT-08 | 소녀시대 한자 |
| aespa ステッカー | CAT-12 | 스티커 일본어 |
| aespa 돔손 / ドムソン | CAT-08 | 도무송 표기 |
| 불우한 삶 | CAT-07 | 웹툰 |
| 一番くじ 地上の轟音 | CAT-12 | 일번쿠지 |
| Bông tai / Hoa tai | CAT-12 | 베트남어 귀걸이 |
| Gen.g | CAT-10 | Gen.G 오타 |
| 욕성재 | CAT-10 | 육성재 오타? |
| 수인폴라 | CAT-01 | 수인+폴라 |
| POLARIOD | CAT-10 | POLAROID 오타 |
| illit brcaelet | CAT-10 | bracelet 오타 |

---

## 16. 검색 품질 개선 권장사항

1. **동의어/별칭 사전 구축**: CAT-01~02 패턴을 검색 시스템 동의어 테이블에 추가
2. **정규화 규칙**: pc→photocard, 포카→포토카드, skz→Stray Kids 등
3. **순서 무시 검색**: 핵심 토큰만 추출 후 AND 매칭
4. **오타 교정**: Levenshtein 또는 인기 오타 목록 기반 자동 보정
5. **다국어 매핑**: 立牌↔아크릴스탠드, 少女時代↔소녀시대 등

---

## 17. 파일 구성

| 파일 | 설명 |
|------|------|
| `atypical_keywords_classified.csv` | 전체 분류 결과 |
| `atypical_low_confidence.csv` | 수동 검토 대상 (LOW) |
| `ANALYSIS_REPORT.md` | 카테고리별 샘플 집계 |
| `ATYPICAL_KEYWORDS_FULL_ANALYSIS.md` | 본 상세 분석 문서 |
