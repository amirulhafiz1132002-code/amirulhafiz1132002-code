# AMRHZ Live Development Tracking

**Scope:** profile repository only  
**Repository:** `amirulhafiz1132002-code/amirulhafiz1132002-code`  
**Implementation branch:** `feat/amrhz-live-tracking-layer`  
**Default branch:** `Amrhz`  
**Collection interval:** 15 minutes, plus manual dispatch after default-branch activation

## Objective

Add an isolated, evidence-based development tracking layer to the AMRHZ profile repository. The profile README displays a generated SVG driven by a canonical JSON snapshot.

## Architecture

```text
GitHub Actions (schedule / manual)
          |
          v
tracking/collectors/github_collector.py
          |
          v
GitHub REST API (read-only observations)
          |
          v
tracking-data/latest-status.json
          |
          v
tracking/renderers/svg_renderer.py
          |
          v
tracking/live-tracker.svg
          |
          v
Profile README
```

## Current implementation

The collector reads repository metadata, the latest non-bot commit and the latest Actions run. It records the observation timestamp and explicit check states. It does not execute project tests, inspect local Termux state, verify deployments, or infer completion percentages.

The renderer consumes only the JSON snapshot and generates the README SVG. The initial SVG is explicitly marked `NOT YET COLLECTED` until a successful workflow run replaces it.

The workflow commits a changed JSON/SVG snapshot to the same repository. It has no push trigger, so its own snapshot commit does not recursively invoke another run. The collector excludes the workflow's own bot commits when identifying the latest development commit.

## Activation boundary

The implementation is on `feat/amrhz-live-tracking-layer`. The repository default branch is `Amrhz`. GitHub scheduled workflows only run from the default branch; manual dispatch also requires the workflow to be available there. Therefore, live collection is not active until the feature branch is reviewed and merged into `Amrhz`.

## Data integrity

- Every collection attempt includes a UTC generation timestamp.
- Commit SHA is recorded as a stable source reference.
- API failures remain `UNKNOWN` or `PARTIAL`.
- API success is not equivalent to runtime health or release readiness.
- No cross-repository access is attempted.
- The SVG is a visual rendering of JSON observations, not an independent data source.

## Change boundary

This layer does not modify AP1-ONE, AP1-WEB-Console, AMRHZ-AI-13, or any other repository. It does not merge itself, publish a release, deploy an application, or change repository settings.
