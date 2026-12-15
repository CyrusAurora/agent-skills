#!/usr/bin/env python3
"""Tests for the ticket analysis scripts. Run: python3 -m unittest discover -s scripts -p 'test_*.py'"""

from __future__ import annotations

import csv
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
SAMPLES = HERE.parent / "samples"
sys.path.insert(0, str(HERE))

import analyze_tickets  # noqa: E402
import calculate_work_hours  # noqa: E402
import discover_schema  # noqa: E402
import encode_report_data  # noqa: E402
from ticket_io import parse_datetime  # noqa: E402


def write_csv(path: Path, header: list[str], rows: list[list[str]]) -> Path:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(header)
        writer.writerows(rows)
    return path


def write_xlsx(path: Path, rows: list[list[object]], date_columns: set[int]) -> Path:
    """Minimal XLSX: shared strings for text, serial numbers with a date style for date columns."""
    strings: list[str] = []
    def cell(ref: str, value: object, col: int) -> str:
        if isinstance(value, datetime):
            serial = (value - datetime(1899, 12, 30)).total_seconds() / 86400
            return f'<c r="{ref}" s="1"><v>{serial}</v></c>'
        if isinstance(value, (int, float)):
            return f'<c r="{ref}"><v>{value}</v></c>'
        strings.append(str(value))
        return f'<c r="{ref}" t="s"><v>{len(strings) - 1}</v></c>'
    body = []
    for r, row in enumerate(rows, start=1):
        cells = "".join(cell(f"{chr(65 + c)}{r}", v, c) for c, v in enumerate(row) if v != "")
        body.append(f'<row r="{r}">{cells}</row>')
    ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
    rel = 'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    shared = "".join(f"<si><t>{s.replace('&', '&amp;').replace('<', '&lt;')}</t></si>" for s in strings)
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("[Content_Types].xml", '<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"/>')
        z.writestr("xl/workbook.xml", f'<workbook {ns} {rel}><sheets><sheet name="Issues" sheetId="1" r:id="rId1"/></sheets></workbook>')
        z.writestr("xl/_rels/workbook.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="worksheet" Target="worksheets/sheet1.xml"/></Relationships>')
        z.writestr("xl/styles.xml", f'<styleSheet {ns}><cellXfs count="2"><xf numFmtId="0"/><xf numFmtId="22"/></cellXfs></styleSheet>')
        z.writestr("xl/sharedStrings.xml", f"<sst {ns}>{shared}</sst>")
        z.writestr("xl/worksheets/sheet1.xml", f"<worksheet {ns}><sheetData>{''.join(body)}</sheetData></worksheet>")
    return path


class SampleSchemas(unittest.TestCase):
    def test_helpdesk_sample_maps_english_headers(self):
        result = discover_schema.discover(SAMPLES / "helpdesk-export.csv")
        m = {k: v["column"] for k, v in result["mapping"].items()}
        self.assertEqual(m["ticket_id"], "Id")
        self.assertEqual(m["created_at"], "Created at")
        self.assertEqual(m["resolved_at"], "Solved at")
        self.assertEqual(m["category"], "Category")
        self.assertEqual(m["channel"], "Via")
        self.assertEqual(m["satisfaction"], "Satisfaction Score")
        self.assertEqual(result["header_row"], 1)
        self.assertTrue(result["capabilities"]["satisfaction"]["available"])
        self.assertFalse(result["capabilities"]["first_response_time"]["available"])

    def test_chinese_sample_skips_title_row_and_degrades(self):
        result = discover_schema.discover(SAMPLES / "service-desk-export-zh.csv")
        self.assertEqual(result["header_row"], 2)
        m = {k: v["column"] for k, v in result["mapping"].items()}
        self.assertEqual(m["ticket_id"], "\u5de5\u5355\u7f16\u53f7")
        self.assertEqual(m["product"], "\u7cfb\u7edf")
        self.assertEqual(m["resolution"], "\u89e3\u51b3\u65b9\u6848")
        self.assertNotIn("priority", m)
        metrics = analyze_tickets.analyze(SAMPLES / "service-desk-export-zh.csv", result, {}, 7, None, False, 5.0)
        self.assertIn("satisfaction", metrics["skipped"])
        self.assertIn("sla_compliance", metrics["skipped"])
        self.assertEqual(metrics["analyses"]["pareto_by_category"]["product"]["total"], 40)

    def test_xlsx_jira_style_with_title_row(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows = [["Service desk issues export"], [],
                    ["Issue key", "Summary", "Issue Type", "Status", "Priority", "Component/s", "Reporter", "Created", "Resolved"],
                    ["SUP-1", "Cannot sign in", "Incident", "Done", "High", "Auth", "user-1", datetime(2026, 3, 2, 9), datetime(2026, 3, 2, 13)],
                    ["SUP-2", "Invoice missing", "Service request", "Done", "Medium", "Billing", "user-2", datetime(2026, 3, 3, 10), datetime(2026, 3, 4, 10)],
                    ["SUP-3", "Cannot sign in again", "Incident", "In Progress", "High", "Auth", "user-1", datetime(2026, 3, 5, 9), ""]]
            path = write_xlsx(Path(tmp) / "issues.xlsx", rows, {7, 8})
            result = discover_schema.discover(path)
            self.assertEqual(result["header_row"], 3)
            m = {k: v["column"] for k, v in result["mapping"].items()}
            self.assertEqual(m["ticket_id"], "Issue key")
            self.assertEqual(m["category"], "Issue Type")
            self.assertEqual(m["product"], "Component/s")
            self.assertEqual(m["requester"], "Reporter")
            metrics = analyze_tickets.analyze(path, result, {"high": 8}, 7, None, False, 5.0)
            a = metrics["analyses"]
            self.assertEqual(a["resolution_time"]["overall"]["median"], 14.0)
            self.assertEqual(a["backlog"]["open"], 1)
            self.assertEqual(a["repeat_contacts"]["repeat_tickets"], 1)
            self.assertEqual(a["sla_compliance"]["by_priority"]["High"]["breached"], 0)

    def test_servicenow_style_sla_and_reopen_fields(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write_csv(Path(tmp) / "incidents.csv",
                ["Number", "Opened", "Short description", "Category", "Priority", "State", "Caller", "Resolved", "Close notes", "Made SLA", "Reopen count", "Contact type"],
                [["INC001", "2026-01-05 09:00:00", "VPN drops", "Network", "2 - High", "Closed", "c1", "2026-01-05 11:00:00", "Renewed certificate", "true", "0", "Phone"],
                 ["INC002", "2026-01-06 09:00:00", "VPN drops", "Network", "2 - High", "Closed", "c2", "2026-01-07 11:00:00", "Renewed certificate", "false", "1", "Self-service"],
                 ["INC003", "2026-01-08 09:00:00", "New laptop", "Hardware", "4 - Low", "Resolved", "c3", "2026-01-09 09:00:00", "Delivered", "true", "0", "Email"]])
            result = discover_schema.discover(path)
            m = {k: v["column"] for k, v in result["mapping"].items()}
            self.assertEqual(m["ticket_id"], "Number")
            self.assertEqual(m["created_at"], "Opened")
            self.assertEqual(m["subject"], "Short description")
            self.assertEqual(m["sla_met"], "Made SLA")
            self.assertEqual(m["channel"], "Contact type")
            self.assertEqual(m["resolution"], "Close notes")
            metrics = analyze_tickets.analyze(path, result, {}, 7, None, False, 5.0)
            a = metrics["analyses"]
            self.assertEqual(a["sla_compliance"]["breached"], 1)
            self.assertEqual(a["reopen_rate"]["reopened"], 1)
            top = a["pareto_by_category"]["category"]["rows"][0]
            self.assertEqual((top["label"], top["count"]), ("Network", 2))


class Metrics(unittest.TestCase):
    def test_pareto_counts_partition_the_total(self):
        result = discover_schema.discover(SAMPLES / "helpdesk-export.csv")
        metrics = analyze_tickets.analyze(SAMPLES / "helpdesk-export.csv", result, {}, 7, None, False, 5.0)
        pareto = metrics["analyses"]["pareto_by_category"]["category"]
        self.assertEqual(sum(r["count"] for r in pareto["rows"]), metrics["rows"])
        self.assertEqual(pareto["rows"][-1]["cumulative_share"], 100.0)
        self.assertGreaterEqual(pareto["vital_few_share"], 80.0)

    def test_satisfaction_words_and_breach_header_inversion(self):
        self.assertEqual(discover_schema.score_value("Good, I'm satisfied"), 1.0)
        self.assertEqual(discover_schema.score_value("bad"), 0.0)
        mapping = discover_schema.propose_mapping(["SLA breached"], [{"SLA breached": "yes"}, {"SLA breached": "no"}])
        self.assertTrue(mapping["sla_met"]["inverted"])

    def test_cli_round_trip_with_mapping_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            mapping = Path(tmp) / "mapping.json"
            out = Path(tmp) / "metrics.json"
            subprocess.run([sys.executable, str(HERE / "discover_schema.py"), str(SAMPLES / "helpdesk-export.csv"), "--out", str(mapping)], check=True, capture_output=True)
            run = subprocess.run([sys.executable, str(HERE / "analyze_tickets.py"), str(SAMPLES / "helpdesk-export.csv"), "--mapping", str(mapping),
                                  "--sla-target", "high=8", "--out", str(out)], check=True, capture_output=True, text=True)
            self.assertIn("90 tickets", run.stdout)
            self.assertEqual(json.loads(out.read_text(encoding="utf-8"))["rows"], 90)

    def test_date_formats(self):
        self.assertEqual(parse_datetime("2026/01/05 09:12"), datetime(2026, 1, 5, 9, 12))
        self.assertEqual(parse_datetime("2026\u5e741\u67085\u65e5"), datetime(2026, 1, 5))
        self.assertEqual(parse_datetime("03/04/2026 2:30 PM"), datetime(2026, 3, 4, 14, 30))
        self.assertEqual(parse_datetime("03/04/2026", dayfirst=True), datetime(2026, 4, 3))
        self.assertEqual(parse_datetime("2026-01-05T09:00:00Z"), datetime(2026, 1, 5, 9, 0))
        self.assertIsNone(parse_datetime("n/a"))


class Helpers(unittest.TestCase):
    def test_work_hours_skip_weekend(self):
        windows = [calculate_work_hours.parse_window("09:00-17:00")]
        start = datetime.fromisoformat("2026-01-09T16:00:00+00:00")
        end = datetime.fromisoformat("2026-01-12T10:00:00+00:00")
        self.assertEqual(calculate_work_hours.business_hours(start, end, windows, set(range(5)), set(), "UTC"), 2.0)

    def test_encode_escapes_script_breakers(self):
        encoded = encode_report_data.encode({"text": "</script><b>&"})
        self.assertNotIn("</script>", encoded)
        self.assertNotIn("<", encoded)


if __name__ == "__main__":
    unittest.main()
