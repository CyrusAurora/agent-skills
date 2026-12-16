#!/usr/bin/env python3
"""Compute standard support metrics from a ticket export and a confirmed field mapping.

Every analysis runs only when its fields are mapped; the rest are listed under "skipped" with the
missing fields, so a partial export still produces a partial, honest result.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from discover_schema import capabilities, discover, flag_value, score_value  # noqa: E402
from ticket_io import clean, is_null, parse_datetime, read_table, records  # noqa: E402

CLOSED_WORDS = ("closed", "resolved", "solved", "done", "complete", "cancel", "\u5df2\u5173\u95ed",
                "\u5df2\u89e3\u51b3", "\u5173\u95ed", "\u5b8c\u6210", "\u5df2\u5b8c\u6210", "\u5f52\u6863")
REOPEN_WORDS = ("reopen", "\u91cd\u65b0\u6253\u5f00", "\u91cd\u5f00")
STOPWORDS = set("""a an the and or to of in on for with is are was were be been it this that my our your i we you
can cannot cant not no when after before from at by as please help need issue problem error ticket hi hello thanks
thank does do did get got how what why there have has had will would should could into out up its me us""".split())


def load(source: Path, mapping_doc: dict[str, Any], dayfirst: bool) -> list[dict[str, Any]]:
    table = read_table(source)
    sheet_name = mapping_doc.get("sheet")
    sheet = next((s for s in table["sheets"] if s["name"] == sheet_name), table["sheets"][0])
    headers, recs = records(sheet["rows"], int(mapping_doc.get("header_row", 1)))
    mapping = mapping_doc["mapping"]
    missing_columns = [info["column"] for info in mapping.values() if info["column"] not in headers]
    if missing_columns:
        raise ValueError(f"mapped columns not found in the source: {missing_columns}")
    tickets = []
    for index, rec in enumerate(recs, start=1):
        t: dict[str, Any] = {"_row": index}
        for field, info in mapping.items():
            raw = rec.get(info["column"])
            if field.endswith("_at"):
                t[field] = parse_datetime(raw, dayfirst)
            elif field == "satisfaction":
                t[field] = None if is_null(raw) else score_value(raw)
            elif field == "sla_met":
                value = flag_value(raw)
                t[field] = (not value) if (value is not None and info.get("inverted")) else value
            elif field == "reopen_count":
                t[field] = int(float(clean(raw))) if re.fullmatch(r"\d+(\.0+)?", clean(raw)) else None
            else:
                t[field] = None if is_null(raw) else clean(raw)
        t["id"] = t.get("ticket_id") or f"row-{index}"
        tickets.append(t)
    return tickets


def pct(part: float, whole: float) -> float:
    return round(100 * part / whole, 1) if whole else 0.0


def quantiles(values: list[float]) -> dict[str, Any]:
    if not values:
        return {"n": 0}
    ordered = sorted(values)
    def q(p: float) -> float:
        k = (len(ordered) - 1) * p
        lo, hi = math.floor(k), math.ceil(k)
        return ordered[lo] + (ordered[hi] - ordered[lo]) * (k - lo)
    return {"n": len(ordered), "median": round(q(0.5), 2), "p90": round(q(0.9), 2),
            "mean": round(statistics.fmean(ordered), 2), "max": round(ordered[-1], 2)}


def volume(tickets: list[dict[str, Any]]) -> dict[str, Any]:
    dated = [t for t in tickets if t.get("created_at")]
    monthly = Counter(t["created_at"].strftime("%Y-%m") for t in dated)
    weekly = Counter("%d-W%02d" % t["created_at"].isocalendar()[:2] for t in dated)
    weekday = Counter(t["created_at"].strftime("%a") for t in dated)
    hours = Counter(t["created_at"].hour for t in dated)
    months = sorted(monthly)
    change = None
    if len(months) >= 2:
        prev, last = monthly[months[-2]], monthly[months[-1]]
        change = {"previous": months[-2], "current": months[-1], "previous_count": prev, "current_count": last,
                  "absolute": last - prev, "percent": pct(last - prev, prev)}
    return {"dated": len(dated), "undated": len(tickets) - len(dated),
            "first": min(t["created_at"] for t in dated).isoformat(sep=" ") if dated else None,
            "last": max(t["created_at"] for t in dated).isoformat(sep=" ") if dated else None,
            "by_month": dict(sorted(monthly.items())), "by_week": dict(sorted(weekly.items())),
            "by_weekday": dict(weekday), "by_hour": {str(h): hours[h] for h in sorted(hours)},
            "latest_month_change": change,
            "note": "The latest month may be partial; compare equal-length periods before drawing conclusions."}


def pareto(tickets: list[dict[str, Any]], field: str) -> dict[str, Any]:
    counts = Counter(t.get(field) or "(blank)" for t in tickets)
    total = sum(counts.values())
    rows, cumulative, vital = [], 0, []
    for label, count in counts.most_common():
        before = cumulative
        cumulative += count
        rows.append({"label": label, "count": count, "share": pct(count, total), "cumulative_share": pct(cumulative, total),
                     "ticket_ids": [t["id"] for t in tickets if (t.get(field) or "(blank)") == label][:50]})
        if pct(before, total) < 80:
            vital.append(label)
    return {"field": field, "total": total, "rows": rows, "vital_few": vital,
            "vital_few_share": pct(sum(counts[v] for v in vital), total)}


def tokens(text: str) -> list[str]:
    text = text.casefold()
    words = [w for w in re.findall(r"[a-z][a-z0-9']{2,}", text) if w not in STOPWORDS]
    for run in re.findall(r"[\u4e00-\u9fff]+", text):
        words.extend(run[i:i + 2] for i in range(len(run) - 1))
    return words


def text_themes(tickets: list[dict[str, Any]], limit: int = 15) -> dict[str, Any]:
    doc_terms = {t["id"]: set(tokens(" ".join(filter(None, [t.get("subject"), t.get("description")])))) for t in tickets}
    df = Counter(term for terms in doc_terms.values() for term in terms)
    n = len(tickets)
    themes = []
    for term, count in df.most_common():
        if count < 2 or count > 0.6 * n:
            continue
        ids = [tid for tid, terms in doc_terms.items() if term in terms]
        themes.append({"term": term, "tickets": count, "share": pct(count, n), "ticket_ids": ids[:50]})
        if len(themes) >= limit:
            break
    return {"method": "document frequency of words (Latin) and character bigrams (CJK) in subject + description",
            "themes": themes,
            "note": "Keyword themes are a starting point for a taxonomy, not categories. Read sample tickets before naming clusters."}


def durations(tickets: list[dict[str, Any]], start: str, end: str) -> list[tuple[dict[str, Any], float]]:
    out = []
    for t in tickets:
        a, b = t.get(start), t.get(end)
        if a and b and b >= a:
            out.append((t, (b - a).total_seconds() / 3600))
    return out


def grouped_quantiles(pairs: list[tuple[dict[str, Any], float]], field: str) -> dict[str, Any]:
    groups: dict[str, list[float]] = defaultdict(list)
    for t, hours in pairs:
        groups[t.get(field) or "(blank)"].append(hours)
    return {k: quantiles(v) for k, v in sorted(groups.items(), key=lambda kv: -len(kv[1]))}


def resolution_time(tickets: list[dict[str, Any]], group_fields: list[str]) -> dict[str, Any]:
    pairs = durations(tickets, "created_at", "resolved_at")
    negative = sum(1 for t in tickets if t.get("created_at") and t.get("resolved_at") and t["resolved_at"] < t["created_at"])
    result = {"unit": "calendar hours", "overall": quantiles([h for _, h in pairs]), "negative_durations_excluded": negative}
    for field in group_fields:
        result["by_" + field] = grouped_quantiles(pairs, field)
    return result


def parse_targets(raw: list[str]) -> dict[str, float]:
    targets = {}
    for item in raw:
        key, _, hours = item.rpartition("=")
        if not key or not hours:
            raise ValueError(f"SLA target must look like PRIORITY=HOURS, got {item!r}")
        targets[key.strip().casefold()] = float(hours)
    return targets


def sla(tickets: list[dict[str, Any]], targets: dict[str, float]) -> dict[str, Any]:
    if any(t.get("sla_met") is not None for t in tickets):
        judged = [t for t in tickets if t.get("sla_met") is not None]
        breached = [t for t in judged if not t["sla_met"]]
        return {"source": "export SLA field", "judged": len(judged), "breached": len(breached),
                "breach_rate": pct(len(breached), len(judged)), "breached_ids": [t["id"] for t in breached][:100]}
    if not targets:
        return {"source": "none", "note": "No SLA field in the export. Pass --sla-target PRIORITY=HOURS with the user's targets."}
    per: dict[str, dict[str, Any]] = {}
    breached_ids = []
    for t, hours in durations(tickets, "created_at", "resolved_at"):
        key = (t.get("priority") or "").casefold()
        if key not in targets:
            continue
        row = per.setdefault(t.get("priority"), {"target_hours": targets[key], "judged": 0, "breached": 0})
        row["judged"] += 1
        if hours > targets[key]:
            row["breached"] += 1
            breached_ids.append(t["id"])
    for row in per.values():
        row["breach_rate"] = pct(row["breached"], row["judged"])
    judged = sum(r["judged"] for r in per.values())
    breached = sum(r["breached"] for r in per.values())
    return {"source": "resolution time vs --sla-target (calendar hours)", "judged": judged, "breached": breached,
            "breach_rate": pct(breached, judged), "by_priority": per, "breached_ids": breached_ids[:100]}


def is_open(t: dict[str, Any]) -> bool:
    status = (t.get("status") or "").casefold()
    if status:
        return not any(word in status for word in CLOSED_WORDS)
    return t.get("resolved_at") is None


def backlog(tickets: list[dict[str, Any]], as_of: datetime | None) -> dict[str, Any]:
    open_tickets = [t for t in tickets if is_open(t)]
    ages = []
    if as_of:
        ages = [(as_of - t["created_at"]).total_seconds() / 86400 for t in open_tickets if t.get("created_at")]
    return {"open": len(open_tickets), "open_share": pct(len(open_tickets), len(tickets)),
            "age_days": quantiles(ages), "as_of": as_of.isoformat(sep=" ") if as_of else None,
            "open_ids": [t["id"] for t in open_tickets][:100]}


def repeat_contacts(tickets: list[dict[str, Any]], window_days: int, topic_field: str | None) -> dict[str, Any]:
    by_requester: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for t in tickets:
        if t.get("requester") and t.get("created_at"):
            by_requester[t["requester"].casefold()].append(t)
    repeats, same_topic = [], []
    for items in by_requester.values():
        items.sort(key=lambda t: t["created_at"])
        for earlier, later in zip(items, items[1:], strict=False):
            if later["created_at"] - earlier["created_at"] <= timedelta(days=window_days):
                repeats.append(later["id"])
                if topic_field and earlier.get(topic_field) and earlier.get(topic_field) == later.get(topic_field):
                    same_topic.append(later["id"])
    considered = sum(len(v) for v in by_requester.values())
    result = {"window_days": window_days, "requesters": len(by_requester), "tickets_considered": considered,
              "repeat_tickets": len(repeats), "repeat_rate": pct(len(repeats), considered), "repeat_ids": repeats[:100],
              "requesters_with_3_plus": sum(1 for v in by_requester.values() if len(v) >= 3)}
    if topic_field:
        result.update({"same_topic_field": topic_field, "same_topic_repeats": len(same_topic),
                       "same_topic_rate": pct(len(same_topic), considered), "same_topic_ids": same_topic[:100]})
    return result


def reopen(tickets: list[dict[str, Any]]) -> dict[str, Any]:
    if any(t.get("reopen_count") is not None for t in tickets):
        judged = [t for t in tickets if t.get("reopen_count") is not None]
        ids = [t["id"] for t in judged if t["reopen_count"] > 0]
        return {"source": "reopen count", "judged": len(judged), "reopened": len(ids), "reopen_rate": pct(len(ids), len(judged)), "reopened_ids": ids[:100]}
    ids = [t["id"] for t in tickets if any(w in (t.get("status") or "").casefold() for w in REOPEN_WORDS)]
    return {"source": "status contains 'reopen' (lower bound)", "judged": len(tickets), "reopened": len(ids),
            "reopen_rate": pct(len(ids), len(tickets)), "reopened_ids": ids[:100]}


def satisfaction(tickets: list[dict[str, Any]], group_field: str | None) -> dict[str, Any]:
    rated = [t for t in tickets if t.get("satisfaction") is not None]
    values = [t["satisfaction"] for t in rated]
    if not values:
        return {"rated": 0, "response_rate": 0.0}
    top = max(values)
    binary = set(values) <= {0.0, 1.0}
    satisfied = [v for v in values if (v == 1.0 if binary else v >= top - (1 if top >= 4 else 0))]
    result = {"rated": len(rated), "response_rate": pct(len(rated), len(tickets)), "scale_max_seen": top,
              "mean": round(statistics.fmean(values), 2), "csat_percent": pct(len(satisfied), len(values)),
              "csat_rule": "share of 'good' ratings" if binary else "share of ratings in the top two points of the scale",
              "distribution": {str(k): v for k, v in sorted(Counter(values).items())},
              "low_ids": [t["id"] for t in rated if t["satisfaction"] <= (0 if binary else min(values) + (1 if top >= 4 else 0))][:100]}
    if group_field:
        groups: dict[str, list[float]] = defaultdict(list)
        for t in rated:
            groups[t.get(group_field) or "(blank)"].append(t["satisfaction"])
        result["by_" + group_field] = {k: {"rated": len(v), "mean": round(statistics.fmean(v), 2)} for k, v in groups.items()}
    return result


def deflection(tickets: list[dict[str, Any]], field: str, min_share: float) -> dict[str, Any]:
    pairs = durations(tickets, "created_at", "resolved_at")
    overall = quantiles([h for _, h in pairs]).get("median")
    hours_by: dict[str, list[float]] = defaultdict(list)
    for t, h in pairs:
        hours_by[t.get(field) or "(blank)"].append(h)
    counts = Counter(t.get(field) or "(blank)" for t in tickets)
    total = len(tickets)
    candidates = []
    for label, count in counts.most_common():
        if label == "(blank)" or pct(count, total) < min_share:
            continue
        median = quantiles(hours_by.get(label, [])).get("median")
        resolutions = [t.get("resolution") for t in tickets if (t.get(field) or "(blank)") == label and t.get("resolution")]
        repeated = Counter(r.casefold() for r in resolutions).most_common(1)
        consistency = pct(repeated[0][1], len(resolutions)) if repeated else None
        quick = median is not None and overall is not None and median <= overall
        if quick or (consistency or 0) >= 40:
            candidates.append({"label": label, "tickets": count, "share": pct(count, total), "median_hours": median,
                               "same_resolution_share": consistency,
                               "signals": [s for s, ok in (("faster than overall median", quick),
                                                           ("repeated resolution text", (consistency or 0) >= 40)) if ok],
                               "ticket_ids": [t["id"] for t in tickets if (t.get(field) or "(blank)") == label][:20]})
    return {"field": field, "overall_median_hours": overall, "min_share": min_share, "candidates": candidates,
            "note": "Candidates for self-service or knowledge-base articles. Confirm by reading the tickets."}


def analyze(source: Path, mapping_doc: dict[str, Any], sla_targets: dict[str, float], repeat_window: int,
            as_of: datetime | None, dayfirst: bool, deflection_min_share: float) -> dict[str, Any]:
    tickets = load(source, mapping_doc, dayfirst)
    mapped = set(mapping_doc["mapping"])
    caps = capabilities(mapping_doc["mapping"])
    ids = [t.get("ticket_id") for t in tickets if t.get("ticket_id")]
    duplicates = sorted(i for i, c in Counter(ids).items() if c > 1)
    created = [t["created_at"] for t in tickets if t.get("created_at")]
    if as_of is None and created:
        as_of = max([*created, *[t["resolved_at"] for t in tickets if t.get("resolved_at")]])
    category_field = next((f for f in ("category", "subcategory", "product") if f in mapped), None)
    result: dict[str, Any] = {
        "source": source.name, "rows": len(tickets), "duplicate_ids": duplicates[:100],
        "mapped_fields": sorted(mapped), "skipped": {}, "analyses": {},
        "unparsed_dates": {f: sum(1 for t in tickets if f in mapped and t.get(f) is None) for f in ("created_at", "resolved_at", "first_response_at") if f in mapped},
    }
    a = result["analyses"]
    def run(name: str, fn):
        if caps[name]["available"]:
            a[name] = fn()
        else:
            result["skipped"][name] = caps[name]["missing"]
    run("volume_and_trend", lambda: volume(tickets))
    run("pareto_by_category", lambda: {f: pareto(tickets, f) for f in ("category", "subcategory", "product") if f in mapped})
    run("text_themes", lambda: text_themes(tickets))
    run("resolution_time", lambda: resolution_time(tickets, [f for f in ("priority", category_field) if f and f in mapped]))
    run("first_response_time", lambda: {"unit": "calendar hours", "overall": quantiles([h for _, h in durations(tickets, "created_at", "first_response_at")])})
    run("sla_compliance", lambda: sla(tickets, sla_targets))
    run("backlog", lambda: backlog(tickets, as_of))
    run("repeat_contacts", lambda: repeat_contacts(tickets, repeat_window, category_field))
    run("reopen_rate", lambda: reopen(tickets))
    run("satisfaction", lambda: satisfaction(tickets, category_field))
    run("channel_mix", lambda: pareto(tickets, "channel"))
    if caps["deflection_candidates"]["available"] and category_field:
        a["deflection_candidates"] = deflection(tickets, category_field, deflection_min_share)
    elif not caps["deflection_candidates"]["available"]:
        result["skipped"]["deflection_candidates"] = caps["deflection_candidates"]["missing"]
    else:
        result["skipped"]["deflection_candidates"] = ["a category, subcategory or product field (or build a taxonomy from text first)"]
    return result


def summary(result: dict[str, Any]) -> str:
    a = result["analyses"]
    lines = [f"# {result['source']}: {result['rows']} tickets"]
    if result["duplicate_ids"]:
        lines.append(f"- Duplicate ticket IDs: {len(result['duplicate_ids'])}")
    if "volume_and_trend" in a:
        v = a["volume_and_trend"]
        lines.append(f"- Period: {v['first']} to {v['last']}; by month {v['by_month']}")
    for field, p in a.get("pareto_by_category", {}).items():
        lines.append(f"- Top {field} (vital few = {p['vital_few_share']}%): " + ", ".join(f"{r['label']} {r['count']}" for r in p["rows"][:5]))
    if "resolution_time" in a:
        o = a["resolution_time"]["overall"]
        lines.append(f"- Resolution time (h): median {o.get('median')}, p90 {o.get('p90')} (n={o['n']})")
    if "sla_compliance" in a and "breach_rate" in a["sla_compliance"]:
        s = a["sla_compliance"]
        lines.append(f"- SLA breach rate: {s['breach_rate']}% ({s['breached']}/{s['judged']})")
    if "backlog" in a:
        lines.append(f"- Open: {a['backlog']['open']}")
    if "repeat_contacts" in a:
        r = a["repeat_contacts"]
        lines.append(f"- Repeat contacts within {r['window_days']} days: {r['repeat_rate']}%")
    if "satisfaction" in a and a["satisfaction"]["rated"]:
        s = a["satisfaction"]
        lines.append(f"- CSAT {s['csat_percent']}% from {s['rated']} ratings")
    if "deflection_candidates" in a:
        lines.append("- Deflection candidates: " + (", ".join(c["label"] for c in a["deflection_candidates"]["candidates"]) or "none"))
    if result["skipped"]:
        lines.append("- Skipped: " + "; ".join(f"{k} (needs {', '.join(v)})" for k, v in result["skipped"].items()))
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute support metrics from a ticket export.")
    parser.add_argument("source", type=Path)
    parser.add_argument("--mapping", type=Path, help="Confirmed mapping JSON from discover_schema.py --out (default: auto-detect)")
    parser.add_argument("--sla-target", action="append", default=[], help="Resolution target per priority, e.g. High=8; repeatable")
    parser.add_argument("--repeat-window-days", type=int, default=7)
    parser.add_argument("--as-of", help="Date for backlog ages (default: latest timestamp in the data)")
    parser.add_argument("--dayfirst", action="store_true", help="Read ambiguous dates like 03/04/2026 as day/month")
    parser.add_argument("--deflection-min-share", type=float, default=5.0, help="Minimum share (percent) for a deflection candidate")
    parser.add_argument("--out", type=Path, help="Write the full metrics as JSON")
    args = parser.parse_args()
    try:
        mapping_doc = json.loads(args.mapping.read_text(encoding="utf-8")) if args.mapping else discover(args.source)
        as_of = parse_datetime(args.as_of) if args.as_of else None
        result = analyze(args.source, mapping_doc, parse_targets(args.sla_target), args.repeat_window_days,
                         as_of, args.dayfirst, args.deflection_min_share)
    except (OSError, ValueError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    if args.out:
        args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2, default=str) + "\n", encoding="utf-8")
    print(summary(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
