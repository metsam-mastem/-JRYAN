# JARYAN Project Charter
**Document ID:** JRY-CHARTER-001  
**Version:** 0.4.0  
**Effective date:** 2026-12-03  
**Status:** Structurally complete governance baseline; owner ratification pending; not a claim of product implementation  
**Supersedes:** 0.1.0 as the expanded charter draft; prior version retained for history

## 1. Identity and mandate
**Product direction:** JARYAN V8 — Universal Workbench.  
JARYAN is a human-directed, local-first, provider-neutral workbench that turns intent, knowledge and resources into bounded work, verified outcomes, reusable capabilities and portable handoffs.

JARYAN is both a product direction and a design/engineering system. These meanings must be represented separately in project records: the product is the workbench; JARYAN Design DNA is the principles and language used to shape it.

## 2. Mission and outcome
Enable one person or a small team to capture work, understand it, select a meaningful next action, execute through suitable tools or agents, verify the result, preserve evidence and reuse the learning—without repeatedly reconstructing context or becoming locked to one provider.

**Primary outcome:** a selected Work Unit reaches an observable, accepted result with an inspectable evidence trail and a reusable handoff.

## 3. Product thesis
JARYAN is a control plane and workbench for human-directed engineering, creative production, research and operations. It coordinates projects, knowledge, capabilities, tools, agents, devices, evidence and delivery. It is not an unlimited autonomous agent, a generic chat wrapper, or a dashboard collection.

## 4. Core operating loop
`Capture → Understand → Select → Commit → Specify → Authorize → Execute → Test → Verify → Record Evidence → Learn → Reuse / Deliver`

A Work Unit is the smallest bounded unit of work with one observable outcome, constraints, an owner, acceptance criteria, evidence plan and stop condition.

## 5. Scope
### In scope
- Project and Work Unit continuity; decision, risk, evidence and handoff ledgers.
- Knowledge capture, classification, document identity, source lineage, search, graph navigation and retrieval.
- Capability registry and provider/model/tool adapters.
- Local-first workspace, offline-capable core and optional explicitly authorized synchronization.
- Human-in-the-loop agent execution with permissions, checkpoints, audit and rollback boundaries.
- Android-first access and low-resource operating modes, subject to release evidence.
- Portable import/export, backup/restore and reproducible packaging.
- Design, reverse-engineering and workshop workflows when represented as bounded capabilities.

### Explicitly out of scope unless separately approved
- Unlimited autonomous authority or silent consequential actions.
- Mandatory dependence on a single model, cloud provider, repository host or mobile vendor.
- Premature microservices, Kubernetes, multi-tenant SaaS or distributed agents without measured need.
- Merging independent products or repositories because they share vocabulary.
- Treating conversation summaries, plans or generated code as proof of execution or release.
- Publishing private source material, personal data, credentials or account recovery information in a public repository.

## 6. Architecture principles
1. Local-first; cloud is optional and user-authorized.
2. Provider-neutral capability contracts; replaceable adapters.
3. Modular monolith before distributed services.
4. Evidence-first and provenance-preserving.
5. Human authority, least privilege and explicit approvals.
6. Portable open formats and reversible operations.
7. Minimum complexity, maximum capability.
8. Security, privacy, backup and recovery are design requirements.
9. Vertical slices over broad feature inventories.
10. Learnings become canonical only after source review and validation.

## 7. Conceptual boundaries
- **JARYAN Workbench:** product and runtime direction.
- **BANKE:** knowledge/work/memory infrastructure concept—capture, classify, link, index, retrieve, provenance and continuity.
- **AIR:** interaction and experience layer—context presentation, user controls, guidance and handoff.
- **JARYAN Design DNA:** design language and evaluation principles.
These are responsibility boundaries, not a requirement for four separately deployed products.
- **HCE:** engineering quality and evidence standard applied across work.
- **Capability & Execution Loop:** core operating capability, not a separate product.
- **SAEQE:** independent product stream; no integration without a recorded owner decision and ADR.
- Other named projects remain separate unless their own charter explicitly records an approved integration.

## 8. Users, authority and operating model
The user owns priorities, commitments, risk acceptance and consequential approvals. Agents may analyze, propose and execute only within declared capability permissions. Each action must identify its target, scope, expected side effects, reversibility and evidence. Destructive, external-publication, financial, account, permission and production actions require explicit approval unless a separately approved policy grants narrowly scoped authority.

## 9. Quality and acceptance
Use status labels consistently: PASS, FAIL, NOT RUN, BLOCKED, PARTIAL. A claim of completion requires:
- a defined requirement and acceptance criterion,
- a named artifact or observable outcome,
- a reproducible check or direct inspection,
- recorded result and provenance,
- disclosed limitations and unresolved risks.

Build success does not prove runtime correctness, security, performance, compatibility or release readiness. Historical results remain historical until rerun against the relevant revision.

## 10. Success measures
The first success measure is completion quality of real Work Units, not feature count. Track:
- selection-to-delivery completion rate,
- cycle time and estimate error,
- first-pass acceptance and rework rate,
- percentage of completion claims with inspectable evidence,
- context-reconstruction time,
- successful backup/restore rate,
- offline task completion for declared offline workflows,
- provider substitution effort,
- cost per accepted outcome.

No target values are approved yet; baseline them before setting numeric thresholds.

## 11. Governance and change control
Maintain canonical decisions in ADRs. Record owner, date, scope, rationale, alternatives, consequences and supersession. Never silently rewrite historical decisions. Version schemas and manifests. Breaking changes require migration notes and compatibility checks. Keep project identity, evidence class and publication classification explicit.

## 12. Delivery strategy
Prove one vertical slice end-to-end before expanding the architecture:
1. capture one real request as a Work Unit;
2. define acceptance and evidence;
3. execute using existing tools;
4. verify outcome;
5. package the result and handoff;
6. measure friction and improve the smallest failing point.

Only then expand the capability surface. The first release is not complete until installation, backup/restore, security boundaries, supported-device QA and release artifacts are evidenced.

## 13. Risks and controls
| Risk | Control |
|---|---|
| Scope expansion and unfinished delivery | One active commitment, bounded Work Units, stop conditions |
| False completion claims | Evidence ledger and HCE gates |
| Vendor lock-in | Adapter contracts and portable export |
| Knowledge duplication/conflict | Canonical IDs, source register, supersession links |
| Privacy leakage | Public-repo classification and secret scanning |
| Fragile sync or data loss | Local source of truth, backup/restore drills, conflict policy |
| Over-engineering | Vertical-slice gate and complexity budget |
| Project conflation | Portfolio registry and ADR-controlled integration |

## 14. Definition of Done for the charter
This charter is structurally complete as a governance baseline. Owner ratification remains a separate decision. Product implementation, numeric SLOs, security review and release qualification are not implied by charter publication.

## 15. Authority and references
This document consolidates the JARYAN V8 direction, AIR/BANKE/JARYAN model, HCE principles, Work Unit protocol and prior handbook. Source lineage is tracked in `docs/evidence/SOURCE_REGISTER.md` and `docs/evidence/SOURCE_RECONCILIATION.md`.


## 16. Portfolio identity and integration authority
The JARYAN family contains multiple independently versioned products, prototypes and modules. A shared prefix, design language, or historical handoff does not establish that they are one application or one deployable.

The current evidence register distinguishes:
- **JARYAN V8 Universal Workbench:** canonical product direction; the canonical runtime repository is not yet established.
- **JARYAN ZERO, 3D Workbench, Capture Workbench, Character Studio and DØP:** recovered prototype/capability branches with separate acceptance states.
- **Multi-App Commander:** separately packaged V8 vertical slice; integration is a candidate, not an approved merge.
- **Independence Core:** provider-neutral runtime candidate; not promoted to canonical runtime.
- **Enterprise Fusion:** organization/workflow platform prototype in the JARYAN family; not merged into V8.
- **Experience Kit:** separate product root; DØP's adapter is only a proposed contract.
- **SAEQE and MESHFORGE:** independent roots; no integration edge is approved.

The machine-readable portfolio passports and graph seed are the current indexes. Their edges must remain `RELATED_TO` until a signed/recorded owner decision and ADR approve a specific interface and scope.

## 17. Repository and artifact authority
The public repository `metsam-mastem/-JRYAN` is currently the curated knowledge and engineering documentation repository. It must not be described as the canonical runtime source until source lineage, ownership and current code are reconciled. The historical local Git snapshot, Canonical Repository Staging ZIP, Master Integration Bundle and 0.1.0 Workbench source are evidence artifacts, not interchangeable repositories.

An artifact becomes authoritative only when its project passport records:
1. stable project/module ID and accountable owner;
2. exact repository URL and immutable commit/tag or archive SHA-256;
3. version, license and dependency inventory;
4. acceptance criteria and reproducible test evidence;
5. explicit supersession decision for any prior canonical artifact.

## 18. Charter ratification record
This document is complete as a proposed governance baseline. The following owner decisions remain open and must not be silently inferred:
- approve or amend the product mandate and primary outcome;
- confirm the owner/decision authority and any delegated execution limits;
- confirm the product portfolio boundaries and which prototype, if any, becomes the runtime base;
- approve the first measurable operating targets after baseline measurement;
- approve public/private repository classification and publication scope.

Until these decisions are recorded, use this charter as the controlled working baseline, not as evidence of formal owner sign-off.

## 19. Change log
- **0.1.0:** initial charter draft.
- **0.2.0:** consolidated mandate, scope, architecture principles, quality gates and delivery strategy.
- **0.3.0:** clarified portfolio identity, repository authority, integration boundaries and explicit ratification record after Recovery Batch 02.


## 20. Knowledge and execution infrastructure candidates
Recovery Batch 03 identified additional assets that may inform future implementation, but none is automatically adopted as the production runtime:
- **Memory Forge / MCE:** candidate ingestion, normalization, provenance and memory-pack compiler. The recovered Android file-picker action is incomplete; implementation and build gates remain open.
- **Skill OS:** portable skills, routing, templates and local validation. It may inform the capability/skill layer, but is not a model runtime or a complete JARYAN platform.
- **Multi-App Commander:** mission planning, tool registry, approvals and tamper-evident evidence slice. It requires contract reconciliation before integration.
- **HCE Master Package:** enforcement starter. Its heuristic scanner and manifest checker need project-specific hardening; the project CI and validators remain authoritative.
- **Multiplatform Tools Atlas:** curated software/tool discovery seed, not a continuously refreshed capability registry.
- **SxC:** independent semantic carrier research; no integration into the JARYAN core is approved.
- **Experience Kit:** independent capture/knowledge product. DØP's adapter is only a proposed contract; no live integration is established.

The owner may later choose to adopt, fork, replace or archive these assets. Each choice requires an ADR with exact source/version, scope, compatibility, security, cost and migration evidence.

## 21. Knowledge system acceptance boundary
A knowledge forest/tree/graph, ontology and vector-retrieval design are specifications and curated seed data until a running implementation passes:
1. source registration and immutable provenance;
2. deterministic extraction with unknown/unsupported formats explicitly retained;
3. schema validation and certainty labels;
4. lexical + semantic + graph retrieval evaluation on a fixed benchmark;
5. duplicate and contradiction handling with human review;
6. export/import and backup/restore;
7. privacy and access-control tests;
8. performance/resource measurements on the target device profile.

A vector index is not considered deployed because an embedding field or retrieval design exists. A graph database is not considered deployed because a JSON graph seed exists.

## 22. Change log
- **0.1.0:** initial charter draft.
- **0.2.0:** consolidated mandate, scope, architecture principles, quality gates and delivery strategy.
- **0.3.0:** clarified portfolio identity, repository authority, integration boundaries and owner ratification.
- **0.4.0:** added Memory Forge, Skill OS, HCE, Multiplatform Tools Atlas, SxC and Experience Kit governance boundaries; defined acceptance gates for an operational knowledge engine.
