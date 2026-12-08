# Security and Authority Model

## Authority levels
- L0: read-only inspection, analysis, planning, drafting.
- L1: bounded and reversible local changes/tests with audit records.
- L2: external writes, publication, deployment, deletion, financial actions, account/security changes, or irreversible operations; explicit approval required.

## Baseline controls
- least privilege and scoped permissions,
- explicit user approval for high-impact actions,
- no root requirement,
- no bypass of Android sandbox or protected app data,
- worker isolation and bounded resource use,
- no implicit secret inheritance,
- redaction of secrets from logs and evidence,
- audit actor/action/scope/time/result,
- fail closed on missing policy or authorization,
- retention, export, backup, restore, and revocation policies.

## Threat-model requirement
Before enabling autonomous execution, document assets, trust boundaries, entry points, abuse cases, prompt-injection paths, data exfiltration risks, privilege escalation, supply-chain risks, and mitigations.
