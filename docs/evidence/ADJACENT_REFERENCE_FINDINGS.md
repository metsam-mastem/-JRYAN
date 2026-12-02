# Adjacent Reference Findings — ProductOS Capability Map

**Source:** Library artifact 02_PRODUCTOS_CAPABILITY_MAP.md.  
**Status:** Comparative reference only. Not a JARYAN implementation or accepted dependency.

## Observed capability contracts
The reference map describes contracts for:
- project lifecycle and workspace templates,
- research planning and delegation,
- architecture and ADR writing,
- design documents and token registries,
- development file operations and sandbox execution,
- project knowledge, wiki, skills and sources,
- QA delegation,
- data/storage provisioning,
- Git import/status/pull/commit/push,
- release/mobile build flows,
- independently authored skills.

The source itself distinguishes observed contracts from unimplemented target architecture and untested runtime behavior.

## Transferable design hypotheses for JARYAN
1. Project provisioning and repository creation must require explicit authority.
2. Cloud database/storage provisioning must default to local adapters and require L2 authorization.
3. Mobile build availability must not be confused with a completed APK/AAB.
4. Research delegation should have a visible plan and user gate.
5. Skills should be versioned and independently authored.
6. Knowledge, execution state, and provider credentials must have distinct ownership boundaries.

## Evidence boundary
This is a product comparison/reference, not proof that JARYAN already implements these capabilities. Do not copy ProductOS-specific contracts without validating fit, licensing, security and cost.
