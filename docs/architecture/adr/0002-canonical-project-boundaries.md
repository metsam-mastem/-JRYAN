# ADR-0002: Canonical Product and Project Boundaries

- Status: PROPOSED
- Date: 2026-12-03

## Decision proposal
JARYAN V8 remains the JARYAN product identity. BANKE and AIR are architectural layers/concepts. Capability & Execution Loop belongs inside JARYAN. SAEQE remains separate. Other named projects remain separate unless an explicit integration ADR is accepted.

## Rationale
Prevent repository and product fragmentation, accidental scope expansion, and silent merging of unrelated assets.

## Consequences
Every integration requires:
- source and destination identity,
- ownership and data boundary,
- migration plan,
- compatibility tests,
- provenance,
- explicit approval.
