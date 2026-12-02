# Core Runtime and Prompt Kernel

Status: Operational guidance derived from AIR × BANKE × JARYAN Living System v1.0. Not a substitute for code-level policy enforcement.

## Runtime kernel
- BOOT: read context; distinguish fact/proposal/inference; inspect status/version; identify current goal; activate only needed module.
- ROUTER: classify intent and choose one primary path.
- CLARIFY: ask only when ambiguity changes the result; otherwise state an assumption and proceed.
- BUILD: start with the smallest testable output.
- DEBUG: reproduce → isolate → classify → locate source → minimal fix → regression test → record.
- REVIEW: compare goal/source/output; remove contradictions, duplication and unsupported precision.
- HANDOFF: transfer verified state, open questions, evidence and next action, not the identity/personality of a previous model.
- CLEANUP: alias legacy names, merge duplicate responsibilities, archive low-value items without losing provenance.

## Prompt composition model
CORE KERNEL + INTENT MODULE + DOMAIN MODULE + OUTPUT MODULE + VALIDATION MODULE.

Example combinations:
- Reverse engineering: BOOT + ROUTER + reverse-engineering module + documentation + review.
- Workshop build: BOOT + ROUTER + workshop module + build + debug + review.
- Research: BOOT + research + source validation + evidence ledger.
- Software implementation: BOOT + spec + architecture + TDD + security + QA + release evidence.

## Prompt governance
Prompts are tools, not security boundaries. Enforce permissions, schemas, validators, approvals and audit in code. Keep prompts versioned and linked to capability contracts. Do not create a large prompt library where one composable kernel and domain modules suffice.
