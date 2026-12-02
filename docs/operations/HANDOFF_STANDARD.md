# JARYAN Handoff Standard

Handoff is a transfer of context, not project completion.

## Required packet
- project ID and version
- destination identity
- goal and acceptance criteria
- last verified state with evidence references
- accepted decisions and their sources
- open requirements and questions
- metrics and open deviations
- constraints and unknowns
- next bounded action and owner
- artifact manifest and integrity hashes where relevant

## Destination handshake
1. Read destination instructions and project identity.
2. Restate goal, criteria, evidence boundary, and next action.
3. Compare source/destination identity.
4. Run a destination sentinel (e.g. inspect repository, validate expected paths).
5. If mismatch: HANDOFF REGRESSION.
6. If match: HANDOFF VERIFIED.

Handshake is not completion. Do not archive or delete source until destination verification and explicit authorization.
