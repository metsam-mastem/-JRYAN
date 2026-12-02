# JARYAN Knowledge Graph
**ID:** JRY-KB-GRAPH-001 · **Version:** 0.1.0 · **Status:** Graph contract and seed model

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
