# Source Reconciliation Register
**ID:** JRY-EV-SOURCE-002 · **Version:** 0.5.0 · **As of:** 2026-12-03

## Purpose
Record which source is authoritative for a claim and where historical evidence must not be mistaken for current state. Status is attached to each artifact, not inherited from its filename or project family.

| Topic / artifact | Evidence inspected | Reconciled interpretation | State |
|---|---|---|---|
| JARYAN product direction | Project context, charter 0.2.0, handbook | JARYAN V8 — Universal Workbench | Canonical direction; owner ratification pending |
| AIR / BANKE / JARYAN | Living System v1.0, Master Knowledge Pack v0.1 | Experience, knowledge and design/operating responsibilities | Historical model; current mapping proposed |
| Universal Workbench 0.1.0 | Original ZIP and source folder inside 03_JARYAN_V8.zip | Browser/local-first workbench, tests, schemas and docs | ZIP PASS; Node tests 8/8 PASS |
| V8 Master Integration Bundle 0.1.0 | Bundle ZIP, SAT, schemas, ADRs, contracts, verifier and tests | Portable engineering baseline, not production release | ZIP PASS; verifier PASS; Python tests 9/9 PASS |
| V8 Canonical Repository Staging 0.1.0 | Staging ZIP, 263 entries | Recoverable source staging snapshot; contains cache/bytecode material requiring cleanup | ZIP PASS; source audit pending |
| JARYAN ZERO | v0.1.0 and v0.2.0 ZIPs | Minimal HTML prototype snapshots | ZIP PASS; browser/device QA NOT RUN |
| JARYAN 3D Workbench 0.1.1 | Source ZIP and acceptance report | GLB structural viewer/inspector prototype | ZIP PASS; Node tests 6/6 PASS; WebGL/Khronos/CAD fidelity NOT RUN/BLOCKED |
| Character Studio Lab | Alpha Bundle Pack, three nested ZIPs and checksum list | Character/creative tooling prototype | ZIP integrity and nested SHA-256 3/3 PASS; license/security/build review pending |
| Capture Workbench V1 | Full Handoff ZIP and alternate Library metadata | Android capture prototype | Selected ZIP PASS; Android build/device QA NOT RUN |
| DØP 0.1.1 | DOP_JARYAN_0.1.1_SOURCE_HANDOFF.zip, manifest, product/architecture docs and smoke script | Liquid-native companion prototype; Experience Kit integration contract only | ZIP PASS; JS syntax PASS; browser smoke 29/29 PASS; native Android NOT RUN |
| Multi-App Commander 0.1.0 | Vertical Slice ZIP, embedded V8 bundle, tests and decision log | Independently packaged mission-to-delivery orchestration module | ZIP PASS; embedded verifier PASS (43 files); focused tests 12/12 PASS |
| Independence Core 0.2 hardened | Library metadata and indexed README/product/security/roadmap | Provider-neutral local-first runtime candidate | Raw bytes unavailable; source/test/build NOT RUN; not canonical |
| Enterprise Fusion 0.4.0 | Library metadata and indexed README/architecture/SAT/MCE | Local-first organization/workflow platform prototype in JARYAN family | Raw bytes unavailable; build/test/ZIP integrity NOT RUN; production gates open |
| V8 Universal Workbench 8.0.0 | Library metadata only (129,047 bytes) | Artifact identity known; contents and lineage unknown | Raw bytes unavailable; UNKNOWN |
| FileForge | jaryan_fileforge.py previously indexed/inspected | File processing/artifact pipeline candidate | Current execution/package not verified |
| HCE | HCE_Master_Reference_v2.0.0.md | Normative quality/evidence reference | Canonical reference; coverage implementation pending |
| Experience Kit | Context handoff and many Alpha/Beta/Gamma archives | Separate capture/knowledge product stream | Independent project root; DØP contract not a live adapter |
| SAEQE | Project context | Independent project root | Boundary preserved |
| MESHFORGE | Gate review and separate bundle metadata | Separate local MVP/product stream | Boundary preserved; not JARYAN runtime |

## Verification detail — Recovery Batch 02
### DØP 0.1.1
- Archive: 34 entries; ZIP integrity PASS.
- `node --check src/app.js`: PASS.
- `python tests/browser_smoke.py`: PASS; 29 functional checks.
- Viewport widths: 320, 360, 375, 390, 430, 520, 768, 1024, 1365 px; document width equals viewport width at each.
- Console/page errors: 0.
- Limits: scripted chat, session-only capture, no live AI, persistent store, Experience Kit connection or APK/AAB.

### Multi-App Commander 0.1.0
- Archive: 67 entries; ZIP integrity PASS.
- Embedded V8 verifier: PASS; 43 files hashed and required files/JSON present.
- Focused suite: 12/12 PASS with `PYTHONPATH=modules python -m unittest discover -s modules/multi_app_commander/tests -v`.
- First invocation without PYTHONPATH failed import discovery; corrected invocation passed. Do not treat the initial environment invocation as a code failure.
- No external writes, Git push/merge, deploy, cloud DB mutation or remote execution claimed.

## Conflict handling
A newer timestamp does not automatically make a source authoritative. Resolve by owner decision, explicit supersession, source authority and reproducible evidence. Preserve prior sources and record why the canonical state changed. Do not create integration edges without an approved decision record.

## Open reconciliation items
1. Obtain authorized raw-byte access to V8 8.0.0, Independence Core and Enterprise Fusion; inspect manifest/checksums/source/tests.
2. Confirm whether metsam-mastem/-JRYAN is documentation-only or the canonical runtime repository.
3. Reconcile this branch with historical jaryan-v8 and Jaryan-OS repositories using live repository evidence.
4. Inspect duplicate/later Capture Workbench, Character Studio and DOP/Android archives; compare checksums and manifests before superseding.
5. Inspect the 0.1.x → 0.8 hardening chain and record per-version deltas and exact test commands.
6. Run JARYAN ZERO browser interaction tests and Android build/device acceptance.
7. Run 3D Workbench browser/WebGL and official Khronos glTF Validator; inspect geometry fidelity separately.
8. Run Capture Workbench Android build/device QA.
9. Review Character Studio licenses, source safety and build equivalence.
10. Retrieve exact FileForge source/tests and inspect security, file handling, CLI and packaging.
11. Inspect SAT/acceptance matrix and pass/fail report; determine exact project ownership.
12. Keep raw account recovery data, credentials and unrelated project secrets out of the public repository.


## Recovery Batch 03 — additional source packages
| Artifact | Evidence | Reconciled interpretation | State |
|---|---|---|---|
| JARYAN Memory Forge Engineering Pack | 29-entry ZIP; 3 JSON parse checks; inspected Kotlin/Gradle source | Candidate memory-ingestion/compiler module | ZIP and JSON PASS; Android picker callback not connected; build/device NOT RUN |
| JARYAN Skill OS v1.0 | 67-entry ZIP; registry, CLI, templates and skills | Portable capability/skill workflow layer | ZIP PASS; validator PASS; route PASS; handoff validation PASS |
| JARYAN Multiplatform Tools Atlas v0.2.0 | 18-entry ZIP; JSON data, HTML/JS and audit | Tool discovery/integration feasibility seed catalog | ZIP PASS; JSON/JS PASS; browser/device E2E NOT RUN |
| JARYAN SxC v0.1 | 12-entry ZIP; carrier spec, metrics, security and research docs | Independent semantic compression/carrier research root | ZIP PASS; no production implementation; no integration approved |
| HCE Master Package v2.1.0 | 12-entry ZIP and MANIFEST.json | HCE docs/skill and enforcement starter | ZIP PASS; 11/11 manifest hashes match; scanner self-matches regex markers; not installed/benchmarked |
| Experience Kit Beta/Gamma archive | 105-entry ZIP, 4 nested ZIPs, source/docs | Independent local-first capture/knowledge product lineage | Outer/nested ZIP PASS; JS 7/7 syntax PASS; XML 2/2 PASS; JSON 4/4 PASS; Gamma compile PASS; test_gamma PASS; test_v09 PASS; end_to_end TIMEOUT; Android build/device NOT RUN |
| DATA_INFRA pilot bundle | 8-entry ZIP and manifest | Partial asset/preview pilot only | ZIP PASS; PARTIAL_PILOT |
| KNOWLEDGE_LANGUAGE pilot bundle | 8-entry ZIP and manifest | Partial glossary/preview pilot only | ZIP PASS; PARTIAL_PILOT |

### Interpretation notes
- Memory Forge is a candidate for the BANKE ingestion/compiler layer, but its Android file-picker button does not launch the intent in the recovered source; this is a concrete implementation gap.
- Skill OS may provide a reusable workflow/skill layer, but it does not itself constitute an integrated runtime or model training.
- Multiplatform Tools Atlas is a curated discovery seed, not a live/continuously refreshed registry.
- HCE Master Package is a starter; its scanner and manifest checker need project-specific hardening.
- SxC is independent research and must not be silently merged into JARYAN core.
- Experience Kit remains an independent project. DØP's adapter is only a proposed interface; no integration is proven.
- The Gamma end_to_end.py run timed out; this is not a PASS and not necessarily a code failure until diagnosed.
