#!/usr/bin/env python3
"""Serialize JSON so it is safe to paste inside an HTML script element."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def encode(payload: object) -> str:
    rendered = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    return (
        rendered.replace("&", "\\u0026")
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Encode a JSON file for safe inline-script embedding.")
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    payload = json.loads(args.source.read_text(encoding="utf-8"))
    print(encode(payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
