# Source Reconciliation Register
**ID:** JRY-EV-SOURCE-002 · **Version:** 0.3.0 · **As of:** 2026-12-03

## Purpose
Record which source is authoritative for a claim and where historical evidence must not be mistaken for current state.

| Topic | Available evidence | Reconciled interpretation | State |
|---|---|---|---|
| Product direction | Current project context, charter 0.2.0, handbook | JARYAN V8 — Universal Workbench | Canonical direction; owner ratification pending |
| AIR/BANKE/JARYAN | Living System v1.0, Master Knowledge Pack v0.1 | Three responsibility layers; not necessarily separate deployables | Historical model, current mapping proposed |
| JARYAN Universal Workbench 0.1.0 | Original ZIP and source folder inside 03_JARYAN_V8.zip | Browser/local-first workbench, tests, schemas and docs | ZIP integrity PASS; 8 Node tests PASS |
| JARYAN V8 Master Integration Bundle 0.1.0 | Bundle ZIP, SAT.json, schemas, ADRs, contracts, verifier and tests | Engineering baseline and governance bundle, not production release | Bundle verifier PASS; 9 Python tests PASS |
| JARYAN V8 Canonical Repository Staging 0.1.0 | Staging ZIP with 263 entries | Recoverable source staging snapshot; includes cache/bytecode material and requires cleanup before release | ZIP integrity PASS; source audit pending |
| JARYAN ZERO | v0.1.0 and v0.2.0 ZIPs recovered | Minimal HTML prototype snapshots; v0.2.0 adds explicit directional relation engine | ZIP integrity PASS; browser/device behavior NOT RUN |
| JARYAN 3D Workbench | 0.1.1 source ZIP, acceptance report and HTML snapshot | GLB structural viewer/inspector prototype | ZIP integrity PASS; 6 Node tests PASS; browser/WebGL and official Khronos validation NOT RUN; manufacturing fidelity BLOCKED |
| Character Studio Lab | Alpha Bundle Pack with three nested ZIPs and checksum list | Character/creative tooling prototype | Outer and nested ZIP integrity PASS; all 3 nested SHA-256 values match historical list; license/build review pending |
| Capture Workbench V1 | Android project handoff ZIP with Gradle project and Kotlin sources | Separate JARYAN capture capability prototype | ZIP integrity PASS; Android build and device QA NOT RUN |
| FileForge | Python source indexed and previously inspected | Tool/source candidate; not established as current canonical runtime | Historical/unknown |
| HCE | HCE_Master_Reference_v2.0.0.md | Normative quality/evidence standard | Canonical reference; implementation gates still need coverage |
| SAEQE | Independent stream in project context | Separate project root; do not merge into JARYAN | Boundary preserved |
| MESHFORGE | GATE_REVIEW.md | Separate product stream with its own local MVP; not JARYAN runtime | Reference only; separate root |
| Recovery catalog | REPOSITORY_AND_PROJECT_RECOVERY_CATALOG.json | Historical inventory; includes mixed projects and sensitive account context | Extract only reviewed project lineage |

## Verified local archive checks
- 03_JARYAN_V8.zip: 444 entries; ZIP test PASS.
- Universal Workbench 0.1.0: 71 entries; SHA-256 d77f43a0dee0cc2637fceff91e5ce693db7a41cb603b3e256c41a79d31e01d86; ZIP PASS; Node tests 8/8 PASS.
- Master Integration Bundle 0.1.0: 29 entries; ZIP PASS; bundle verifier PASS; Python tests 9/9 PASS.
- Canonical Staging 0.1.0: 263 entries; ZIP PASS.
- JARYAN ZERO v0.1.0 and v0.2.0: ZIP PASS.
- 3D Workbench 0.1.1: 13 entries; ZIP PASS; Node tests 6/6 PASS.
- Capture Workbench V1 Full Handoff: 46 entries; ZIP PASS.
- Character Studio Alpha Bundle Pack: outer ZIP PASS; three nested ZIPs pass integrity and SHA-256 matches.

## Conflict handling
A newer timestamp does not automatically make a source authoritative. Resolve by owner decision, explicit supersession, source authority and reproducible evidence. Preserve prior sources and record why the canonical state changed.

## Open reconciliation items
1. Confirm whether repository metsam-mastem/-JRYAN is the canonical documentation repository only or intended to host runtime source too.
2. Reconcile this documentation repository with historical jaryan-v8 and Jaryan-OS references using live repository evidence.
3. Review Character Studio licensing, code safety and build equivalence.
4. Run JARYAN ZERO browser interaction tests and Android build/device acceptance.
5. Run 3D Workbench browser/WebGL QA and official Khronos glTF Validator; inspect geometry fidelity separately.
6. Run Android Gradle build and device QA for Capture Workbench.
7. Retrieve exact FileForge source and tests; inspect security, file handling, CLI and packaging.
8. Inspect SAT/acceptance matrix and pass/fail report; determine exact project ownership.
9. JARYAN V8 8.0.0 ZIP exists in Library metadata but raw-byte materialization was denied in this pass.
