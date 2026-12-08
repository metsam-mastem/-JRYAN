# JARYAN Capability & Execution Loop

**Version:** Design direction 0.1.0  
**Placement:** JARYAN V8 capability  
**Status:** Proposed operating model; implementation not established by this document.

## Purpose
Turn selected work into verified outcomes and reusable capabilities.

## Logical stages
1. Intake — capture requests, files, observations, and opportunities.
2. Understand — resolve intent, constraints, dependencies, unknowns, and contradictions.
3. Select — rank candidate Work Units using value, urgency, effort, risk, reversibility, dependency leverage, and confidence.
4. Commit — record why this unit was selected, budget, deadline, scope, and stop condition.
5. Plan — decompose into bounded, testable steps and define permissions.
6. Authorize — evaluate policy and obtain human approval where required.
7. Execute — invoke approved tools, agents, or human actions; persist logs and artifacts.
8. Verify — compare observed evidence against acceptance criteria.
9. Learn — record estimate error, failure modes, and reusable procedures.
10. Reuse / Deliver — promote validated capability and package a handoff.

## Work Unit
The smallest bounded unit with one observable outcome, owner, constraints, acceptance criteria, evidence plan, and stop condition. Projects may contain many Work Units.

## Lifecycle
`CAPTURED → UNDERSTOOD → CANDIDATE → COMMITTED → IN_PROGRESS → VERIFYING → COMPLETED`

Alternative states: REJECTED, BLOCKED, CANCELLED, FAILED, NOT_RUN.

## Completion gate
A Work Unit is COMPLETED only when:
- outcome exists,
- all mandatory acceptance criteria PASS,
- evidence references are inspectable,
- limitations are disclosed,
- next decision is recorded.

## Selection debts
- **Option Debt:** cost of keeping too many options open.
- **Decision Debt:** unresolved choices that block downstream work.
- **Momentum Debt:** accumulated friction from commitments not translated into action.
These are useful diagnostic concepts, not yet validated metrics.

## First pilot
Run one bounded Work Unit through the full loop using existing JARYAN V8 capabilities and ordinary files. Do not build a new dashboard before proving the workflow.
