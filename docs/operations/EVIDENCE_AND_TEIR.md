# Evidence, Verification and TEIR Standard

## Three separate truths
1. Narrative truth: what a person/agent reports.
2. Execution truth: what a tool/system demonstrably did.
3. Evidence truth: what inspectable artifacts substantiate the claim.

## Result vocabulary
- PASS: test performed; evidence satisfies criterion.
- FAIL: test performed; evidence contradicts criterion.
- BLOCKED: test could not be completed due to a concrete blocker.
- NOT RUN: no test performed.
- PARTIAL: some but not all required scope verified.

## TEIR
1. Test.
2. Evaluate against baseline/acceptance criterion.
3. Identify deviation and likely cause.
4. Correct.
5. Retest.
6. Re-evaluate and preserve evidence.

Do not close the loop without a retest and recorded result.

## Evidence record minimum
Evidence ID, Work Unit ID, type, description, source/path/tool, observed timestamp, integrity/hash when relevant, criteria supported, limitations, and verification state.

## Evidence quality
Evidence must be relevant, traceable, bounded in what it proves, and reproducible where practical. A build log does not prove physical-device behavior. A schema test does not prove UX. A deployment status does not prove end-user acceptance.

## HCE controls
Prefer machine-verifiable validators and CI gates over prompt-only instructions. Keep provenance for claims, dependencies, test commands, output hashes, and reviewer decisions.
