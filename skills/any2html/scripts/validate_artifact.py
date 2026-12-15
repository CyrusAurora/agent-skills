#!/usr/bin/env python3
"""Run lightweight, dependency-free checks on a generated HTML artifact."""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


EXPORT_WORDS = ("copy", "export", "download", "复制", "导出", "下载")
REMOTE_ATTRS = {
    "audio": "src",
    "iframe": "src",
    "img": "src",
    "script": "src",
    "source": "src",
    "video": "src",
}


class ArtifactParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tags: Counter[str] = Counter()
        self.ids: list[str] = []
        self.lang = ""
        self.has_charset = False
        self.has_viewport = False
        self.remote_dependencies: list[str] = []
        self.export_control = False
        self._in_title = False
        self._title_parts: list[str] = []
        self._button_depth = 0
        self._button_parts: list[str] = []

    @property
    def title(self) -> str:
        return "".join(self._title_parts).strip()

    def handle_starttag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        tag = tag.lower()
        attr_map = {key.lower(): (value or "") for key, value in attrs}
        self.tags[tag] += 1

        if tag == "html":
            self.lang = attr_map.get("lang", "")
        if tag == "meta":
            self.has_charset = self.has_charset or bool(attr_map.get("charset"))
            self.has_viewport = self.has_viewport or (
                attr_map.get("name", "").lower() == "viewport"
            )
        if "id" in attr_map:
            self.ids.append(attr_map["id"])

        if tag == "title":
            self._in_title = True
        if tag == "button":
            self._button_depth += 1
            label = " ".join(
                attr_map.get(key, "") for key in ("aria-label", "title", "value")
            ).lower()
            self.export_control = self.export_control or any(
                word in label for word in EXPORT_WORDS
            )
        dependency_attr = REMOTE_ATTRS.get(tag)
        if dependency_attr:
            self._record_remote(attr_map.get(dependency_attr, ""))
        if tag == "link" and "stylesheet" in attr_map.get("rel", "").lower():
            self._record_remote(attr_map.get("href", ""))

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "title":
            self._in_title = False
        if tag == "button" and self._button_depth:
            label = "".join(self._button_parts).strip().lower()
            self.export_control = self.export_control or any(
                word in label for word in EXPORT_WORDS
            )
            self._button_depth -= 1
            self._button_parts.clear()

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self._title_parts.append(data)
        if self._button_depth:
            self._button_parts.append(data)

    def _record_remote(self, value: str) -> None:
        if value.startswith("//") or urlparse(value).scheme in {"http", "https"}:
            self.remote_dependencies.append(value)


def validate(
    path: Path,
    mode: str,
    allow_remote: bool,
    allow_source_placeholders: bool,
) -> list[str]:
    errors: list[str] = []
    if not path.is_file():
        return [f"file not found: {path}"]
    if path.suffix.lower() not in {".html", ".htm"}:
        return ["artifact must use an .html or .htm extension"]

    content = path.read_text(encoding="utf-8")
    parser = ArtifactParser()
    try:
        parser.feed(content)
        parser.close()
    except Exception as exc:  # HTMLParser errors are rare but actionable.
        return [f"HTML parse error: {exc}"]

    if not re.search(r"<!doctype\s+html", content, re.IGNORECASE):
        errors.append("missing <!doctype html>")
    if parser.tags["html"] != 1:
        errors.append("expected exactly one <html> element")
    if not parser.lang:
        errors.append("missing lang attribute on <html>")
    if not parser.has_charset:
        errors.append("missing <meta charset>")
    if not parser.has_viewport:
        errors.append("missing responsive viewport meta tag")
    if not parser.title:
        errors.append("missing non-empty <title>")
    if parser.tags["main"] != 1:
        errors.append("expected exactly one <main> landmark")
    if parser.tags["h1"] != 1:
        errors.append("expected exactly one <h1>")

    duplicate_ids = sorted(
        identifier
        for identifier, count in Counter(parser.ids).items()
        if identifier and count > 1
    )
    if duplicate_ids:
        errors.append(f"duplicate id values: {', '.join(duplicate_ids)}")

    if not allow_remote and parser.remote_dependencies:
        errors.append(
            "remote dependency found; embed it or pass --allow-remote: "
            + ", ".join(parser.remote_dependencies)
        )

    has_template_placeholders = bool(re.search(r"\{\{[^{}]+\}\}", content))
    if allow_source_placeholders and mode != "editor":
        errors.append("--allow-source-placeholders requires --mode editor")
    elif has_template_placeholders and not allow_source_placeholders:
        errors.append("unresolved {{...}} template placeholder")

    if mode == "editor" and not parser.export_control:
        errors.append("editor has no copy/export/download control")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument(
        "--mode",
        choices=("reader", "editor"),
        default="reader",
        help="Use editor only when the page changes data or decision state.",
    )
    parser.add_argument(
        "--allow-remote",
        action="store_true",
        help="Allow remote runtime assets such as CDN scripts or remote images.",
    )
    parser.add_argument(
        "--allow-source-placeholders",
        action="store_true",
        help=(
            "Allow intentional {{...}} variables preserved from source material. "
            "Valid only with --mode editor."
        ),
    )
    args = parser.parse_args()

    errors = validate(
        args.path,
        args.mode,
        args.allow_remote,
        args.allow_source_placeholders,
    )
    if errors:
        print(f"FAIL {args.path}")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PASS {args.path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
