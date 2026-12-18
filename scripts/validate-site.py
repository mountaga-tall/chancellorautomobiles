#!/usr/bin/env python3
"""Validate Chancellor's static pages without third-party dependencies."""
from __future__ import annotations
import json
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
HTML_FILES = ("index.html", "vehicules.html", "pieces.html", "en/index.html", "en/vehicles.html", "en/parts.html")

class PageAudit(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.duplicates: set[str] = set()
        self.references: list[tuple[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        identifier = values.get("id")
        if identifier:
            if identifier in self.ids:
                self.duplicates.add(identifier)
            self.ids.add(identifier)
        for attribute in ("href", "src"):
            value = values.get(attribute)
            if value:
                self.references.append((tag, value.strip()))

errors: list[str] = []
audits: dict[str, PageAudit] = {}
for page in HTML_FILES:
    path = ROOT / page
    if not path.is_file():
        errors.append(f"{page}: missing page")
        continue
    parser = PageAudit()
    parser.feed(path.read_text(encoding="utf-8"))
    audits[page] = parser
    for identifier in sorted(parser.duplicates):
        errors.append(f"{page}: duplicate id #{identifier}")

for page, audit in audits.items():
    origin = ROOT / page
    for tag, reference in audit.references:
        parsed = urlsplit(reference)
        if parsed.scheme or parsed.netloc or reference.startswith("//"):
            continue
        local_path = unquote(parsed.path)
        candidate = (ROOT / local_path.lstrip("/")) if local_path.startswith("/") else (origin.parent / local_path)
        if not local_path:
            candidate = origin
        candidate = candidate.resolve()
        if candidate.is_dir():
            candidate = candidate / "index.html"
        if not candidate.is_file():
            errors.append(f"{page}: broken local {tag} reference {reference}")
            continue
        fragment = unquote(parsed.fragment)
        if fragment and candidate.suffix.lower() == ".html":
            relative = candidate.relative_to(ROOT).as_posix()
            target = audits.get(relative)
            if target and fragment not in target.ids:
                errors.append(f"{page}: {reference} points to missing #{fragment} in {relative}")

for manifest in ("manifest.webmanifest", "en/manifest.webmanifest"):
    try:
        json.loads((ROOT / manifest).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"{manifest}: invalid JSON ({exc})")
try:
    ET.parse(ROOT / "sitemap.xml")
except (OSError, ET.ParseError) as exc:
    errors.append(f"sitemap.xml: invalid XML ({exc})")

if errors:
    print("Chancellor site quality checks failed:")
    for error in errors:
        print(f" - {error}")
    sys.exit(1)
print(f"Chancellor site quality checks passed: {len(audits)} pages, local references, anchors, manifests and sitemap.")
