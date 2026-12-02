# JARYAN Knowledge & Engineering Repository

This repository is the curated, provenance-aware knowledge and engineering base initialized for JARYAN.

## Current direction
- Product identity: **JARYAN V8 — Universal Workbench**
- Repository: `metsam-mastem/-JRYAN`
- Initial ingestion branch: `ingest/jaryan-chat-memory-knowledge-0.1.0`
- This repository was empty at bootstrap; this branch adds the first curated knowledge base.

## Start here
- [Knowledge Base Guide](docs/knowledge-base/README.md)
- [Project Charter](docs/canonical/PROJECT_CHARTER.md)
- [Operating Principles](docs/canonical/OPERATING_PRINCIPLES.md)
- [Reference Architecture](docs/architecture/REFERENCE_ARCHITECTURE.md)
- [Capability & Execution Loop](docs/architecture/CAPABILITY_EXECUTION_LOOP.md)
- [Glossary](docs/concepts/GLOSSARY.md)
- [Project Portfolio Map](docs/projects/PROJECT_PORTFOLIO_MAP.md)
- [Source Register](docs/evidence/SOURCE_REGISTER.md)
- [Status and Verification Gaps](docs/evidence/STATUS_AND_GAPS.md)

## Contracts and validation
- JSON Schemas: `schemas/`
- Templates: `templates/`
- Validator: `scripts/validate_knowledge.py`
- Tests: `tests/`
- CI workflow: `.github/workflows/validate-knowledge.yml`

## Evidence discipline
Historical reports are not automatically current evidence. Every implementation claim must be tied to a source, test, artifact, or deployment record. Use PASS / FAIL / NOT RUN / BLOCKED / PARTIAL. The validator currently checks JSON syntax and basic schema structure; it is **not** a full JSON Schema validator.

## Privacy and scope
The repository is public. Do not commit credentials, private keys, tokens, passwords, private correspondence, sensitive personal data, or unrelated project secrets. The knowledge base is curated, not a raw dump of all private chats. Projects listed in the portfolio map retain separate identities unless an explicit integration decision is recorded.
