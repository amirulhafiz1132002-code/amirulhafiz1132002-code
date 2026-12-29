#!/usr/bin/env python3
"""Render an accessible AMRHZ tracking SVG from the canonical JSON snapshot."""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "tracking-data" / "latest-status.json"
TARGET = ROOT / "tracking" / "live-tracker.svg"


def esc(value: object) -> str:
    return html.escape(str(value if value is not None else "UNKNOWN"), quote=True)


def main() -> None:
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    checks = data.get("checks", {})
    status = data.get("observation_status", "UNKNOWN")
    repo = data.get("repository", "repository unavailable")
    generated = data.get("generated_at", "not collected")
    commit = data.get("latest_commit") or {}
    run = data.get("latest_workflow_run") or {}

    nodes = [
        ("REPOSITORY", checks.get("repository_metadata", "UNKNOWN"), 105, 170, "#62f5dc"),
        ("LATEST COMMIT", checks.get("latest_commit", "UNKNOWN"), 300, 170, "#62c9ff"),
        ("ACTIONS", checks.get("workflow_runs", "UNKNOWN"), 495, 170, "#b39aff"),
        ("COLLECTOR", status, 690, 170, "#f4ce83"),
    ]
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 330" role="img" aria-labelledby="title desc">',
        '<title id="title">AMRHZ live development tracking</title>',
        '<desc id="desc">Repository observations generated from GitHub API data. Status: ' + esc(status) + '.</desc>',
        '<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0b2231"/><stop offset="1" stop-color="#06111d"/></linearGradient></defs>',
        '<rect width="1000" height="330" rx="22" fill="url(#bg)"/>',
        '<rect x="1" y="1" width="998" height="328" rx="21" fill="none" stroke="#285064"/>',
        '<text x="34" y="42" fill="#62f5dc" font-family="monospace" font-size="12" letter-spacing="2">AMRHZ / AP1 · OBSERVED REPOSITORY STATE</text>',
        '<text x="34" y="78" fill="#e9f8ff" font-family="Arial,sans-serif" font-size="24" font-weight="700">GLOBAL DEVELOPMENT TRACKER</text>',
        '<text x="34" y="105" fill="#9bb8c7" font-family="monospace" font-size="12">' + esc(repo) + '</text>',
    ]
    for x1, x2 in [(150, 255), (345, 450), (540, 645)]:
        parts.append(f'<path d="M{x1} 170 H{x2}" stroke="#4b8d9c" stroke-width="2" stroke-dasharray="5 7"/>')
    for label, state, x, y, color in nodes:
        parts.append(f'<circle cx="{x}" cy="{y}" r="25" fill="{color}" fill-opacity=".13" stroke="{color}" stroke-width="1.5"/>')
        parts.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>')
        parts.append(f'<text x="{x}" y="215" text-anchor="middle" fill="#dceef5" font-family="monospace" font-size="10">{esc(label)}</text>')
        parts.append(f'<text x="{x}" y="235" text-anchor="middle" fill="{color}" font-family="monospace" font-size="10">{esc(state)}</text>')
    parts.extend([
        '<text x="790" y="154" fill="#9bb8c7" font-family="monospace" font-size="10">OVERALL</text>',
        '<text x="790" y="180" fill="#62f5dc" font-family="monospace" font-size="17" font-weight="700">' + esc(status) + '</text>',
        '<text x="34" y="278" fill="#9bb8c7" font-family="monospace" font-size="11">COMMIT: ' + esc((commit.get("sha") or "NOT AVAILABLE")[:12]) + '</text>',
        '<text x="34" y="300" fill="#9bb8c7" font-family="monospace" font-size="10">WORKFLOW: ' + esc(run.get("status", "NO DATA")) + ' / ' + esc(run.get("conclusion", "—")) + '</text>',
        '<text x="966" y="300" text-anchor="end" fill="#9bb8c7" font-family="monospace" font-size="10">OBSERVED UTC: ' + esc(generated) + '</text>',
        '<text x="966" y="320" text-anchor="end" fill="#668697" font-family="monospace" font-size="8">API OBSERVATION ≠ APPLICATION HEALTH</text>',
        '</svg>',
    ])
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text("\n".join(parts) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
