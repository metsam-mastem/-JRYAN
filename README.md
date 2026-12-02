# JARYAN Knowledge & Engineering Repository

**Product direction:** JARYAN V8 — Universal Workbench  
**Repository role:** Curated, provenance-aware knowledge and engineering base. Runtime repository identity remains under reconciliation.

## Start here
- [Charter v0.4.0](docs/canonical/PROJECT_CHARTER_v0.4.0.md) — expanded knowledge-engine and portfolio governance baseline
- [Charter v0.3.0](docs/canonical/PROJECT_CHARTER_v0.3.0.md) — prior review baseline — complete governance baseline; owner ratification pending
- [Charter v0.2.0](docs/canonical/PROJECT_CHARTER_v0.2.0.md) — prior consolidated version — expanded project mandate and governance baseline
- [Charter v0.1.0](docs/canonical/PROJECT_CHARTER.md) — initial draft retained for lineage
- [Knowledge Base Guide](docs/knowledge-base/README.md)
- [Knowledge Forest](docs/knowledge-base/KNOWLEDGE_FOREST.md)
- [Knowledge Tree](docs/knowledge-base/KNOWLEDGE_TREE.md)
- [Knowledge Graph](docs/knowledge-base/KNOWLEDGE_GRAPH.md)
- [Ontology](docs/knowledge-base/ONTOLOGY.json)
- [Graph Seed](docs/knowledge-base/GRAPH_SEED.json)
- [Semantic and Vector Retrieval Architecture](docs/knowledge-base/SEMANTIC_RETRIEVAL_AND_VECTOR_INDEX.md)
- [Document Unit Standard](docs/knowledge-base/DOCUMENT_UNIT_AND_METADATA_STANDARD.md)
- [Architecture](docs/architecture/REFERENCE_ARCHITECTURE.md)
- [Capability & Execution Loop](docs/architecture/CAPABILITY_EXECUTION_LOOP.md)
- [Operating Principles](docs/canonical/OPERATING_PRINCIPLES.md)
- [Project Passports](docs/projects/PROJECT_PASSPORTS.md) — includes DØP, Commander, Independence Core and Enterprise Fusion
- [Portfolio Map](docs/projects/PROJECT_PORTFOLIO_MAP.md)
- [Source Register](docs/evidence/SOURCE_REGISTER.md)
- [Source Reconciliation](docs/evidence/SOURCE_RECONCILIATION.md)
- [Recovery Batch 02 — 2026-12-03](docs/evidence/RECOVERY_BATCH_2026-12-03-02.md)
- [Recovery Batch 03 — 2026-12-03](docs/evidence/RECOVERY_BATCH_2026-12-03-03.md)
- [Ingestion Coverage](docs/evidence/INGESTION_COVERAGE.md)
- [Knowledge Completion Roadmap](docs/roadmap/KNOWLEDGE_COMPLETION_ROADMAP.md)
- [Release and Archive Standard](docs/operations/RELEASE_AND_ARCHIVE_PACKAGING_STANDARD.md)

## Contracts and validation
- JSON Schemas: `schemas/`
- Ontology and graph seed: `docs/knowledge-base/`
- Templates: `templates/`
- Validator: `scripts/validate_knowledge.py`
- Tests: `tests/`
- CI workflow: `.github/workflows/validate-knowledge.yml`

## Evidence discipline
Historical reports are not automatically current evidence. Every implementation claim must be tied to a source, test, artifact, or deployment record. Use PASS / FAIL / NOT RUN / BLOCKED / PARTIAL. The current validator checks JSON syntax and basic structural contracts; it is not a full JSON Schema validator or a deployed graph/vector engine.

## Scope and privacy
The repository is public. Do not commit credentials, private keys, tokens, passwords, private correspondence, sensitive personal data or unrelated project secrets. The knowledge base is curated, not a raw dump of all private chats. Independent projects retain separate identities unless an explicit integration decision is recorded.

## Current limitations
The ingestion is expanded but not exhaustive. Prototype source archives and several historical artifacts remain to be inspected and reconciled. The repository branch is a documentation/knowledge baseline; do not treat it as the canonical runtime codebase until repository lineage is confirmed.
