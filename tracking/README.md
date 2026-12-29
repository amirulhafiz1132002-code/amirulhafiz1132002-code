# AMRHZ Live Development Tracking

This layer observes **only** the profile repository:

`amirulhafiz1132002-code/amirulhafiz1132002-code`

It does not claim to monitor every AMRHZ/AP1 repository or any application's runtime.

## Data flow

```text
GitHub Actions (15-minute schedule / manual dispatch)
        |
        v
tracking/collectors/github_collector.py
        |
        +---- GitHub REST API (read-only observations)
        |
        v
tracking-data/latest-status.json  [canonical data]
        |
        v
tracking/renderers/svg_renderer.py
        |
        v
tracking/live-tracker.svg  [README visual]
```

## Collected signals

- Repository visibility, default branch, archived/disabled flags and last push time.
- Latest non-bot commit SHA, message, timestamp and URL (avoids treating this workflow's own refresh commits as development activity).
- Latest GitHub Actions run status and conclusion, when the API exposes one.
- UTC observation timestamp and per-check evidence status.

## Status semantics

- `VERIFIED`: the relevant GitHub API response was successfully retrieved.
- `OBSERVED`: repository metadata and latest non-bot commit were retrieved; this is not a health or quality verdict.
- `PARTIAL`: only some required observations succeeded.
- `UNKNOWN`: data could not be retrieved; never interpret this as healthy.
- `NO_RUNS_FOUND`: no Actions run was returned for the repository.
- `NOT_YET_COLLECTED`: initial SVG placeholder before the first successful collector run.

A successful API read does not prove application runtime health, test correctness, deployment availability or project completion.

## Files

- `collectors/github_collector.py`: read-only GitHub REST API collector and orchestration.
- `renderers/svg_renderer.py`: deterministic SVG renderer driven by the canonical JSON.
- `../tracking-data/latest-status.json`: generated latest observation.
- `live-tracker.svg`: generated README visualization (initially a truthful pending-state placeholder).
- `../.github/workflows/amrhz-live-tracking.yml`: scheduled/manual workflow.
- `../README.md`: embeds the generated SVG.

## Schedule and activation boundary

The workflow is configured for every 15 minutes and manual dispatch. GitHub scheduled workflows run from the repository's default branch. The repository default branch is currently `Amrhz`; this implementation is still isolated on `feat/amrhz-live-tracking-layer`, so scheduled collection is **not active**. It must be reviewed and merged into `Amrhz` before scheduled collection can begin.

## Security and governance

- No personal access token is stored in source.
- The collector makes read-only GitHub API requests.
- Workflow permissions are limited to Actions read and repository contents write, the latter solely to publish the generated JSON/SVG snapshot.
- The workflow updates only `tracking-data/latest-status.json` and `tracking/live-tracker.svg`.
- No other repository, deployment, release or application runtime is accessed or modified.
- No merge or publication to the default branch is performed by this feature branch.
