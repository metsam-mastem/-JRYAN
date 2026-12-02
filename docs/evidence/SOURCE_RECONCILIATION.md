# Source Reconciliation Register
**ID:** JRY-EV-SOURCE-002 · **Version:** 0.2.0 · **As of:** 2026-12-03

## Purpose
Record which source is authoritative for a claim and where historical evidence must not be mistaken for current state.

| Topic | Available evidence | Reconciled interpretation | State |
|---|---|---|---|
| Product direction | Current project context, charter 0.2.0, handbook | JARYAN V8 — Universal Workbench | Canonical direction; owner ratification pending |
| AIR/BANKE/JARYAN | Living System v1.0, Master Knowledge Pack v0.1 | Three responsibility layers; not necessarily separate deployables | Historical model, current mapping proposed |
| JARYAN Universal Workbench 0.1.0 | Original ZIP and source folder inside 03_JARYAN_V8.zip; ZIP SHA-256 matched historical listing | Recoverable first-version source; includes browser/local-first workbench, tests, schemas and docs | ZIP integrity PASS; 8 Node tests PASS in this environment |
| JARYAN V8 Master Integration Bundle 0.1.0 | Bundle ZIP, SAT.json, schemas, ADRs, contracts, verifier and tests | Engineering baseline and governance bundle, not production release | Bundle verifier PASS; 9 Python tests PASS; no app/runtime release claim |
| JARYAN V8 Canonical Repository Staging 0.1.0 | Staging ZIP with 263 entries | Recoverable source staging snapshot; includes cache/bytecode material and requires cleanup before release | ZIP integrity PASS; source audit pending |
| JARYAN ZERO | v0.1.0 and v0.2.0 ZIPs recovered | Minimal HTML prototype snapshots; v0.2.0 contains README and index.html | ZIP integrity PASS; behavioral/device tests NOT RUN |
| JARYAN 3D Workbench 0.1.1 | Source ZIP and prior acceptance report | GLB structural viewer/inspector prototype | ZIP integrity PASS; browser/WebGL and official Khronos validation NOT RUN; manufacturing fidelity BLOCKED |
| Character Studio Lab | Alpha bundle-pack ZIP with three nested packages and checksum list | Character/creative tooling prototype | Outer ZIP integrity PASS; nested archive hashes/builds/license review pending |
| Capture Workbench V1 | Android project handoff ZIP with Gradle project and Kotlin sources | Separate JARYAN capture capability prototype | ZIP integrity PASS; Android build/device QA NOT RUN |
| FileForge | Python source indexed and previously inspected | Tool/source candidate; not established as current canonical runtime | Historical/unknown |
| HCE | HCE_Master_Reference_v2.0.0.md | Normative quality/evidence standard for this knowledge project | Canonical reference; implementation gates still need coverage |
| SAEQE | Independent stream in project context | Separate project root; do not merge into JARYAN | Boundary preserved |
| MESHFORGE | GATE_REVIEW.md | Separate product stream with its own local MVP; not JARYAN runtime | Reference only; separate root |
| Recovery catalog | REPOSITORY_AND_PROJECT_RECOVERY_CATALOG.json | Historical inventory; includes mixed projects and sensitive account context | Extract only reviewed project lineage |

## Verified local archive checks
- `03_JARYAN_V8.zip`: 444 entries; ZIP test PASS.
- `JARYAN_Universal_Workbench_0.1.0.zip`: 71 entries; ZIP test PASS; SHA-256 `d77f43a0dee0cc2637fceff91e5ce693db7a41cb603b3e256c41a79d31e01d86`.
- `JARYAN_V8_Master_Integration_Bundle_0.1.0.zip`: 29 entries; ZIP test PASS; bundle verifier PASS; 9 tests PASS.
- `JARYAN_ZERO_v0.1.0.zip` and `v0.2.0.zip`: ZIP test PASS.
- `JARYAN_3D_Workbench_0.1.1.zip`: 13 entries; ZIP test PASS.
- `JARYAN-Capture-Workbench-V1-Full-Handoff-2026-10-07.zip`: 46 entries; ZIP test PASS.
- `JARYAN-Character-Studio-Lab-Alpha-Bundle-Pack.zip`: 5 entries; ZIP test PASS.
- `JARYAN_V8_Canonical_Repository_Staging_0.1.0.zip`: 263 entries; ZIP test PASS.

## Conflict handling
A newer timestamp does not automatically make a source authoritative. Resolve by owner decision, explicit supersession, source authority and reproducible evidence. Preserve the prior source and record the reason for the new canonical state.

## Open reconciliation items
1. Confirm whether repository `metsam-mastem/-JRYAN` is the canonical documentation repository only or intended to host runtime source too.
2. Reconcile this documentation repository with historical `jaryan-v8` and `Jaryan-OS` references using live repository evidence.
3. Review nested Character Studio archives, licensing, code safety and APK/source equivalence.
4. Run JARYAN ZERO browser interaction tests and Android build/device acceptance.
5. Run 3D Workbench Node tests, browser/WebGL QA and official Khronos glTF Validator; inspect geometry fidelity separately.
6. Run Android Gradle build and device QA for Capture Workbench.
7. Retrieve exact FileForge source and tests; inspect security, file handling, CLI and packaging.
8. Inspect SAT/acceptance matrix and pass/fail report; determine exact project ownership.
9. Inspect JARYAN V8 8.0.0 archive: Library raw-byte materialization was denied in this pass.
