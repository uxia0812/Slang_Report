# 글로벌번장 비정형 키워드 분류 프로젝트

검색 품질 개선을 위한 비정형 키워드(약어/신조어/별칭/동의어/유의어 등) 분류·분석 도구입니다.

## 처리 흐름

```
classify.py 실행
    ↓
query_before 읽기
    ↓
규칙 기반 1차 분류 (비용 0)
    → 명확한 케이스 → 바로 확정
    ↓
애매한 케이스 → Claude API 호출 (선택, --api)
    ↓
confidence LOW → 별도 파일 분리 (수동 검토)
```

## 사용법

### 1. 단일 CSV 분류

```bash
# query_before 컬럼 사용 (기본)
python classify.py input.csv -o classified.csv -l low_conf.csv

# failed_query 컬럼 사용 (레이어 A/B)
python classify.py input.csv -c failed_query

# search_term 컬럼 사용 (Zero Result)
python classify.py input.csv -c search_term
```

### 2. 전체 데이터 분석 (4개 파일 일괄)

```bash
python analyze_atypical.py
```

입력 파일 경로는 스크립트 내 `paths` 변수에 정의되어 있습니다.

### 3. Claude API 연동 (애매한 케이스)

```bash
python classify.py input.csv --api
```

※ API 연동 코드는 `classify.py` 내 `use_api` 분기에 TODO로 남겨져 있습니다.

## 출력 파일

| 파일 | 설명 |
|------|------|
| `classified_output.csv` | 분류 결과 전체 |
| `low_confidence_review.csv` | LOW 확신도 (수동 검토) |
| `output/atypical_keywords_classified.csv` | analyze_atypical.py 전체 결과 |
| `output/ATYPICAL_KEYWORDS_FULL_ANALYSIS.md` | 상세 분석 문서 |

## 분류 카테고리 (CAT-01 ~ CAT-13)

- **CAT-01**: 굿즈 약어 (포카, pcs, 응봉, md 등)
- **CAT-02**: 아티스트 별칭 (스키즈, zb1, 방탄 등)
- **CAT-03**: 멤버 애칭
- **CAT-04**: 유닛/멤버 조합
- **CAT-05**: 콘서트/이벤트 약어 (슴콘, 팬싸, 공방 등)
- **CAT-06**: 팬덤 활동 (영통, POB, 양도 등)
- **CAT-07**: 앨범/콘텐츠 약어 (데못죽, proof 등)
- **CAT-08**: 국가별/언어별 표기 차이
- **CAT-09**: 단어 순서 역전 / Semantic Drop
- **CAT-10**: 오타 / 표기 혼용
- **CAT-11**: 플랫폼 특정 (위드뮤, weverse 등)
- **CAT-12**: 외래어 직수입 (立牌, ぬいぐるみ 등)
- **CAT-13**: 특수문자 포함

자세한 기준은 `TASK.md`를 참고하세요.
