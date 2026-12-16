#!/usr/bin/env python3
"""Profile a ticket export and propose a mapping from its columns to canonical ticket fields.

The mapping is a proposal. Confirm it with the user, edit the JSON if needed, then pass it to
analyze_tickets.py. Nothing in the source file is changed.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ticket_io import clean, detect_header, is_null, parse_datetime, read_table, records  # noqa: E402

# Canonical field -> header synonyms (compared after normalisation). Covers common exports from
# Jira Service Management, Zendesk, Freshdesk, ServiceNow and in-house systems, in English and Chinese.
FIELDS: dict[str, dict[str, Any]] = {
    "ticket_id": {"kind": "id", "synonyms": [
        "id", "ticket id", "ticket", "ticket number", "ticket no", "ticket #", "issue key", "key", "issue id",
        "number", "incident number", "case number", "case id", "request id", "\u5de5\u5355\u53f7",
        "\u5de5\u5355\u7f16\u53f7", "\u5de5\u5355id", "\u7f16\u53f7", "\u5355\u53f7", "\u4e8b\u4ef6\u7f16\u53f7"]},
    "created_at": {"kind": "datetime", "synonyms": [
        "created", "created at", "created time", "created date", "date created", "opened", "opened at",
        "submitted", "submitted at", "reported at", "open date", "\u521b\u5efa\u65f6\u95f4",
        "\u63d0\u4ea4\u65f6\u95f4", "\u62a5\u969c\u65f6\u95f4", "\u53d1\u8d77\u65f6\u95f4", "\u521b\u5efa\u65e5\u671f"]},
    "first_response_at": {"kind": "datetime", "synonyms": [
        "first response", "first response time", "first responded at", "first reply time", "responded at",
        "\u9996\u6b21\u54cd\u5e94\u65f6\u95f4", "\u54cd\u5e94\u65f6\u95f4"]},
    "resolved_at": {"kind": "datetime", "synonyms": [
        "resolved", "resolved at", "resolved time", "resolved date", "resolution date", "solved", "solved at",
        "closed", "closed at", "closed time", "closed date", "\u89e3\u51b3\u65f6\u95f4", "\u5173\u95ed\u65f6\u95f4",
        "\u5b8c\u6210\u65f6\u95f4", "\u7ed3\u5355\u65f6\u95f4"]},
    "status": {"kind": "label", "synonyms": ["status", "state", "ticket status", "\u72b6\u6001", "\u5de5\u5355\u72b6\u6001"]},
    "priority": {"kind": "label", "synonyms": [
        "priority", "urgency", "severity", "impact", "\u4f18\u5148\u7ea7", "\u7d27\u6025\u7a0b\u5ea6", "\u4e25\u91cd\u7a0b\u5ea6"]},
    "category": {"kind": "label", "synonyms": [
        "category", "issue type", "ticket type", "request type", "classification", "problem type", "type",
        "\u5206\u7c7b", "\u7c7b\u522b", "\u95ee\u9898\u7c7b\u578b", "\u5de5\u5355\u7c7b\u578b", "\u95ee\u9898\u5206\u7c7b"]},
    "subcategory": {"kind": "label", "synonyms": ["subcategory", "sub category", "sub-category", "\u5b50\u5206\u7c7b", "\u4e8c\u7ea7\u5206\u7c7b"]},
    "product": {"kind": "label", "synonyms": [
        "product", "module", "component", "components", "component/s", "service", "business service",
        "application", "app", "system", "configuration item", "feature", "\u4ea7\u54c1", "\u6a21\u5757",
        "\u7cfb\u7edf", "\u5e94\u7528", "\u529f\u80fd"]},
    "channel": {"kind": "label", "synonyms": [
        "channel", "via", "source", "origin", "contact type", "\u6e20\u9053", "\u6765\u6e90", "\u63d0\u4ea4\u6e20\u9053"]},
    "subject": {"kind": "text", "synonyms": [
        "subject", "title", "summary", "short description", "\u6807\u9898", "\u4e3b\u9898", "\u6458\u8981"]},
    "description": {"kind": "text", "synonyms": [
        "description", "body", "details", "problem description", "issue description", "first comment",
        "\u63cf\u8ff0", "\u95ee\u9898\u63cf\u8ff0", "\u8be6\u60c5", "\u5185\u5bb9", "\u95ee\u9898\u8be6\u60c5"]},
    "resolution": {"kind": "text", "synonyms": [
        "resolution", "resolution notes", "resolution note", "close notes", "solution", "fix", "resolution comment",
        "\u89e3\u51b3\u65b9\u6848", "\u5904\u7406\u7ed3\u679c", "\u89e3\u51b3\u63cf\u8ff0", "\u5904\u7406\u8bf4\u660e"]},
    "assignee": {"kind": "label", "synonyms": [
        "assignee", "assigned to", "agent", "owner", "resolver", "\u5904\u7406\u4eba", "\u8d1f\u8d23\u4eba", "\u53d7\u7406\u4eba"]},
    "group": {"kind": "label", "synonyms": [
        "group", "assignment group", "team", "queue", "support group", "\u5904\u7406\u7ec4", "\u56e2\u961f", "\u652f\u6301\u7ec4"]},
    "requester": {"kind": "label", "synonyms": [
        "requester", "requester email", "requester id", "reporter", "customer", "caller", "contact", "contact id",
        "end user", "\u63d0\u4ea4\u4eba", "\u62a5\u544a\u4eba", "\u7533\u8bf7\u4eba", "\u5ba2\u6237", "\u7528\u6237"]},
    "organization": {"kind": "label", "synonyms": [
        "organization", "organisation", "company", "account", "department", "\u7ec4\u7ec7", "\u90e8\u95e8", "\u516c\u53f8"]},
    "satisfaction": {"kind": "score", "synonyms": [
        "satisfaction", "satisfaction score", "satisfaction rating", "csat", "rating", "survey result",
        "\u6ee1\u610f\u5ea6", "\u8bc4\u5206", "\u8bc4\u4ef7"]},
    "sla_met": {"kind": "flag", "synonyms": [
        "made sla", "sla met", "within sla", "resolution status", "sla status", "sla", "sla breached", "breached",
        "\u662f\u5426\u8d85\u65f6", "sla\u72b6\u6001"]},
    "reopen_count": {"kind": "number", "synonyms": ["reopen count", "reopens", "reopened", "\u91cd\u5f00\u6b21\u6570"]},
    "tags": {"kind": "text", "synonyms": ["tags", "labels", "\u6807\u7b7e"]},
}

# Analyses and the canonical fields each one needs. "any" lists alternatives.
CAPABILITIES: dict[str, dict[str, Any]] = {
    "volume_and_trend": {"all": ["created_at"]},
    "pareto_by_category": {"any": ["category", "subcategory", "product"]},
    "text_themes": {"any": ["subject", "description"]},
    "resolution_time": {"all": ["created_at", "resolved_at"]},
    "first_response_time": {"all": ["created_at", "first_response_at"]},
    "sla_compliance": {"any_of_sets": [["sla_met"], ["created_at", "resolved_at", "priority"]]},
    "backlog": {"any": ["status", "resolved_at"]},
    "repeat_contacts": {"all": ["requester", "created_at"]},
    "reopen_rate": {"any": ["reopen_count", "status"]},
    "satisfaction": {"all": ["satisfaction"]},
    "channel_mix": {"all": ["channel"]},
    "deflection_candidates": {"all_any": [["resolution", "subject", "description"], ["category", "subcategory", "product", "subject"]]},
}


def norm(text: str) -> str:
    text = clean(text).casefold()
    text = re.sub(r"[\s_\-:/#()\[\]\uff08\uff09]+", " ", text)
    return text.strip()


def header_match(header: str, synonyms: list[str]) -> float:
    """3 for an exact synonym, 2 for a whole-word or CJK substring match; earlier synonyms win ties."""
    h = norm(header)
    best = 0.0
    for rank, synonym in enumerate(synonyms):
        s = norm(synonym)
        if not s:
            continue
        if h == s:
            return 3 + 0.1 * (1 - rank / len(synonyms))
        cjk = bool(re.search(r"[\u4e00-\u9fff]", s))
        if (cjk or len(s) >= 4) and (re.search(rf"(^| ){re.escape(s)}( |$)", h) or (cjk and s in h)):
            best = max(best, 2 + 0.1 * (1 - rank / len(synonyms)))
    return best


def value_fit(kind: str, values: list[Any]) -> float:
    """Share of non-empty sample values that look like the expected kind (0..1)."""
    sample = [v for v in values if not is_null(v)][:500]
    if not sample:
        return 0.0
    if kind == "datetime":
        return sum(parse_datetime(v) is not None for v in sample) / len(sample)
    if kind == "id":
        texts = [clean(v) for v in sample]
        return len(set(texts)) / len(texts)
    if kind == "score":
        ok = sum(bool(re.fullmatch(r"-?\d+(\.\d+)?", clean(v))) or score_value(v) is not None for v in sample)
        return ok / len(sample)
    if kind == "number":
        return sum(bool(re.fullmatch(r"\d+(\.0+)?", clean(v))) for v in sample) / len(sample)
    if kind == "text":
        lengths = [len(clean(v)) + len(re.findall(r"[\u4e00-\u9fff]", clean(v))) for v in sample]
        return min(1.0, (sum(lengths) / len(lengths)) / 15)
    if kind == "flag":
        return sum(flag_value(v) is not None for v in sample) / len(sample)
    distinct = len({clean(v).casefold() for v in sample})
    return 1.0 if distinct <= max(50, len(sample) // 3) else 0.4


SCORE_WORDS = {"good": 1.0, "satisfied": 1.0, "positive": 1.0, "bad": 0.0, "unsatisfied": 0.0, "dissatisfied": 0.0,
               "negative": 0.0, "\u6ee1\u610f": 1.0, "\u975e\u5e38\u6ee1\u610f": 1.0, "\u4e0d\u6ee1\u610f": 0.0}


def score_value(value: Any) -> float | None:
    text = clean(value).casefold()
    if text in SCORE_WORDS:
        return SCORE_WORDS[text]
    text = re.sub(r"^good.*", "good", text)
    if text in SCORE_WORDS:
        return SCORE_WORDS[text]
    try:
        return float(text)
    except ValueError:
        return None


FLAG_TRUE = {"true", "yes", "y", "1", "met", "within sla", "achieved", "\u662f", "\u8fbe\u6807", "\u672a\u8d85\u65f6"}
FLAG_FALSE = {"false", "no", "n", "0", "breached", "violated", "sla violated", "missed", "\u5426", "\u8d85\u65f6", "\u672a\u8fbe\u6807"}


def flag_value(value: Any) -> bool | None:
    text = clean(value).casefold()
    if text in FLAG_TRUE:
        return True
    if text in FLAG_FALSE:
        return False
    return None


def propose_mapping(headers: list[str], rows: list[dict[str, Any]]) -> dict[str, Any]:
    scored = []
    for field, spec in FIELDS.items():
        for header in headers:
            name_score = header_match(header, spec["synonyms"])
            if not name_score:
                continue
            fit = value_fit(spec["kind"], [row.get(header) for row in rows])
            if spec["kind"] in ("datetime", "flag", "score", "number") and fit < 0.6:
                continue
            scored.append((name_score + fit, field, header, name_score, fit))
    scored.sort(key=lambda item: (-item[0], list(FIELDS).index(item[1])))
    mapping: dict[str, Any] = {}
    used: set[str] = set()
    for _total, field, header, name_score, fit in scored:
        if field in mapping or header in used:
            continue
        mapping[field] = {"column": header, "confidence": "high" if name_score >= 3 and fit >= 0.8 else ("low" if fit < 0.5 else "medium"),
                          "value_fit": round(fit, 2)}
        used.add(header)
    if "sla_met" in mapping:
        header = norm(mapping["sla_met"]["column"])
        mapping["sla_met"]["inverted"] = "breach" in header or "\u8d85\u65f6" in header
    return mapping


def capabilities(mapping: dict[str, Any]) -> dict[str, dict[str, Any]]:
    have = set(mapping)
    out = {}
    for name, rule in CAPABILITIES.items():
        if "all" in rule:
            missing = [f for f in rule["all"] if f not in have]
            ok = not missing
        elif "any" in rule:
            ok = bool(have & set(rule["any"]))
            missing = [] if ok else ["one of " + ", ".join(rule["any"])]
        elif "any_of_sets" in rule:
            ok = any(set(s) <= have for s in rule["any_of_sets"])
            missing = [] if ok else [" or ".join("+".join(s) for s in rule["any_of_sets"])]
        else:
            groups = rule["all_any"]
            ok = all(have & set(g) for g in groups)
            missing = [] if ok else ["one of " + ", ".join(g) for g in groups if not have & set(g)]
        out[name] = {"available": ok, "missing": missing}
    return out


def discover(path: Path, sheet: str | None = None, header_row: int | None = None) -> dict[str, Any]:
    table = read_table(path)
    sheets = table["sheets"]
    chosen = sheets[0]
    if sheet:
        matches = [s for s in sheets if s["name"] == sheet]
        if not matches:
            raise ValueError(f"sheet {sheet!r} not found; sheets: {[s['name'] for s in sheets]}")
        chosen = matches[0]
    elif len(sheets) > 1:
        chosen = max(sheets, key=lambda s: len(s["rows"]))
    rows = chosen["rows"]
    if not rows:
        raise ValueError("the selected sheet is empty")
    detected, candidates = detect_header(rows)
    header = header_row or detected
    headers, recs = records(rows, header)
    mapping = propose_mapping(headers, recs)
    ids = [clean(r.get(mapping["ticket_id"]["column"])) for r in recs] if "ticket_id" in mapping else []
    columns = []
    for h in headers:
        values = [r.get(h) for r in recs]
        filled = [clean(v) for v in values if not is_null(v)]
        columns.append({"column": h, "filled": len(filled), "distinct": len(set(filled)),
                        "examples": [v[:40] for v, _ in Counter(filled).most_common(3)]})
    return {
        "source": path.name,
        "sheets": [{"name": s["name"], "rows": len(s["rows"]), "state": s.get("state", "visible")} for s in sheets],
        "sheet": chosen["name"],
        "header_row": header,
        "header_row_detected": detected,
        "header_candidates": candidates,
        "data_rows": len(recs),
        "duplicate_ids": sum(c - 1 for c in Counter(i for i in ids if i).values()),
        "mapping": mapping,
        "unmapped_columns": [h for h in headers if h not in {m["column"] for m in mapping.values()}],
        "missing_fields": [f for f in FIELDS if f not in mapping],
        "capabilities": capabilities(mapping),
        "columns": columns,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Propose a canonical field mapping for a ticket export.")
    parser.add_argument("source", type=Path)
    parser.add_argument("--sheet", help="Workbook sheet to use (default: the sheet with most rows)")
    parser.add_argument("--header-row", type=int, help="1-based header row, once confirmed")
    parser.add_argument("--out", type=Path, help="Write the full result as JSON")
    args = parser.parse_args()
    if not args.source.is_file():
        print(f"FAIL: file not found: {args.source}", file=sys.stderr)
        return 1
    try:
        result = discover(args.source, args.sheet, args.header_row)
    except (OSError, ValueError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    if args.out:
        args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{result['source']} | sheet {result['sheet']} | header row {result['header_row']} | {result['data_rows']} rows | duplicate ids {result['duplicate_ids']}")
    for field, info in result["mapping"].items():
        print(f"  {field:<18} <- {info['column']}  ({info['confidence']})")
    print("  missing: " + (", ".join(result["missing_fields"]) or "none"))
    skipped = [k for k, v in result["capabilities"].items() if not v["available"]]
    print("  analyses unavailable: " + (", ".join(skipped) or "none"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
