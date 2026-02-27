#!/usr/bin/env python3
"""
비정형 키워드 분석 스크립트
- 4개 CSV 파일에서 query_before/failed_query/search_term 추출
- classify 규칙 적용 후 카테고리별 집계
- 분석 결과 CSV + 요약 리포트 출력
"""

import csv
import re
import sys
from pathlib import Path
from collections import defaultdict

# classify 모듈의 규칙 사용
try:
    from classify import _classify_by_rule
except ImportError:
    # stand-alone 실행 시 간단 규칙
    def _classify_by_rule(q):
        return (None, None, None, "LOW")


def collect_queries(paths: list[str]) -> list[tuple[str, str, str]]:
    """경로 목록에서 (query, query_after, source_file) 수집"""
    rows = []
    for p in paths:
        if not Path(p).exists():
            print(f"[SKIP] Not found: {p}")
            continue
        with open(p, "r", encoding="utf-8") as f:
            r = csv.DictReader(f)
            cols = r.fieldnames or []
            q_col = "query_before" if "query_before" in cols else "failed_query" if "failed_query" in cols else "search_term"
            a_col = "query_after" if "query_after" in cols else "retry_query" if "retry_query" in cols else ""
            for row in r:
                q = (row.get(q_col) or row.get("search_term") or "").strip()
                if not q or len(q) < 2:
                    continue
                a = (row.get(a_col) or "").strip()
                rows.append((q, a, Path(p).name))
    return rows


def main():
    paths = [
        "/Users/mosa/Downloads/레이어A_재검색+LowResult+미클릭_2026_02_26.csv",
        "/Users/mosa/Downloads/레이어B_재검색_+_Has_Result_+_미클릭_2026_02_26.csv",
        "/Users/mosa/Downloads/레이어C_재검색_키워드_유사도_기반_2026_02_26 (1).csv",
        "/Users/mosa/Downloads/글로벌번장 검색 ZeroResult 로우데이터 - 4. Zero Result.csv",
    ]
    if len(sys.argv) > 1:
        paths = sys.argv[1:]

    queries = collect_queries(paths)
    print(f"Collected {len(queries)} unique query rows (dedup by value)")

    # 유니크 쿼리만 (같은 query 여러 소스 포함 시 1번만)
    seen = set()
    unique = []
    for q, a, src in queries:
        k = (q.lower(), a.lower() if a else "")
        if k in seen:
            continue
        seen.add(k)
        unique.append((q, a, src))

    # 분류
    results = []
    by_cat = defaultdict(list)
    low_conf = []

    for q, a, src in unique:
        cat_id, cat_name, meaning, conf = _classify_by_rule(q)
        if not cat_id:
            cat_id, cat_name, meaning = "UNCLASSIFIED", "미분류", ""
            conf = "LOW"

        rec = {
            "query": q,
            "query_after": a,
            "source": src,
            "cat_id": cat_id,
            "cat_name": cat_name,
            "inferred_meaning": meaning or "",
            "confidence": conf,
        }
        results.append(rec)
        by_cat[cat_id].append(q)
        if conf == "LOW":
            low_conf.append(rec)

    # 출력
    out_dir = Path(__file__).parent / "output"
    out_dir.mkdir(exist_ok=True)

    out_csv = out_dir / "atypical_keywords_classified.csv"
    with open(out_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=results[0].keys())
        w.writeheader()
        w.writerows(results)
    print(f"Saved: {out_csv}")

    low_csv = out_dir / "atypical_low_confidence.csv"
    if low_conf:
        with open(low_csv, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=low_conf[0].keys())
            w.writeheader()
            w.writerows(low_conf)
        print(f"Saved LOW: {low_csv} ({len(low_conf)} rows)")

    # 요약 리포트
    report = out_dir / "ANALYSIS_REPORT.md"
    with open(report, "w", encoding="utf-8") as f:
        f.write("# 글로벌번장 비정형 키워드 분석 리포트\n\n")
        f.write(f"- 총 분석 쿼리: {len(unique)}\n")
        f.write(f"- 규칙 분류 완료: {len(results) - len(low_conf)}\n")
        f.write(f"- LOW 확신 (수동 검토): {len(low_conf)}\n\n")
        f.write("## 카테고리별 집계\n\n")
        for cat in sorted(by_cat.keys()):
            f.write(f"### {cat} ({len(by_cat[cat])}건)\n")
            for q in sorted(set(by_cat[cat]))[:50]:  # 상위 50개 샘플
                f.write(f"- `{q}`\n")
            if len(set(by_cat[cat])) > 50:
                f.write(f"- ... 외 {len(set(by_cat[cat])) - 50}건\n")
            f.write("\n")

    print(f"Report: {report}")


if __name__ == "__main__":
    main()
