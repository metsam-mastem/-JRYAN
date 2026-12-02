# JARYAN Knowledge Tree
**ID:** JRY-KB-TREE-001 · **Version:** 0.1.0 · **Status:** Proposed taxonomy

## Root
`JRY` — JARYAN knowledge and engineering system.

## Level 1–4 taxonomy
| L1 domain | L2 branch | L3 concept | L4 canonical object |
|---|---|---|---|
| Governance | Identity | Mission / scope / authority | Charter, policy, ADR |
| Product | Workbench | Workspace / project / Work Unit | Product spec, workflow contract |
| Experience | AIR | Interaction / context / accessibility | UX spec, interaction contract |
| Knowledge | BANKE | Capture / taxonomy / graph / retrieval | Ontology, node, edge, index manifest |
| Design | Design DNA | Form / rhythm / proportion / material | Design principle, evaluation rubric |
| Architecture | Runtime | Modules / ports / adapters / storage | C4 views, API/schema contract |
| Capabilities | Execution | Tool / agent / human action | Capability manifest, action trace |
| Quality | HCE | Test / evaluate / deviation / retest | SAT case, evidence record |
| Operations | Continuity | Handoff / backup / recovery | Runbook, handoff package |
| Projects | Portfolio | Product stream / prototype / release | Project DNA, project passport |
| Evidence | Provenance | Source / claim / observation | Source record, claim record |
| Delivery | Release | Build / package / sign / publish | Release manifest, checksum list |

## Canonical node types
`principle`, `requirement`, `decision`, `capability`, `component`, `interface`, `workflow`, `work_unit`, `project`, `artifact`, `source`, `claim`, `test_case`, `evidence`, `risk`, `release`, `glossary_term`.

## Naming and identity
Use immutable IDs such as `JRY-REQ-0001`, `JRY-CAP-0001`, `JRY-ADR-0001`. Titles may change; IDs do not. Retired nodes remain addressable and point to their successor. Do not encode mutable status or version into IDs.

## Tree validation
- Every non-root node has exactly one primary parent.
- No cycles in parent hierarchy.
- Every referenced parent exists.
- Cross-tree relations belong in the graph.
- A node cannot be both canonical and superseded.
- Duplicate concepts must be resolved by merge decision or explicit distinction.
