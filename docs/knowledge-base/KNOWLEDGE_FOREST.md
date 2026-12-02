# JARYAN Knowledge Forest
**ID:** JRY-KB-FOREST-001 · **Version:** 0.2.0 · **Status:** Proposed canonical information architecture

## Purpose
The forest is the top-level partition of knowledge. Each tree is an independently governed domain; shared concepts are linked through graph edges rather than copied or merged.

## Forest map
```
JARYAN KNOWLEDGE FOREST
├── 00_GOVERNANCE
│   ├── Charter, principles, policies, ADRs, roadmap
│   └── Authority, risk, privacy, release rules
├── 01_PRODUCT_IDENTITY
│   ├── JARYAN Workbench
│   ├── AIR experience layer
│   ├── BANKE knowledge/work infrastructure
│   └── JARYAN Design DNA
├── 02_ARCHITECTURE
│   ├── System context, containers, components, contracts
│   ├── Local-first, sync, security, storage
│   └── Device/deployment profiles
├── 03_CAPABILITIES
│   ├── Capture, understand, select, decide
│   ├── Execute, test, verify, learn, reuse
│   └── Tool, agent and provider adapters
├── 04_KNOWLEDGE_SYSTEM
│   ├── Taxonomy, ontology, tree, graph
│   ├── Document units, metadata, provenance
│   └── lexical / semantic / graph retrieval
├── 05_ENGINEERING_QUALITY
│   ├── HCE, SAT, test strategy, CI gates
│   ├── threat model, quality and release evidence
│   └── defect and deviation management
├── 06_PROJECTS
│   ├── JARYAN V8 / Universal Workbench
│   ├── JARYAN ZERO and named capability prototypes
│   └── independent projects as linked, separate roots
├── 07_OPERATIONS
│   ├── Work Unit, handoff, continuity
│   ├── runbooks, maintenance, recovery
│   └── cost, prioritization and decision systems
├── 08_ARTIFACTS
│   ├── source, schemas, templates, builds, packages
│   └── checksums, SBOM, release manifests
└── 09_RESEARCH_AND_REFERENCES
    ├── open-source precedents and comparative findings
    └── external standards, licenses, experiments
```

## Boundary rules
1. A source document belongs to one primary tree and may be linked from many nodes.
2. A project with independent ownership, release lifecycle or user value receives its own project root.
3. Shared capabilities are referenced by stable IDs; do not duplicate normative specifications.
4. Historical and unverified materials live under history/evidence, not canonical policy.
5. Secrets, private account recovery data and unrelated personal data never enter the public forest.
6. Tree placement is editorial organization; graph relationships express meaning and dependencies.

## Required metadata
Every canonical node must have: `id`, `title`, `node_type`, `parent_id`, `project_id`, `status`, `version`, `source_refs`, `updated_at`, `owner_role`, `tags`, `sensitivity`.


## Additional branches from Recovery Batch 03
The existing forest categories now contain these distinct project/artifact identities:
- **03_CAPABILITIES:** Skill OS v1.0 (portable skill registry/router) and Multi-App Commander (separate orchestration vertical slice).
- **04_KNOWLEDGE_SYSTEM:** Memory Forge (candidate MCE ingestion/compiler), HCE metadata/quality starters, and the graph/ontology/semantic retrieval contracts.
- **06_PROJECTS:** DØP, Experience Kit, Capture Workbench, Character Studio, Enterprise Fusion, Independence Core and Multiplatform Tools Atlas each retain distinct passports and acceptance states.
- **09_RESEARCH_AND_REFERENCES:** SxC semantic carrier research remains an independent research root; Multiplatform Tools Atlas is a curated discovery dataset, not a live runtime registry.
- **08_ARTIFACTS:** partial DATA_INFRA and KNOWLEDGE_LANGUAGE pilot bundles remain pilot assets only.

No new project is promoted to canonical runtime by being placed in this forest. Tree placement is classification, not integration authority.
