# Work Unit Protocol (WUP) — Initial Draft

## Required fields
- ID, title, owner, project reference
- intended outcome and current state
- status and priority
- constraints, unknowns, dependencies
- resource budget (time, money, compute, access)
- selection rationale
- acceptance criteria and required evidence
- stop condition and out-of-scope list
- execution log, evidence references
- learning and next decision

## State semantics
- CAPTURED: raw intake recorded.
- UNDERSTOOD: intent and context resolved enough to evaluate.
- CANDIDATE: eligible for selection.
- COMMITTED: selected with explicit resource commitment.
- IN_PROGRESS: authorized execution has started.
- VERIFYING: execution claims outcome; evidence being checked.
- COMPLETED: all mandatory criteria PASS with evidence.
- REJECTED: not selected.
- BLOCKED: concrete dependency/permission/resource prevents progress.
- CANCELLED: commitment explicitly withdrawn.
- FAILED: execution occurred but required outcome did not pass.
- NOT_RUN: specified but not executed.

## Rules
- Never mark COMPLETED because an agent says “done”.
- A blocked item must name the blocker and the unblock condition.
- NOT_RUN is not PASS.
- Any external/destructive/high-impact operation requires the correct approval tier.
- Preserve immutable event history for important state transitions.
- Record estimate versus actual after completion.

## Initial selection dimensions
Value, strategic fit, urgency, effort, risk, dependency leverage, reversibility, confidence. Use coarse explainable scales first; do not fabricate precision.
