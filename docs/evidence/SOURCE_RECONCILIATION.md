# Source Reconciliation Register
**ID:** JRY-EV-SOURCE-002 · **Version:** 0.1.0 · **As of:** 2026-12-03

## Purpose
Record which source is authoritative for a claim and where historical evidence must not be mistaken for current state.

| Topic | Available evidence | Reconciled interpretation | State |
|---|---|---|---|
| Product direction | Current project context, charter 0.1.0, handbook | JARYAN V8 — Universal Workbench | Canonical direction; owner ratification pending |
| AIR/BANKE/JARYAN | Living System v1.0, Master Knowledge Pack v0.1 | Three responsibility layers; not necessarily separate deployables | Historical model, current mapping proposed |
| JARYAN ZERO | Prior conversation context and handbook | Mobile-first prototype reported; save/reload and JSON flows reported tested | Historical report; rerun required |
| 3D Workbench | ACCEPTANCE-REPORT.md and HTML snapshot | Source-level viewer/inspector slice; browser/WebGL and manufacturing checks not complete | Partial; no production claim |
| Character Studio | SHA256SUMS file with four archive hashes | Artifacts are indexed by names/hashes; contents and integrity not independently revalidated in this task | Discovered; inspection pending |
| FileForge | Python source indexed and previously inspected | Tool/source candidate; not established as current canonical runtime | Historical/unknown |
| HCE | HCE_Master_Reference_v2.0.0.md | Normative quality/evidence standard for this knowledge project | Canonical reference; implementation gates still need coverage |
| SAEQE | Independent stream in project context | Separate project root; do not merge into JARYAN | Boundary preserved |
| MESHFORGE | GATE_REVIEW.md | Separate product stream with its own local MVP; not JARYAN runtime | Reference only; separate root |
| Recovery catalog | REPOSITORY_AND_PROJECT_RECOVERY_CATALOG.json | Historical inventory; includes mixed projects and sensitive account context | Extract only reviewed project lineage |

## Conflict handling
A newer timestamp does not automatically make a source authoritative. Resolve by owner decision, explicit supersession, source authority and reproducible evidence. Preserve the prior source and record the reason for the new canonical state.

## Open reconciliation items
1. Confirm whether repository `metsam-mastem/-JRYAN` is the canonical documentation repository only or intended to host runtime source too.
2. Reconcile this documentation repository with historical `jaryan-v8` and `Jaryan-OS` references using live repository evidence.
3. Inspect the complete contents and licensing of Character Studio, FileForge and 3D Workbench archives before binary import.
4. Retrieve and inspect SAT/acceptance matrix and pass/fail report; determine exact project ownership.
5. Re-run JARYAN ZERO acceptance tests against the current artifact.
