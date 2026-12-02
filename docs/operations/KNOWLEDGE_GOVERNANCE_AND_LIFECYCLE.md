# Knowledge Governance and Lifecycle
**ID:** JRY-OPS-KG-001 · **Version:** 0.1.0

## Authority classes
- Canonical: approved current policy or specification.
- Proposed: design awaiting owner decision.
- Historical: valid record of a past state.
- Reported: claim from prior report/context not independently rerun.
- Verified: checked against inspectable evidence in a defined environment.
- Superseded: retained for lineage but replaced by a named successor.

These are separate dimensions: a document may be canonical as a historical record but not authoritative for current runtime status.

## Promotion gates
1. Identify owner and project.
2. Preserve source and provenance.
3. Check duplicates and conflicting claims.
4. Separate facts, interpretations and recommendations.
5. Obtain approval for normative policy.
6. Link requirements, decisions, capabilities, tests and artifacts.
7. Validate schema and cross-references.
8. Publish with version and changelog.

## Change control
Every material architecture change needs an ADR. Every schema change needs version increment, compatibility notes and migration plan. Every release must identify source revision and build environment.

## Review cadence
- Intake queue: each ingestion batch.
- Canonical documents: at every material change and at least quarterly.
- External references: verify current version/license before adoption.
- Vector index: rebuild when source hash, chunker or embedding model changes.
- Project passports: update at each milestone/release.

## Conflict resolution
Do not resolve conflict by timestamp alone. Rank evidence by directness, authority, reproducibility, recency and scope. If unresolved, mark CONFLICTED and block dependent claims.
