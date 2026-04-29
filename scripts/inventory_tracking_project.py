#!/usr/bin/env python3
"""Read-only tracking inventory helper.

Run from a client project root. It scans common project docs, environment key
names, report folders, and scripts for tracking-related platform signals.
Values are redacted by design; this script should never print secrets.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path


ROOT = Path.cwd()
CONNECTION_DOC_NAMES = {
    "connection.md",
    "connections.md",
    "connect.md",
}
SKIP_CONNECTION_DOC_DIRS = {
    ".git",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    "dist",
    "build",
    "reports",
}
TRACKING_TERMS = [
    "google_ads",
    "google ads",
    "gclid",
    "gbraid",
    "wbraid",
    "ga4",
    "gtm",
    "meta",
    "facebook",
    "fbclid",
    "fbc",
    "fbp",
    "gohighlevel",
    "ghl",
    "airtable",
    "hubspot",
    "shopify",
    "wordpress",
    "elementor",
    "webflow",
    "typeform",
    "n8n",
    "make",
    "zapier",
    "webhook",
    "offline conversion",
    "conversion action",
    "qualified",
    "paid",
    "betalt",
]


def env_keys() -> list[str]:
    env_path = ROOT / ".env"
    if not env_path.exists():
        return []
    keys: list[str] = []
    for line in env_path.read_text(errors="ignore").splitlines():
        if not line or line.lstrip().startswith("#") or "=" not in line:
            continue
        key = line.split("=", 1)[0].strip()
        if key:
            keys.append(key)
    return keys


def read_small(path: Path, limit: int = 200_000) -> str:
    try:
        if path.stat().st_size > limit:
            return path.read_text(errors="ignore")[:limit]
        return path.read_text(errors="ignore")
    except Exception:
        return ""


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def is_skipped_connection_doc(path: Path) -> bool:
    return any(part in SKIP_CONNECTION_DOC_DIRS for part in path.relative_to(ROOT).parts[:-1])


def connection_docs(max_files: int = 50) -> list[Path]:
    docs: list[Path] = []

    # Prefer client-root registries first; this is the common client-folder convention.
    for path in ROOT.iterdir():
        if path.is_file() and path.name.lower() in CONNECTION_DOC_NAMES:
            docs.append(path)

    # Then allow close-by variants such as docs/client-connection.md or internal/connections.md.
    for path in ROOT.rglob("*.md"):
        if len(docs) >= max_files:
            break
        if not path.is_file() or is_skipped_connection_doc(path):
            continue
        name = path.name.lower()
        if name in CONNECTION_DOC_NAMES or "connection" in name or "connections" in name:
            docs.append(path)

    return sorted(set(docs), key=lambda p: (len(p.relative_to(ROOT).parts), rel(p)))


def signal_counts(paths: list[Path]) -> dict[str, int]:
    counts = {term: 0 for term in TRACKING_TERMS}
    for path in paths:
        text = read_small(path).lower()
        for term in TRACKING_TERMS:
            counts[term] += text.count(term)
    return {k: v for k, v in sorted(counts.items()) if v}


def list_files(patterns: list[str], max_files: int = 200) -> list[str]:
    out: list[str] = []
    for pattern in patterns:
        for path in ROOT.glob(pattern):
            if path.is_file():
                out.append(str(path.relative_to(ROOT)))
            if len(out) >= max_files:
                return sorted(set(out))
    return sorted(set(out))


def main() -> None:
    conn_docs = connection_docs()
    docs = [p for p in [ROOT / "AGENTS.md", ROOT / "CLAUDE.md"] if p.exists()]
    docs.extend(conn_docs)
    config_files = list(ROOT.glob("clients/**/audit_config*.json")) + list(ROOT.glob("**/*config*.json"))
    scripts = list(ROOT.glob("scripts/*")) + list(ROOT.glob("**/*.py")) + list(ROOT.glob("**/*.js"))
    reports = list(ROOT.glob("reports/**/*"))
    reports = [p for p in reports if p.is_file()]

    keys = env_keys()
    key_platforms = {
        "google_ads": any(k.startswith("GOOGLE_ADS") for k in keys),
        "meta": any(k.startswith("META") or "FACEBOOK" in k for k in keys),
        "ga4": any(k.startswith("GA4") for k in keys),
        "gtm": any(k.startswith("GTM") for k in keys),
        "ghl": any(k.startswith("GHL") for k in keys),
        "airtable": any(k.startswith("AIRTABLE") for k in keys),
        "shopify": any(k.startswith("SHOPIFY") for k in keys),
        "gsc": any(k.startswith("GSC") for k in keys),
        "bigquery": any(k.startswith("BIGQUERY") or k == "GOOGLE_APPLICATION_CREDENTIALS" for k in keys),
    }

    sample_paths = docs + config_files[:20] + scripts[:80] + reports[:80]
    payload = {
        "project_root": str(ROOT),
        "env_key_count": len(keys),
        "env_keys": keys,
        "platforms_from_env_keys": key_platforms,
        "core_docs": [rel(p) for p in docs],
        "connection_docs": [rel(p) for p in conn_docs],
        "tracking_signal_counts": signal_counts(sample_paths),
        "likely_config_files": list_files(["clients/**/audit_config*.json", "**/*tracking*.json", "**/*connection*.md", "**/*connections*.md"]),
        "tracking_scripts": [
            f for f in list_files(["scripts/*", "**/*.py", "**/*.js"])
            if re.search(r"(track|conversion|ads|ga4|gtm|ghl|meta|webhook|reconcil)", f, re.I)
        ],
        "recent_reports": list_files(["reports/**/*audit*.md", "reports/**/*tracking*.md", "reports/**/*reconciliation*.json", "reports/daily-ppc/**/*"]),
    }
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
