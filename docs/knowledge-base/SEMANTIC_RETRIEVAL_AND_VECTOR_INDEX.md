# Semantic Retrieval and Vector Index Architecture
**ID:** JRY-KB-VECTOR-001 · **Version:** 0.2.0 · **Status:** Design specification; vector store not yet deployed

## Objective
Make the knowledge forest searchable through lexical, semantic and graph-based retrieval while preserving citations, source boundaries and access policy.

## Indexing pipeline
1. Discover source and capture immutable source metadata.
2. Parse into canonical document representation; preserve original bytes separately.
3. Segment into semantic chunks (heading-aware, table-aware, code-aware).
4. Attach chunk metadata: document ID, project ID, source URI, version, heading path, page/line range, content hash, language, sensitivity, evidence class and timestamps.
5. Generate embeddings using a replaceable embedding adapter.
6. Store vectors in a pluggable index; keep canonical text and metadata in portable files/database.
7. Build lexical index and graph edges independently.
8. Retrieve candidates using lexical + vector + graph expansion.
9. Rerank against intent, freshness, source authority, project boundary and evidence class.
10. Return answer with chunk-level citations and uncertainty.

## Chunking policy
- Prefer heading and semantic boundaries over fixed token windows.
- Keep tables with headers; keep code blocks intact when possible.
- Target 300–800 tokens as a starting range, with 10–15% overlap only where context continuity requires it. These are tuning defaults, not acceptance thresholds.
- Never combine different project roots in one chunk.
- Keep source text, normalized text and generated summaries distinct.
- Store page/line offsets and content hashes for traceability.

## Retrieval modes
- Lexical: exact identifiers, filenames, error strings and API names.
- Dense: conceptual similarity and paraphrase.
- Graph: dependencies, supersession, implementation and evidence paths.
- Hybrid: reciprocal-rank fusion or weighted rank fusion, followed by reranking.
- Filter first by access and project scope; retrieval must not bypass permissions.

## Embedding metadata
`embedding_model_id`, `embedding_model_version`, `dimensions`, `normalization`, `distance_metric`, `chunker_version`, `index_version`, `source_hash`, `created_at`.
Do not assume embeddings from different models or dimensions are comparable. Re-embed when model, chunker or normalization changes.

## Quality evaluation
Create a golden query set with expected source IDs and relevant passages. Measure Recall@k, MRR/nDCG, citation coverage, unsupported-claim rate, stale-result rate, cross-project contamination and latency. Define thresholds only after baseline measurement.

## Privacy and portability
- Local index is the default target.
- Cloud embeddings require explicit user approval and a documented data-classification check.
- Never embed credentials, secrets or restricted personal data.
- Vector index is a derived cache, not the source of truth; it must be rebuildable from canonical sources.
- Provide export of metadata and source chunks in open JSONL format.

## Current implementation status
NOT RUN / NOT DEPLOYED. This document defines a design; it does not claim embeddings, vector database, semantic search API or retrieval benchmarks have been implemented.


## Memory Compiler Engine (MCE) alignment
Recovery Batch 03 surfaced a Memory Forge specification with this deterministic sequence:
`Register source → Fingerprint/classify → Stream/extract → Normalize → Create knowledge records → Attach provenance → Label certainty → Validate → Compile packs → Emit research gaps`.

The knowledge architecture adopts the following compatible certainty vocabulary:
- `observed`: directly present in the source or directly measured.
- `extracted`: parser-derived representation with a source locator.
- `inferred`: model/rule-derived interpretation; never silently promoted to observed.
- `unknown`: parser failure, unsupported format, missing source, or unresolved ambiguity.

Recommended canonical memory record fields:
`id`, `kind`, `title`, `content`, `source_id`, `certainty`, `evidence[]`, `tags[]`, `processing_version`, `created_at`, `sensitivity`.

MCE is a candidate ingestion contract, not an accepted production engine. The recovered Android skeleton's file-picker button does not launch its ACTION_OPEN_DOCUMENT intent. Parser coverage, local persistence, schema migration, resource limits and Android build remain open gates.

## Vector index operational gate
Before a vector adapter is enabled, it must prove:
1. source and chunk hash stability across repeated ingestion;
2. deterministic chunk IDs and duplicate handling;
3. model/version/dimension compatibility checks;
4. permission and project-root filtering before nearest-neighbor search;
5. re-index/rebuild from canonical sources after cache loss;
6. golden-set retrieval evaluation with source-level citations;
7. explicit handling of empty, malformed and unsupported input;
8. no cloud embedding transmission without explicit approval.

Until these tests pass, semantic retrieval remains a design target. JSON graph seeds, MCE schemas and embedding metadata do not constitute a running graph or vector service.
