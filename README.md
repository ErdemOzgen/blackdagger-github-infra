# BlackDagger GitHub Infra · Retired Workflow Governance Archive

This repository preserves and cryptographically verifies **30 retired workflow definitions** across two passive, non-executable archive trees (`archive/jobs` and `github-yamls`) for **BlackDagger v3**. All 15 previously active `.github/workflows/*.yaml` pipelines have been retired so unreviewed remote jobs cannot execute automatically. No GitHub tokens, external accounts, or remote runners are required.

## Highlights

- **Zero active remote pipelines**: All 15 legacy active workflows were safely moved out of `.github/workflows/` into `archive/jobs/`.
- **Tamper-evident catalog**: [catalog.json](catalog.json) pins exact paths, SHA-256 digests, and retirement status for all 30 archived files.
- **Strictly offline verification**: `governance.py` and `test_governance.py` validate archive integrity with outbound network sockets disabled—failing immediately on any active workflow, duplicate entry, or digest mismatch.

## Verify Offline

```sh
python3 -B -m unittest -v
```

Keep both archive directories strictly outside active workflow folders. Any intentional change requires an explicit review and matching catalog update.

## Inspect Historical Metadata in BlackDagger

BlackDagger v3 reads sanitized local run metadata from `sources.json` (the governance catalog never triggers remote sync). See the [GitHub Infra module guide](../blackdagger/docs/source/components/github-infra.rst), [evidence comparison & review](../blackdagger/docs/source/components/review.rst), and [verified build matrix](../blackdagger/docs/source/components/build-matrix.rst).
