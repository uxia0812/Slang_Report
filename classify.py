#!/usr/bin/env python3
"""
글로벌번장 비정형 키워드 분류기

처리 흐름:
1. query_before 읽기
2. 규칙 기반 1차 분류 (빠른 처리, 비용 0) → 명확한 케이스 확정
3. 애매한 케이스만 Claude API 호출 (선택적)
4. confidence LOW인 것만 별도 파일로 분리 → 수동 검토 대상
"""

import csv
import json
import re
import os
import argparse
from pathlib import Path
from typing import Optional
from collections import defaultdict

# --- 규칙 기반 사전 (CAT-01 ~ CAT-12) ---

# CAT-01: 굿즈/물건 명칭 약어 (소문자/대소문자 무시 매칭)
CAT01_GOODS = {
    "포카", "poca", "pcs", "pc ", " pc", "미공포", "스밍포카", "응봉", "라스", "슬로",
    "우치와", "pola", "폴라", "md ", " md", "merch", "키링", "스탠디", "뱃지", "캔뱃지",
    "스트랩", "타페", "tapestry", "엽서", "트레카", "짭폴", "짭폴라", "리얼터치포카",
    "바인더", "バインダー", "立牌", "ぬいぐ루미", "トレカ"
}

# CAT-02: 아티스트/그룹 별칭
CAT02_ARTIST = {
    "블핑", "블랙핑크", "스키즈", "skz", "몬엑", "몬스타x", "몬스타엑스",
    "제베원", "제배원", "zb1", "zerobaseone", "슈쥬", "슈주", "sj",
    "방탄", "bts", "세줄", "세븐틴", "투바투", "txt", "엑소", "exo",
    "뉴진스", "newjeans", "케플러", "kep1er", "에스파", "aespa",
    "르세라핌", "le sserafim", "아이브", "ive", "fromis", "프로미스나인",
    "엔믹스", "nmixx", "갓세븐", "got7", "샤이니", "shinee",
    "빅뱅", "bigbang", "girl's generation", "소녀시대", "少女時代",
    "디아이콘", "day6", "있지", "itzy", "트레저"
}

# CAT-03: 멤버 애칭 (일부 예시)
CAT03_MEMBER = {"rosie", "로제", "태태", "뷔", "지민", "정국", "RM", "제이홉", "석진"}

# CAT-05: 콘서트/이벤트 약어
CAT05_EVENT = {
    "슴콘", "럽셀콘", "팝업", "팬싸", "팬사인", "팬콘", "팬미", "fanmeet",
    "생박", "생카", "공방", "타임캡슐", "커넥트엑스", "더커넥트",
    "드림쇼", "럭드", "럭키드로우", "muster", "머사터", "머스터"
}

# CAT-06: 팬덤 활동 용어
CAT06_FANDOM = {
    "영통", "증사", "싸포", "싸폴", "특전", "pob", "역조공", "양도",
    "합사", "단체", "스밍", "총공", "입덕", "탈덕", "최애", "차애",
    "직캠", "네모즈샵", "네모앨범", "합 ", "합팝", "합팝업"
}

# CAT-07: 앨범/콘텐츠 약어
CAT07_ALBUM = {
    "cle", "clè", "데못죽", "논제로섬", "proof", "muse", "muse pob",
    "불우한 삶", "불우한살", "열여덟의 침대"
}

# CAT-11: 플랫폼 특정 표현
CAT11_PLATFORM = {
    "위드뮤", "withd", "soundwave", "ktown", "weverse", "melon",
    "hanteo", "makestar", "메이크스타", "whosfan", "fanplee", "애플뮤직",
    "hmv", "oliveyoung", "gs25", "네이버", "naver", "tower record"
}

# CAT-12: 외래어 직수입
CAT12_FOREIGN = {"立牌", "ぬいぐるみ", "うちわ", "トレカ", "バインダー", "店舗特典", "一番くじ"}


def _query_contains_any(q: str, terms: set, case_sensitive: bool = False) -> Optional[str]:
    """쿼리에서 terms 중 하나라도 포함하면 해당 term 반환"""
    t = q if case_sensitive else q.lower()
    for term in terms:
        tt = term if case_sensitive else term.lower()
        if tt in t or (len(tt) > 2 and re.search(rf'\b{re.escape(tt)}\b', t, re.I)):
            return term
    return None


def _classify_by_rule(query: str) -> tuple[Optional[str], Optional[str], Optional[str], str]:
    """
    규칙 기반 1차 분류.
    Returns: (cat_id, cat_name, inferred_meaning, confidence)
    """
    q = query.strip()
    q_lower = q.lower()

    # CAT-01: 굿즈 약어
    for term in CAT01_GOODS:
        if term.lower() in q_lower or term in q:
            meaning = {
                "포카": "포토카드",
                "poca": "photocard",
                "pcs": "photocards",
                "pc ": "photocard",
                "미공포": "미공개 포토카드",
                "스밍포카": "스트리밍 달성 포토카드",
                "응봉": "응원봉",
                "우치와": "부채형 응원도구(うちわ)",
                "폴라": "폴라로이드",
                "pola": "폴라로이드",
                "md ": "굿즈, merchandise",
                "merch": "굿즈",
                "키링": "키체인",
                "스탠디": "아크릴 스탠드",
                "싸폴": "싸인 폴라로이드",
                "짭폴": "짝퉁 폴라로이드",
            }.get(term, term)
            return ("CAT-01", "굿즈/물건 명칭 약어", meaning, "HIGH")

    # CAT-02: 아티스트 별칭
    for term in CAT02_ARTIST:
        if term.lower() in q_lower or term in q:
            return ("CAT-02", "아티스트/그룹 별칭 및 약어", f"{term} → 그룹/아티스트 공식명", "HIGH")

    # CAT-05: 이벤트 약어
    for term in CAT05_EVENT:
        if term.lower() in q_lower or term in q:
            return ("CAT-05", "콘서트/이벤트명 약어 및 신조어", f"{term} → 이벤트/콘서트 관련", "HIGH")

    # CAT-06: 팬덤 활동
    for term in CAT06_FANDOM:
        if term.lower() in q_lower or term in q:
            return ("CAT-06", "팬덤 활동 용어", f"{term} → 팬덤 거래/활동 용어", "HIGH")

    # CAT-07: 앨범 약어
    for term in CAT07_ALBUM:
        if term.lower() in q_lower or term in q:
            return ("CAT-07", "앨범/콘텐츠 약어", f"{term} → 앨범/콘텐츠명", "HIGH")

    # CAT-11: 플랫폼
    for term in CAT11_PLATFORM:
        if term.lower() in q_lower or term in q:
            return ("CAT-11", "플랫폼/유통 채널 특정 표현", f"{term} → 유통/플랫폼 관련", "HIGH")

    # CAT-12: 외래어 직수입
    for term in CAT12_FOREIGN:
        if term in q:
            return ("CAT-12", "외래어/다국어 직수입 표현", f"{term} → 일본어/중국어 직수입", "HIGH")

    # CAT-10: 오타 패턴 (예: 주현→주헌, teamin→taemin)
    if re.search(r'teamin|teamib|teaming', q_lower):
        return ("CAT-10", "오타 / 표기 혼용", "teamin/teamib/teaming → taemin 오타", "HIGH")
    if re.search(r'paker|fei\s', q_lower):
        return ("CAT-10", "오타 / 표기 혼용", "faker 관련 오타", "MEDIUM")

    # CAT-09: 단어 순서/맥락 추가 (query_after와 비교 필요)
    # → API 또는 후처리에서 판단

    # CAT-13: 특수문자
    if re.search(r'[\[\]❌*\\\(\)]|[\u200b-\u200d\ufeff]', q):
        return ("CAT-13", "특수문자 포함", "특수문자·이모지·제어문자 포함", "MEDIUM")

    return (None, None, None, "LOW")  # 규칙 매칭 실패 → API 또는 수동


def load_queries_from_csv(path: str, query_col: str = "query_before") -> list[dict]:
    """CSV에서 쿼리 로드. query_before / failed_query / search_term 등 다양한 컬럼 지원"""
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            q = row.get(query_col) or row.get("failed_query") or row.get("search_term")
            if q and str(q).strip():
                rows.append({**row, "query_before": str(q).strip()})
    return rows


def run_classify(
    input_path: str,
    output_path: str = "classified_output.csv",
    low_confidence_path: str = "low_confidence_review.csv",
    query_col: str = "query_before",
    use_api: bool = False,
) -> dict:
    """
    메인 분류 실행.
    - input_path: 입력 CSV
    - output_path: 분류 결과 전체
    - low_confidence_path: LOW 확신도만 별도 저장
    """
    rows = load_queries_from_csv(input_path, query_col)
    if not rows:
        print(f"[WARN] No rows loaded from {input_path}")
        return {"total": 0}

    results = []
    low_conf = []
    stats = defaultdict(int)

    for row in rows:
        q = row.get("query_before", "")
        q_after = row.get("query_after") or row.get("retry_query", "")

        cat_id, cat_name, meaning, conf = _classify_by_rule(q)

        if not cat_id:
            cat_id, cat_name, meaning = "UNCLASSIFIED", "미분류", "규칙 미매칭"
            conf = "LOW"
            if use_api:
                # TODO: Claude API 호출 (anthropic SDK 등)
                pass

        out = {
            **{k: v for k, v in row.items()},
            "cat_id": cat_id,
            "cat_name": cat_name,
            "inferred_meaning": meaning or "",
            "confidence": conf,
        }
        results.append(out)
        stats[cat_id] += 1
        if conf == "LOW":
            low_conf.append(out)

    # 저장
    os.makedirs(Path(output_path).parent or ".", exist_ok=True)
    if results:
        with open(output_path, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=results[0].keys())
            w.writeheader()
            w.writerows(results)

    if low_conf:
        with open(low_confidence_path, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=low_conf[0].keys())
            w.writeheader()
            w.writerows(low_conf)

    print(f"[OK] Processed {len(results)} rows")
    print(f"     Classified: {len(results) - len(low_conf)}, LOW confidence: {len(low_conf)}")
    for k, v in sorted(stats.items()):
        print(f"     {k}: {v}")

    return {"total": len(results), "low_confidence": len(low_conf), "stats": dict(stats)}


def main():
    ap = argparse.ArgumentParser(description="글로벌번장 비정형 키워드 분류기")
    ap.add_argument("input", help="입력 CSV 경로")
    ap.add_argument("-o", "--output", default="classified_output.csv", help="분류 결과 경로")
    ap.add_argument("-l", "--low", default="low_confidence_review.csv", help="LOW 확신도 저장 경로")
    ap.add_argument("-c", "--query-col", default="query_before",
                    help="쿼리 컬럼 (query_before, failed_query, search_term)")
    ap.add_argument("--api", action="store_true", help="애매한 케이스에 Claude API 호출")
    args = ap.parse_args()
    run_classify(args.input, args.output, args.low, args.query_col, args.api)


if __name__ == "__main__":
    main()
