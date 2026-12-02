# Knowledge Completion Roadmap
**ID:** JRY-ROADMAP-KB-001 · **Version:** 0.1.0

## Workstreams
| Workstream | Deliverable | Gate |
|---|---|---|
| Charter | Charter v0.2.0 and owner ratification | Scope and authority reviewed |
| Forest/tree | Domain forest, taxonomy and stable IDs | No duplicate roots or parent cycles |
| Graph | Typed graph nodes/edges and provenance | No dangling nodes; relations validated |
| Vector | Chunk/index contract and evaluation set | Index rebuildable; retrieval metrics measured |
| Source ingestion | Full artifact inventory and deduplication | Coverage manifest reconciled |
| Project artifacts | Recover first-version source and named prototypes | File hashes, licenses and tests recorded |
| Quality | Schemas, validators, CI and cross-link checks | CI PASS on latest head |
| Packaging | ZIP bundle, manifest and checksums | Archive integrity and coverage PASS |

## Priority order
P0: ratify project identity/boundaries; complete source inventory; preserve the first-version bundle.  
P1: inspect and ingest source artifacts; strengthen schema and graph validation; establish a golden retrieval query set.  
P2: deploy local lexical/vector index only after corpus and privacy rules are stable.  
P3: publish reproducible archive and release notes.

## Exit criteria
- All discovered JARYAN-related sources are classified as included, excluded, duplicate, blocked or pending.
- Every included file has provenance and checksum.
- Project passports are complete enough to prevent accidental merges.
- Charter and ADRs have owner decisions.
- Graph validates and every canonical node links to at least one source or decision.
- Retrieval tests report measured metrics; no invented performance claims.
- CI passes on the exact release commit.
- ZIP opens, checksums pass, and manifest coverage reconciles.
