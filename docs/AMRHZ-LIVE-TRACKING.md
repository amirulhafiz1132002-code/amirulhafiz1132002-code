# AMRHZ Live Development Tracking

**Scope:** profile repository only  
**Repository:** `amirulhafiz1132002-code/amirulhafiz1132002-code`  
**Initial branch:** `feat/amrhz-live-tracking-layer`  
**Collection interval:** 15 minutes, plus manual dispatch

## Objective

Add an isolated, evidence-based development tracking layer to the AMRHZ GitHub profile repository without changing the application source or other repositories.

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
Profile README tracking entry
```

## Current implementation boundary

The collector reads repository metadata, the latest commit and the latest Actions run. It records the observation timestamp and explicit check states. It does not execute project tests, inspect local Termux state, verify deployments, or infer completion percentages.

The workflow commits a changed snapshot to the same repository. It has no push trigger, so its own snapshot commit does not recursively invoke it.

## Activation boundary

The workflow is being prepared on a feature branch. GitHub scheduled workflows only run from the default branch. No scheduled live collection is claimed until the change is reviewed and merged into the default branch. Manual workflow dispatch also requires the workflow to be available on the repository's default branch in the usual GitHub Actions interface.

## Data integrity

- Every observation includes UTC generation time.
- Commit SHA is recorded as a stable source reference.
- API failures remain UNKNOWN/PARTIAL.
- API success is not equivalent to runtime health or release readiness.
- No cross-repository access is attempted.

## Change boundary

This layer does not modify AP1-ONE, AP1-WEB-Console, AMRHZ-AI-13, or any other repository. It does not merge itself, publish a release, deploy an application, or change repository settings.
