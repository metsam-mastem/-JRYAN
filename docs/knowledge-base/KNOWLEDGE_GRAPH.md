# JARYAN Knowledge Graph
**ID:** JRY-KB-GRAPH-001 · **Version:** 0.3.0 · **Status:** Graph contract and seed model

## Graph model
A directed, typed, provenance-aware multigraph. Nodes represent durable knowledge objects; edges represent explicit relationships. The graph supplements the tree: one primary parent per node, many semantic edges.

## Node contract
`id`, `type`, `title`, `project_id`, `status`, `version`, `source_refs[]`, `confidence`, `sensitivity`, `created_at`, `updated_at`, `content_uri`, `content_hash`, `tags[]`.

## Edge contract
`edge_id`, `from`, `relation`, `to`, `directionality`, `valid_from`, `valid_to`, `source_refs[]`, `confidence`, `asserted_by`, `status`.

## Controlled relations
- `PART_OF`, `CHILD_OF`: structural containment.
- `IMPLEMENTS`, `REALIZES`: requirement-to-capability/component.
- `DEPENDS_ON`, `BLOCKED_BY`: dependency and blocker.
- `USES`, `CALLS`, `PROVIDES`: interface and capability relations.
- `EVIDENCED_BY`, `DERIVED_FROM`, `ASSERTED_IN`: provenance.
- `CONTRADICTS`, `SUPERSEDES`, `ALIAS_OF`, `RELATED_TO`: knowledge lifecycle.
- `INTEGRATES_WITH`: approved integration only; proposal is not an active edge.
- `VALIDATED_BY`, `TESTS`, `PRODUCES`: verification and output.

## Seed graph (conceptual)
```mermaid
graph TD
  CH[Project Charter] -->|governs| WB[JARYAN Workbench]
  AIR[AIR Experience] -->|presents| WB
  BK[BANKE Knowledge Infrastructure] -->|indexes and retrieves| WB
  DNA[JARYAN Design DNA] -->|shapes| WB
  HCE[HCE Quality Standard] -->|gates| CAP[Capability Execution Loop]
  CAP -->|operates on| WU[Work Unit]
  WU -->|produces| EV[Evidence Record]
  EV -->|supports| REL[Release / Handoff]
  SAEQE[SAEQE Independent Project] -.->|no integration approved| WB
```

## Graph integrity
Reject dangling endpoints, unknown relation types, unproven integration edges, self-loops where disallowed, and cycles in acyclic relation classes. Contradictions must be represented, not silently overwritten. A graph edge is a claim and therefore requires provenance and confidence.

## Query patterns
- What implements requirement X?
- Which evidence supports capability Y?
- What is blocked by decision Z?
- Which artifacts are affected by schema version change?
- What has superseded this document?
- Which project roots depend on a shared adapter?


## Current seed coverage
The accompanying `GRAPH_SEED.json` now includes the initial V8 direction, AIR/BANKE layers, HCE, Work Unit, Evidence Ledger, and the recovered DØP, Multi-App Commander, Independence Core, Enterprise Fusion and Experience Kit project identities.

These relationships are intentionally conservative:
- DØP is related to the JARYAN experience ecosystem; its Experience Kit interface remains a proposal, not a live integration.
- Multi-App Commander is related to V8 as a separately packaged vertical slice; integration is not approved.
- Independence Core is a runtime candidate related to V8; it is not declared canonical.
- Enterprise Fusion is a JARYAN-family platform prototype; no code merge is asserted.
- Experience Kit remains an independent project root.

## Graph integrity rules
1. Every edge must use relation vocabulary from `ONTOLOGY.json`.
2. Every semantic edge must cite one or more source references.
3. `INTEGRATES_WITH` requires an approved decision record; use `RELATED_TO` for unapproved adjacency.
4. A project can be in the same family without being the same deployable or repository.
5. Node status and evidence class are different dimensions. A partial prototype can have verified source-level tests while remaining non-production.
6. The JSON seed is a graph interchange seed, not a deployed graph database.


## Recovery Batch 03 graph coverage
The seed now includes Memory Forge (candidate MCE), Skill OS, Multiplatform Tools Atlas, SxC as an independent research root, HCE Master Package 2.1.0, Experience Kit and two partial pilot artifacts.

The graph uses conservative RELATED_TO edges for adjacency. No INTEGRATES_WITH edge has been approved. The SxC and Experience Kit nodes remain distinct project roots. Their proximity in the JARYAN ecosystem is not permission to merge repositories or release lifecycles.

## Graph validation snapshot
The 0.3.0 seed contains 21 nodes and 18 edges. Validation must check:
- unique node IDs;
- every edge endpoint exists;
- every relation is declared in ONTOLOGY.json;
- every semantic edge has source_refs;
- statuses belong to the controlled status vocabulary;
- integration edges require a separate approved ADR.
