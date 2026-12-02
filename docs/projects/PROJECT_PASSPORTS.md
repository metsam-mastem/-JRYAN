# Project Passports and Portfolio Boundaries
**ID:** JRY-PORTFOLIO-PASSPORTS-001 · **Version:** 0.3.0

## Portfolio policy
A project passport is the identity record for one project. It prevents names, source repositories, artifacts and historical claims from being conflated. These records distinguish recovered source from verified product behavior.

### JARYAN V8 — Universal Workbench
- **Project ID:** JRY-PROJ-001
- **Role:** Canonical JARYAN product direction.
- **Mission:** Convert selected intent into verified, reusable outcomes.
- **Core capabilities:** Work Units, knowledge infrastructure, capability execution, evidence and handoff.
- **Repository observed:** metsam-mastem/-JRYAN (public documentation repo; runtime identity unresolved).
- **Recovered artifacts:** Universal Workbench 0.1.0 source and ZIP; V8 Master Integration Bundle 0.1.0; Canonical Repository Staging 0.1.0; historical local Git recovery snapshot.
- **Verified here:** first-version Node suite 8/8 PASS; Master Integration verifier PASS and Python suite 9/9 PASS; archive integrity PASS.
- **Not established:** current canonical runtime, Android release, universal platform release, security qualification.
- **Next proof:** reconcile repository lineage and complete one current vertical Work Unit.

### JARYAN ZERO
- **Project ID:** JRY-PROJ-002
- **Role:** Mobile/compact workbench prototype.
- **Recovered artifacts:** v0.1.0 ZIP and v0.2.0 ZIP.
- **Contents observed:** v0.1.0 contains index.html and README; v0.2.0 contains README and index.html.
- **v0.2.0 design change:** explicit directional relation engine with relation notes and migration from v0.1 data.
- **Evidence:** ZIP integrity PASS; README reports static source checks PASS, but browser automation and device QA NOT RUN.
- **Next proof:** inspect code differences, run browser interaction tests, verify persistence/export/restore, then Android package/device QA.

### JARYAN 3D Workbench
- **Project ID:** JRY-PROJ-003
- **Role:** Asset-to-scene inspection capability prototype.
- **Recovered artifact:** 0.1.1 source ZIP (13 entries).
- **Verified:** ZIP integrity PASS; Node tests 6/6 PASS.
- **Not verified:** browser/WebGL QA, official Khronos validation, CAD fidelity.
- **Next proof:** browser smoke test, official glTF Validator and geometry fidelity review.

### Character Studio Lab
- **Project ID:** JRY-PROJ-004
- **Role:** Character/creative tooling prototype.
- **Recovered artifact:** Alpha Bundle Pack containing three nested ZIPs and checksum list.
- **Verified:** outer ZIP and all nested ZIPs pass integrity; all three nested SHA-256 values match included historical checksum list.
- **Pending:** license review, source safety scan, build equivalence and Android QA.
- **Next proof:** inspect source, scan secrets and review licensing.

### Capture Workbench V1
- **Project ID:** JRY-PROJ-006
- **Role:** Android capture capability prototype.
- **Recovered artifact:** Full Handoff 2026-10-07 ZIP (46 entries; Gradle/Kotlin project structure).
- **State:** ZIP integrity PASS; Android build and device QA NOT RUN.
- **Next proof:** inspect manifest/permissions, run Gradle build, validate file/audio/video capture and storage behavior on supported devices.

### FileForge
- **Project ID:** JRY-PROJ-005
- **Role:** File processing / artifact pipeline candidate.
- **Evidence:** jaryan_fileforge.py source previously inspected; current execution and package not verified.
- **Next proof:** retrieve exact source and tests; inspect security, file handling, CLI and packaging.

### SAEQE
- **Project ID:** SAEQE-ROOT
- **Role:** Independent project stream. No integration edge approved.

### MESHFORGE
- **Project ID:** MESHFORGE-ROOT
- **Role:** Separate local MVP / platform stream identified in gate review.
- **Boundary:** Not part of JARYAN runtime by default; no universal release claim.

## Restricted or pending artifacts
JARYAN V8 Universal Workbench 8.0.0 ZIP exists in Library metadata but raw-byte materialization was denied in this pass; it is not included in the recovery ZIP. Do not infer equivalence between a package named JARYAN V8 and the 0.1.0 source or the documentation repository.

## Passport update requirements
Update a passport only with source-backed changes. Include repository, artifact, version, owner, dependencies, license, status, tests, known limitations and next acceptance gate.
