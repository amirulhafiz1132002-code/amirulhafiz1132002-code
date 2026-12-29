# AMRHZ Live Development Tracking

This layer initially tracks **only** the profile repository:

`amirulhafiz1132002-code/amirulhafiz1132002-code`

It does not claim to monitor all 37 repositories or any other repository's runtime.

## Collected signals

- Repository visibility, default branch, archived/disabled flags and last push time.
- Latest commit SHA, message and commit timestamp.
- Latest GitHub Actions run status and conclusion, when the API exposes one.
- UTC observation timestamp and per-check evidence status.

## Status semantics

- `VERIFIED`: the relevant GitHub API response was successfully retrieved.
- `OBSERVED`: repository metadata and latest commit were retrieved; this is not a health or quality verdict.
- `PARTIAL`: only some required observations succeeded.
- `UNKNOWN`: data could not be retrieved; never interpret this as healthy.
- `NO_RUNS_FOUND`: no Actions run was returned for the repository.

A successful API read does not prove application runtime health, test correctness, deployment availability or project completion.

## Files

- `collectors/github_collector.py`: read-only GitHub REST API collector.
- `../tracking-data/latest-status.json`: generated latest observation.
- `../.github/workflows/amrhz-live-tracking.yml`: scheduled/manual workflow.

## Schedule and activation boundary

The workflow is configured for every 15 minutes and manual dispatch. GitHub scheduled workflows run from the repository's default branch. Therefore, while this implementation remains on the feature branch, scheduled collection is **not active**. It must be reviewed and merged into the default branch before scheduled runs can begin.

The workflow uses the repository-scoped `GITHUB_TOKEN`; it does not access other private repositories. The generated JSON is committed only when its content changes. The workflow has no push trigger, preventing its own data commit from recursively starting another run.

## Security and governance

- No personal access token is stored in source.
- The collector makes read-only GitHub API requests.
- Workflow permissions are limited to Actions read and repository contents write, the latter solely to publish the generated snapshot.
- No deployment, release, merge, or changes to other repositories are performed by this layer.
