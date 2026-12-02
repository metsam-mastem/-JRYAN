# JARYAN Project Charter

**Version:** 0.1.0  
**Status:** Consolidated charter draft — user review required  
**Identity:** JARYAN V8 — JARYAN Universal Workbench

## Mission
Build an independent, local-first, provider-neutral workbench that converts intent and knowledge into executable work, verified outcomes, reusable capabilities, and portable handoffs.

## Product thesis
JARYAN is a control plane and workbench for human-directed engineering and creative work. It connects projects, knowledge, capabilities, tools, agents, workers, devices, evidence, and delivery into coherent workflows.

## Core cycle
`Intent → Understand → Specify → Select → Commit → Plan → Authorize → Execute → Test → Verify → Evidence → Learn → Reuse / Deliver`

## Design principles
1. Local-first and offline-capable by design; cloud is optional and explicitly authorized.
2. Provider-neutral: capabilities belong to JARYAN; models and vendors are replaceable adapters.
3. Evidence-first: generated output, executed action, tested behavior, and released artifact are distinct states.
4. Human authority: agents propose and execute only within explicit policy and granted scope.
5. Modular monolith before microservices; split only when measurable operational boundaries justify it.
6. Portable data and artifacts; avoid unnecessary vendor lock-in.
7. Minimal complexity, maximum capability.
8. Security, privacy, provenance, reversibility, and recovery are architectural requirements.
9. Useful vertical slices over broad, unverified feature lists.
10. Learning is promoted to reusable knowledge only after review and validation.

## Non-goals
- A magical autonomous agent with unlimited authority.
- A dependency on one model, provider, agent framework, cloud vendor, or mobile platform.
- A collection of disconnected dashboards and duplicated databases.
- Treating conversation summaries as proof of implementation.
- Integrating independent projects without explicit architecture decision and migration plan.

## Product boundaries
- JARYAN V8 remains the canonical JARYAN product direction.
- BANKE is a knowledge, indexing, provenance, and continuity concept/layer.
- AIR is an interaction and experience layer.
- Capability & Execution Loop is a JARYAN capability, not a separate product.
- Hermes and external agent frameworks are optional orchestration adapters.
- SAEQE is a separate product stream; do not merge it into JARYAN without explicit authorization.

## Primary success measure
The system reliably converts a selected, bounded Work Unit into a verified outcome, preserves the evidence and decision trail, and reuses validated learning without requiring the user to reconstruct context manually.
