# JARYAN V8 — Historical Context and Status Ledger

Status: Consolidated from remembered project context and surfaced reports; individual claims require source/commit revalidation.

## Canonical direction
JARYAN V8 is the reset/canonical direction for JARYAN Universal Workbench. Older branches are not assumed active unless revalidated.

## Reported vertical slices and prototypes
- JARYAN ZERO v0.1: user reported UI stability on phone; Add Idea + Reload persistence; Create Project + Next action; search/filter; JSON export + restore. Treat as user-reported checkpoint until source build and device evidence are rechecked.
- JARYAN Project Command Center Vertical Slice 0.1.0: remembered context reports a responsive dashboard, text import, and extraction of DECISION: / REQUIREMENT:. AppDeploy deployment was reported; current deployment and source are not rechecked here.
- JARYAN V8 Master Integration Bundle 0.1.0: remembered context reports a ZIP that passed internal tests. Exact file, hashes, source commit, and test log must be recovered before relying on the claim.
- Commander 0.1.0: historical report described Python module, registry, planner, L0/L1/L2 controls, JSON/JSONL hash records, schemas and workflow; reported 12/12 tests PASS. Airtable read-back reported PASS; GitHub/Codex and E2E were BLOCKED/NOT RUN. Bundle SHA-256 was reported as 38cc7b743bd835796544e10902622937298c43790e68ce72dc7a759b6afaf753. This hash is historical context, not independently verified in this ingestion.

## HCE requirements
- HCE Core + project skill + SAT manifest + validators + CI gates + handoff evidence.
- Machine-verifiable controls over vague prompt-only instructions.
- Provenance for claims.
- Status vocabulary: PASS / FAIL / NOT RUN / BLOCKED (PARTIAL may be used for incomplete gates).
- TEIR loop: Test → Evaluate → Identify Deviation → Correct → Retest → Re-evaluate.
- Never claim build/test/connector completion without evidence.

## AI Evolution Engine
Remembered direction (2026-11-25): scope=all, base=hybrid. Hermes is optional and replaceable. JARYAN core should own provider adapters, ingestion/RAG, durable memory, skills, datasets, training adapters, evaluation, governance and lineage. This is a remembered architecture direction, not evidence of implementation.

## Current repository relationship
This knowledge repository was initialized separately from the previously referenced eemeysam-bot/jaryan-v8, which was not located through the connected GitHub search. Do not assume this repository contains that codebase. Confirm whether -JRYAN is intended to become canonical source or remain knowledge/docs repository.
