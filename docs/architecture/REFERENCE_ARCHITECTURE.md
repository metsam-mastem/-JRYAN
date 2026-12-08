# JARYAN Reference Architecture

**Status:** Target architecture proposal consolidated from prior JARYAN design work. Not a description of a fully implemented system.

## Logical planes
1. **Experience plane:** Android-first AIR/workbench, web portal, command center, optional desktop shell.
2. **Intent plane:** capture, normalization, ambiguity detection, requirements, JARYAN IR.
3. **Control plane:** workflow state machine, planner, scheduler, policy decision, approval, registries.
4. **Capability plane:** capability contracts, skills, tools, agent profiles, provider adapters.
5. **Execution plane:** local runtime, Android actions, desktop/self-hosted workers, explicitly authorized remote workers.
6. **Knowledge plane:** BANKE source registry, versioned standards, retrieval, provenance, decision memory.
7. **Evidence plane:** append-only execution records, test results, claims, uncertainty, artifacts, hashes.
8. **Data plane:** SQLite for local/edge; server database only when explicitly selected; object storage adapter for large artifacts.
9. **Portability plane:** import/export capsules, manifests, schema versions, checksums, migrations.
10. **Governance plane:** identity, scopes, approval, audit, retention, recovery, release controls.

## Preferred topology
A modular monolith with explicit contracts and replaceable adapters, plus isolated edge/worker processes where trust or runtime boundaries require them. Microservices are not the default.

## Execution flow
`Intent → Clarify → Spec → Plan/DAG → Capability negotiation → Policy/approval → Execute → Test → Verify → Evidence → Report → Learn`

## Capability contract
A capability should declare:
- stable ID and version,
- purpose and supported operations,
- input/output schemas,
- permissions and risk level,
- runtime requirements,
- provider/adapter compatibility,
- timeout and resource limits,
- error taxonomy,
- verification procedure,
- provenance and license/source metadata,
- tests and release evidence.

## Runtime principles
- Local deterministic fallback before local AI, then self-hosted, then external provider, then human fallback as applicable.
- No silent cloud fallback.
- Idempotent operations where possible.
- Retries must be bounded and safe.
- Persist checkpoints and action results.
- Isolate workers and avoid implicit secret inheritance.
- Use explicit cancellation, timeout, and recovery semantics.

## Open architecture decisions
Backend language/runtime, exact Android persistence and sync design, identity provider, event transport, search/index technology, and worker isolation implementation require ADRs and measured prototypes. Do not infer these as settled.
