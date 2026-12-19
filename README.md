# BlackDagger GitHub Infra · Historical Governance Archive

This repository preserves and verifies **30 retired workflow definitions** across two passive, non-executable trees (`archive/jobs` and `github-yamls`) for **BlackDagger v3**. All 15 previously active `.github/workflows/*.yaml` jobs have been retired to prevent unreviewed remote execution. No live GitHub tokens, external accounts, or active remote runners are required.

## What's New in v3

- **Active remote jobs retired**: Moved all 15 legacy active workflow definitions out of `.github/workflows/` into `archive/jobs/`.
- **Tamper-evident passive catalog**: [catalog.json](catalog.json) tracks exact paths, SHA-256 digests, and retirement status for all 30 archived definitions.
- **Offline governance checks**: `governance.py` and `test_governance.py` verify archive integrity locally with outbound network sockets disabled, rejecting active definitions, duplicate entries, or altered digests.

## Verify the archive

Run the offline governance suite from this directory:

```sh
python3 -B -m unittest -v
```

Any changed digest or newly added active workflow causes verification to fail until reviewed against its approved source. Keep both archive trees strictly outside active workflow directories.

## Read historical metadata in BlackDagger

In the shared workspace, follow the [Sources metadata example](../blackdagger/docs/source/components/github-infra.rst). The local BlackDagger management UI reads sanitized local metadata from `sources.json` (the archive catalog serves governance only and never triggers remote sync). Compare artifact and delivery status against original local observations; missing observations appear as `unknown`.

See [evidence and human review](../blackdagger/docs/source/components/review.rst) for offline report comparison and [platform coverage](../blackdagger/docs/source/components/build-matrix.rst) for verified build digests.
