#!/usr/bin/env python3
"""Collect a read-only status snapshot for the AMRHZ profile repository."""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tracking.renderers.svg_renderer import main as render_svg  # noqa: E402

API = "https://api.github.com"
REPOSITORY = os.environ.get(
    "GITHUB_REPOSITORY",
    "amirulhafiz1132002-code/amirulhafiz1132002-code",
)
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def get_json(path: str):
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "AMRHZ-Live-Development-Tracking",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    request = Request(f"{API}{path}", headers=headers)
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def main() -> int:
    snapshot = {
        "schema_version": "1.1.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "tracking_scope": "profile-repository-only",
        "source": "GitHub REST API",
        "repository": REPOSITORY,
        "observation_status": "UNKNOWN",
        "checks": {},
    }

    try:
        repo = get_json(f"/repos/{REPOSITORY}")
        snapshot["repository_metadata"] = {
            "visibility": repo.get("visibility"),
            "default_branch": repo.get("default_branch"),
            "archived": repo.get("archived"),
            "disabled": repo.get("disabled"),
            "pushed_at": repo.get("pushed_at"),
            "html_url": repo.get("html_url"),
        }
        snapshot["checks"]["repository_metadata"] = "VERIFIED"

        commits = get_json(f"/repos/{REPOSITORY}/commits?per_page=20")
        if commits:
            # Ignore this workflow's own commits so the tracker reports the
            # latest non-bot development commit rather than its data refresh.
            commit = next(
                (
                    item for item in commits
                    if (item.get("author") or {}).get("login") != "github-actions[bot]"
                    and (item.get("committer") or {}).get("login") != "github-actions[bot]"
                ),
                commits[0],
            )
            commit_data = commit.get("commit", {})
            snapshot["latest_commit"] = {
                "sha": commit.get("sha"),
                "url": commit.get("html_url"),
                "message": (commit_data.get("message") or "").splitlines()[0],
                "committed_at": (
                    commit_data.get("committer", {}).get("date")
                    or commit_data.get("author", {}).get("date")
                ),
            }
            snapshot["checks"]["latest_commit"] = "VERIFIED"
        else:
            snapshot["checks"]["latest_commit"] = "UNKNOWN"

        try:
            runs = get_json(f"/repos/{REPOSITORY}/actions/runs?per_page=1")
            items = runs.get("workflow_runs", [])
            if items:
                run = items[0]
                snapshot["latest_workflow_run"] = {
                    "name": run.get("name"),
                    "status": run.get("status"),
                    "conclusion": run.get("conclusion"),
                    "run_number": run.get("run_number"),
                    "updated_at": run.get("updated_at"),
                    "url": run.get("html_url"),
                    "head_sha": run.get("head_sha"),
                }
                snapshot["checks"]["workflow_runs"] = "VERIFIED"
            else:
                snapshot["checks"]["workflow_runs"] = "NO_RUNS_FOUND"
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
            snapshot["checks"]["workflow_runs"] = "UNKNOWN"
            snapshot["workflow_error"] = f"{type(exc).__name__}: {exc}"

        snapshot["observation_status"] = (
            "OBSERVED"
            if snapshot["checks"].get("repository_metadata") == "VERIFIED"
            and snapshot["checks"].get("latest_commit") == "VERIFIED"
            else "PARTIAL"
        )
    except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
        snapshot["observation_status"] = "UNKNOWN"
        snapshot["error"] = f"{type(exc).__name__}: {exc}"
        print(json.dumps(snapshot, indent=2), file=sys.stderr)
        return 1

    data_path = ROOT / "tracking-data" / "latest-status.json"
    data_path.parent.mkdir(parents=True, exist_ok=True)
    data_path.write_text(
        json.dumps(snapshot, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    render_svg()
    print(json.dumps(snapshot, indent=2, ensure_ascii=False))
    print(f"SVG_RENDERED={ROOT / 'tracking' / 'live-tracker.svg'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
