#!/usr/bin/env python3
"""Read ticket exports (CSV, TSV, TXT, XLSX, XLSM) with the Python standard library only."""

from __future__ import annotations

import csv
import io
import re
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET

NULL_MARKERS = {"", "-", "--", "\u2014", "\u2014\u2014", "/", "n/a", "na", "null", "none", "nan", "\u65e0", "\u6682\u65e0", "\u7a7a"}
HEADER_HINTS = (
    "id", "key", "number", "ticket", "case", "incident", "issue", "subject", "summary", "title",
    "description", "status", "state", "priority", "category", "type", "created", "opened",
    "resolved", "closed", "solved", "assignee", "group", "requester", "channel", "source",
    "\u5de5\u5355", "\u7f16\u53f7", "\u6807\u9898", "\u63cf\u8ff0", "\u72b6\u6001",
    "\u65f6\u95f4", "\u5206\u7c7b", "\u4f18\u5148\u7ea7", "\u5904\u7406",
)
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
REL_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"


def clean(value: Any) -> str:
    if value is None:
        return ""
    return str(value).replace("\u3000", " ").strip()


def is_null(value: Any) -> bool:
    return clean(value).casefold() in NULL_MARKERS


def decode_text(raw: bytes) -> tuple[str, str]:
    for encoding in ("utf-8-sig", "gb18030", "big5", "latin-1"):
        try:
            return raw.decode(encoding), encoding
        except UnicodeDecodeError:
            continue
    raise ValueError("cannot decode file")


def read_delimited(path: Path) -> dict[str, Any]:
    text, encoding = decode_text(path.read_bytes())
    try:
        delimiter = csv.Sniffer().sniff(text[:65536], delimiters=",\t;|").delimiter
    except csv.Error:
        delimiter = "\t" if path.suffix.lower() == ".tsv" else ","
    rows = [list(row) for row in csv.reader(io.StringIO(text, newline=""), delimiter=delimiter)]
    return {"sheets": [{"name": path.stem, "rows": rows}], "encoding": encoding, "delimiter": delimiter}


def _col_index(ref: str) -> int:
    letters = re.match(r"[A-Z]+", ref).group(0)
    index = 0
    for char in letters:
        index = index * 26 + (ord(char) - 64)
    return index - 1


def read_xlsx(path: Path) -> dict[str, Any]:
    try:
        archive = zipfile.ZipFile(path)
    except zipfile.BadZipFile as exc:
        raise ValueError(f"not a valid XLSX workbook: {exc}") from exc
    with archive:
        names = set(archive.namelist())
        shared: list[str] = []
        if "xl/sharedStrings.xml" in names:
            root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
            for item in root.findall("m:si", NS):
                shared.append("".join(node.text or "" for node in item.iter(f"{{{NS['m']}}}t")))
        workbook = ET.fromstring(archive.read("xl/workbook.xml"))
        rels = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        targets = {rel.get("Id"): rel.get("Target") for rel in rels}
        date_styles = _date_styles(archive, names)
        sheets = []
        for sheet in workbook.find("m:sheets", NS):
            target = targets[sheet.get(REL_NS)].lstrip("/")
            target = target if target.startswith("xl/") else "xl/" + target
            root = ET.fromstring(archive.read(target))
            rows: list[list[Any]] = []
            for row in root.iter(f"{{{NS['m']}}}row"):
                values: dict[int, Any] = {}
                for cell in row.findall("m:c", NS):
                    kind = cell.get("t")
                    raw = cell.find("m:v", NS)
                    if kind == "s" and raw is not None:
                        value: Any = shared[int(raw.text)]
                    elif kind == "inlineStr":
                        value = "".join(node.text or "" for node in cell.iter(f"{{{NS['m']}}}t"))
                    elif raw is None:
                        value = ""
                    elif kind in ("str", "b", "e"):
                        value = raw.text or ""
                    else:
                        number = float(raw.text)
                        if int(cell.get("s", "0")) in date_styles:
                            value = excel_serial_to_datetime(number).isoformat(sep=" ")
                        else:
                            value = int(number) if number.is_integer() else number
                    values[_col_index(cell.get("r"))] = value
                row_number = int(row.get("r", len(rows) + 1))
                while len(rows) < row_number - 1:
                    rows.append([])
                width = max(values) + 1 if values else 0
                rows.append([values.get(i, "") for i in range(width)])
            sheets.append({"name": sheet.get("name"), "state": sheet.get("state", "visible"), "rows": rows})
    return {"sheets": sheets}


def _date_styles(archive: zipfile.ZipFile, names: set[str]) -> set[int]:
    if "xl/styles.xml" not in names:
        return set()
    root = ET.fromstring(archive.read("xl/styles.xml"))
    custom = {}
    numfmts = root.find("m:numFmts", NS)
    if numfmts is not None:
        for fmt in numfmts:
            custom[int(fmt.get("numFmtId"))] = fmt.get("formatCode", "")
    builtin_dates = set(range(14, 23)) | {45, 46, 47}
    result = set()
    xfs = root.find("m:cellXfs", NS)
    if xfs is None:
        return result
    for index, xf in enumerate(xfs):
        fmt_id = int(xf.get("numFmtId", "0"))
        code = custom.get(fmt_id, "").lower()
        if fmt_id in builtin_dates or (code and re.search(r"[ymdh]", re.sub(r'"[^"]*"|\[[^\]]*\]', "", code))):
            result.add(index)
    return result


def excel_serial_to_datetime(serial: float) -> datetime:
    return datetime(1899, 12, 30) + timedelta(days=serial)


def read_table(path: Path) -> dict[str, Any]:
    suffix = path.suffix.lower()
    if suffix in {".csv", ".tsv", ".txt"}:
        return read_delimited(path)
    if suffix in {".xlsx", ".xlsm"}:
        return read_xlsx(path)
    raise ValueError(f"unsupported format {suffix or '<none>'}: use CSV, TSV, TXT, XLSX or XLSM (save .xls as .xlsx first)")


def header_score(row: list[Any]) -> float:
    cells = [clean(value) for value in row if clean(value)]
    if len(cells) < 2:
        return -1.0
    unique_ratio = len(set(cells)) / len(cells)
    text_ratio = sum(not re.fullmatch(r"[\d.:/ -]+", value) for value in cells) / len(cells)
    hints = sum(any(hint in value.lower() for hint in HEADER_HINTS) for value in cells)
    return len(cells) * 0.5 + unique_ratio + text_ratio * 2 + hints * 2


def detect_header(rows: list[list[Any]]) -> tuple[int, list[dict[str, Any]]]:
    """Return the 1-based header row with the best score among the first 20 rows."""
    candidates = [
        {"row": index + 1, "score": round(header_score(row), 2), "values": [clean(v) for v in row if clean(v)][:12]}
        for index, row in enumerate(rows[:20])
    ]
    ranked = sorted((c for c in candidates if c["score"] >= 0), key=lambda c: (-c["score"], c["row"]))
    return (ranked[0]["row"] if ranked else 1), ranked[:3]


def records(rows: list[list[Any]], header_row: int) -> tuple[list[str], list[dict[str, Any]]]:
    headers = [clean(value) or f"column_{i + 1}" for i, value in enumerate(rows[header_row - 1])]
    seen: dict[str, int] = {}
    for i, name in enumerate(headers):
        if name in seen:
            seen[name] += 1
            headers[i] = f"{name} ({seen[name]})"
        else:
            seen[name] = 1
    output = []
    for row in rows[header_row:]:
        if not any(clean(v) for v in row):
            continue
        output.append({headers[i]: (row[i] if i < len(row) else "") for i in range(len(headers))})
    return headers, output


DATE_FORMATS = (
    "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d", "%Y/%m/%d %H:%M:%S", "%Y/%m/%d %H:%M", "%Y/%m/%d",
    "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M", "%d.%m.%Y %H:%M", "%d.%m.%Y", "%d/%b/%y %I:%M %p", "%d/%b/%Y %I:%M %p",
    "%b %d, %Y %H:%M", "%b %d, %Y", "%d %b %Y %H:%M", "%d %b %Y",
)


def parse_datetime(value: Any, dayfirst: bool = False) -> datetime | None:
    if isinstance(value, datetime):
        return value.replace(tzinfo=None)
    text = clean(value)
    if not text or is_null(text):
        return None
    if isinstance(value, (int, float)) and 20000 < float(value) < 80000:
        return excel_serial_to_datetime(float(value))
    match = re.fullmatch(r"(\d{4})\u5e74(\d{1,2})\u6708(\d{1,2})\u65e5\s*(\d{1,2})?[:\u65f6]?(\d{1,2})?.*", text)
    if match:
        y, mo, d, h, mi = match.groups()
        return datetime(int(y), int(mo), int(d), int(h or 0), int(mi or 0))
    iso = text.replace("Z", "+00:00")
    try:
        parsed = datetime.fromisoformat(iso)
        return parsed if parsed.tzinfo is None else parsed.astimezone(timezone.utc).replace(tzinfo=None)
    except ValueError:
        pass
    slash = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})(?:\s+(\d{1,2}):(\d{2})(?::(\d{2}))?\s*([AaPp][Mm])?)?", text)
    if slash:
        a, b, y, h, mi, s, ampm = slash.groups()
        month, day = (int(b), int(a)) if dayfirst else (int(a), int(b))
        hour = int(h or 0)
        if ampm:
            hour = hour % 12 + (12 if ampm.lower() == "pm" else 0)
        try:
            return datetime(int(y), month, day, hour, int(mi or 0), int(s or 0))
        except ValueError:
            return None
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            continue
    return None
