# Document Unit and Metadata Standard
**ID:** JRY-KB-DOC-001 · **Version:** 0.1.0

## Canonical document unit
Each independently citable knowledge item receives a stable `document_id`. Files may contain multiple document units; one document may also have multiple representations (original, normalized text, summary, chunks).

## Required front matter
```yaml
document_id: JRY-DOC-0001
title: Example title
document_type: specification
project_id: JRY-PROJ-001
status: PROPOSED
version: 0.1.0
language: en
source_refs: []
evidence_class: PROPOSED
sensitivity: PUBLIC
created_at: 2026-12-03
updated_at: 2026-12-03
owner_role: project_owner
tags: []
supersedes: []
```

## Document lifecycle
`DISCOVERED → TRIAGED → INGESTED → NORMALIZED → LINKED → REVIEWED → CANONICAL`
Alternative terminal states: REJECTED, DUPLICATE, SUPERSEDED, WITHHELD.

## Provenance rules
- Preserve original filename, source location, source date and checksum when available.
- Distinguish direct source content from generated summary and editorial synthesis.
- Every factual claim that changes architecture, status or release readiness needs a source or explicit owner decision.
- When sources conflict, preserve both claims and create a reconciliation record.
- Summaries never replace the original when the original is available and permitted.

## Chunk identity
Use `chunk_id = document_id + heading_anchor + ordinal`; retain source line/page ranges and content hash. Chunk IDs may be regenerated only when chunking version changes; maintain mapping from previous index revision.
