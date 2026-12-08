# HCE — Hyper-Cognition Engineering Standard

**Reference:** HCE Master Reference v2.0.0, surfaced from the user's Library.  
**Status:** Adopt as a candidate engineering standard for JARYAN; final canonical adoption requires review.

## Purpose
Move AI-assisted engineering from prompt-only generation to a traceable workflow with explicit requirements, state, implementation, verification, and handoff.

## Five concerns
1. Architecture: language, module boundaries, runtime and deployment.
2. Product engineering: requirements, RFCs, decisions, Git conventions and release gates.
3. Context continuity: State Anchor Table (SAT), versioned state, drift detection and handoff.
4. Hallucination/completeness controls: API evidence, anti-placeholder scans and honest status reporting.
5. Orchestration: route work through the smallest adequate workflow and preserve evidence.

## Claim confidence vocabulary
- CONFIRMED: direct evidence from relevant environment or authoritative source.
- SUPPORTED: appropriate documentation exists, but target-environment behavior was not exercised.
- INFERRED: reasoned but not verified.
- UNKNOWN: insufficient evidence.
- CONTRADICTED: evidence conflicts with claim.
- BLOCKED: named condition prevents verification.

Do not promote inference to fact without new evidence.

## Implementation lifecycle
- PROPOSED
- ACCEPTED
- IMPLEMENTED
- VERIFIED
- PARTIAL
- BLOCKED
- REJECTED
- SUPERSEDED
- UNKNOWN

IMPLEMENTED is not VERIFIED.

## Required task record
Project ID, objective, mode, environment, repository revision, constraints, requirements, decisions, expected artifacts, verification plan, known defects, assumptions, blockers, SAT state version and execution status.

## Modes
DISCOVERY, ARCHITECTURE, IMPLEMENTATION, DEBUGGING, VERIFICATION, REVIEW, RELEASE, HANDOFF. Use only modes necessary for the task.

## Traceability
Every mandatory requirement maps to:
- implementation artifact or explicit external dependency,
- verification method,
- status,
- evidence or reason evidence is unavailable.

## Change-impact protocol
1. Identify changed requirement/interface/decision.
2. Find direct and indirect dependents.
3. Identify affected tests, docs, config, migrations and packaging.
4. Make the smallest coherent change.
5. Run targeted and relevant regression checks.
6. Update state record.
7. Record compatibility impact.

## Prohibitions
- No silent substitution of native app with web mock, offline with online dependency, complete implementation with scaffold, or requested platform with convenient alternative.
- No unsupported API claims; inspect versioned official documentation.
- No placeholder or TODO masquerading as implementation.
- No completion claims without evidence.
- Prompts guide behavior but do not modify model weights, grant permissions, or guarantee correctness.

## Enforcement
Enforce through repository rules, schemas, validators, linters, tests, build pipelines, review, runtime evidence and SAT/handoff artifacts. This document alone does not enforce compliance.
