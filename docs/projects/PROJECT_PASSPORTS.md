# Project Passports and Portfolio Boundaries
**ID:** JRY-PORTFOLIO-PASSPORTS-001 · **Version:** 0.5.0

## Portfolio policy
A passport is the identity record for one project or independently versioned module. It prevents names, source repositories, artifacts and historical claims from being conflated. Recovered code is not automatically canonical or production-ready.

### JARYAN V8 — Universal Workbench
- **Project ID:** JRY-PROJ-001
- **Role:** Canonical product direction; runtime repository unresolved.
- **Mission:** Convert selected intent into verified, reusable outcomes.
- **Core capabilities:** Work Units, knowledge infrastructure, capability execution, evidence and handoff.
- **Repository observed:** metsam-mastem/-JRYAN (public knowledge/documentation repository).
- **Recovered artifacts:** Universal Workbench 0.1.0 source and ZIP; V8 Master Integration Bundle 0.1.0; Canonical Repository Staging 0.1.0; local Git recovery snapshot; Multi-App Commander vertical slice.
- **Verified:** Universal Workbench Node tests 8/8; Master Integration verifier PASS; Python contract tests 9/9; Commander focused tests 12/12.
- **Not established:** current canonical runtime, Android release, universal platform release, security qualification.
- **Next proof:** inspect V8 8.0.0 bytes and reconcile repository lineage; complete one current vertical Work Unit.

### JARYAN ZERO
- **Project ID:** JRY-PROJ-002
- **Role:** Mobile/compact workbench prototype.
- **Recovered:** v0.1.0 and v0.2.0 ZIPs.
- **Evidence:** ZIP integrity PASS; browser automation and device QA NOT RUN.
- **Next proof:** compare source, test persistence/export/restore and Android package/device QA.

### JARYAN 3D Workbench
- **Project ID:** JRY-PROJ-003
- **Role:** Asset-to-scene inspection prototype.
- **Recovered:** 0.1.1 source ZIP.
- **Verified:** ZIP integrity PASS; Node tests 6/6 PASS; structural GLB checks only.
- **Not verified:** browser/WebGL, official Khronos validation, CAD fidelity.
- **Next proof:** browser smoke, official glTF Validator and geometry fidelity review.

### Character Studio Lab
- **Project ID:** JRY-PROJ-004
- **Role:** Character/creative tooling prototype.
- **Recovered:** Alpha Bundle Pack; nested ZIP integrity and 3/3 SHA-256 matches PASS.
- **Pending:** license review, source safety scan, build equivalence and Android QA.

### FileForge
- **Project ID:** JRY-PROJ-005
- **Role:** File processing / artifact pipeline candidate.
- **Evidence:** jaryan_fileforge.py previously inspected; current execution/package not verified.
- **Next proof:** retrieve exact source and tests; inspect security, file handling, CLI and packaging.

### Capture Workbench V1
- **Project ID:** JRY-PROJ-006
- **Role:** Android capture capability prototype.
- **Recovered:** Full Handoff 2026-10-07 ZIP (46 entries; Gradle/Kotlin structure).
- **State:** ZIP integrity PASS; Android build and device QA NOT RUN.
- **Next proof:** manifest/permission review, Gradle build, media capture and target-device tests.

### DØP — Living Intelligence Companion
- **Project ID:** JRY-PROJ-007
- **Role:** Liquid-native interaction companion in the JARYAN Experience Ecosystem.
- **Recovered:** DOP_JARYAN_0.1.1_SOURCE_HANDOFF.zip (34 entries).
- **Verified:** ZIP integrity PASS; JavaScript syntax PASS; browser smoke 29/29 PASS; responsive checks at 9 widths from 320 to 1365 px; no console/page errors.
- **State:** web prototype only; scripted chat; capture is page-session only; no live AI, persistent storage, Experience Kit sync, native overlay or APK/AAB.
- **Integration:** Experience Kit interface is a proposal only. No live adapter or canonical API connection has been proven.
- **Next proof:** decide product ownership and canonical host; inspect current Experience Kit source/API; implement consented local persistence; then Android build and device QA.

### JARYAN Multi-App Commander
- **Project ID:** JRY-MOD-001
- **Role:** Separately packaged V8 vertical slice / mission-to-delivery orchestration module.
- **Recovered:** JARYAN_Multi_App_Commander_Vertical_Slice_0.1.0.zip (67 entries).
- **Verified:** ZIP integrity PASS; embedded V8 bundle verifier PASS (43 files hashed); focused Commander tests 12/12 PASS.
- **Implemented behavior evidenced by tests:** capability-based deterministic tool selection, local atomic JSON persistence, append/hash-chained tamper-evident evidence, L0/L1/L2 approval scope and hard Supabase Cloud denial.
- **Boundary:** planning/evidence module; no automatic external writes, Git push/merge, deploy, cloud DB mutation or remote execution.
- **Next proof:** reconcile its contracts with canonical V8 Work Unit and HCE schemas; only then propose integration ADR.

### JARYAN Independence Core
- **Project ID:** JRY-PROJ-008
- **Role:** Provider-neutral local-first runtime candidate.
- **Evidence:** Library archive metadata and indexed README/product/security/roadmap content inspected; raw ZIP materialization denied.
- **Design direction:** capability-first provider optionality, replaceable AI/Git/MCP adapters, local-first execution, user-owned export/import and approval gates.
- **Status:** source bytes, exact test suite and build NOT RUN in this recovery batch; not declared canonical runtime.
- **Next proof:** obtain authorized archive bytes, verify checksums, run CI/tests/security review, reconcile with V8 architecture and record owner decision.

### JARYAN Enterprise Fusion
- **Project ID:** JRY-PROJ-009
- **Role:** Organization/workflow platform prototype in the JARYAN family.
- **Evidence:** Library metadata and indexed README, architecture, SAT and MCE manifests inspected; raw ZIP materialization denied.
- **Design direction:** modular monolith, RTL web UI, local-first IndexedDB/outbox, adapter boundaries, backend policy and portable OfflineHub companion.
- **Open gates stated in its own manifest:** production IAM/OIDC/WebAuthn, complete tenant/object authorization, DAST, SIEM, multi-user conflict resolution, load/soak and production backup/restore.
- **Status:** prototype claims are source-reported; no fresh build/test/ZIP integrity claim in this batch.
- **Next proof:** obtain raw archive, run reproducible build/test, verify authorization and security gates before any deployment claim.

### SAEQE
- **Project ID:** SAEQE-ROOT
- **Role:** Independent project stream. No integration edge approved.

### MESHFORGE
- **Project ID:** MESHFORGE-ROOT
- **Role:** Separate local MVP / platform stream identified in gate review.
- **Boundary:** Not part of JARYAN runtime by default; no universal release claim.

### Experience Kit
- **Project ID:** EXP-KIT-ROOT
- **Role:** Separate capture/knowledge product stream with Alpha/Beta/Gamma lineage.
- **Boundary:** DØP's adapter is only a contract proposal. No code-level integration is established by this batch.

## Restricted or pending artifacts
JARYAN V8 Universal Workbench 8.0.0 ZIP exists in Library metadata (129,047 bytes), but raw-byte materialization was denied; its content, checksums and relationship to 0.1.0 are UNKNOWN. Enterprise Fusion and Independence Core raw ZIPs were also not materialized. Do not infer equivalence or supersession from filenames alone.

## Passport update requirements
Include stable ID, owner, canonical repository, artifact version/hash, dependencies, license, source provenance, evidence state, tests, known limitations, integration edges and next acceptance gate. Never promote a candidate to canonical without an explicit decision record.


### JARYAN Memory Forge Engineering Pack
- **Project ID:** JRY-PROJ-010
- **Role:** Knowledge-ingestion and memory-compilation engine candidate.
- **Recovered:** JARYAN-Memory-Forge-Engineering-Pack.zip (29 entries; ZIP integrity PASS).
- **Verified:** three JSON documents parse successfully.
- **Architecture:** source register → fingerprint/classify → extract → normalize → records → provenance/certainty → validate → compile memory/context packs → research gaps.
- **Critical defect in current Android skeleton:** Choose files creates ACTION_OPEN_DOCUMENT but does not launch the intent; no file ingestion is actually connected.
- **Not verified:** Gradle build, parser pipeline, persistent Room storage, graph/vector retrieval, Android device QA.
- **Next gate:** implement picker launch and deterministic import pipeline; test raw preservation, provenance, export/restore and Android build.

### JARYAN Skill OS v1.0
- **Project ID:** JRY-PROJ-011
- **Role:** Portable skills, capability routing and project execution workflow layer.
- **Recovered:** JARYAN_SKILL_OS_v1_0.zip (67 entries; ZIP integrity PASS).
- **Verified:** registry contains 20 skills; validator PASS; route command returned two relevant skills; example handoff validation PASS.
- **Boundary:** local workflow toolkit; not model retraining and not proof of an integrated JARYAN runtime.
- **Next gate:** version registry schema; add automated tests for routing determinism, missing skill files, handoff completeness, package restore and regression.

### JARYAN Multiplatform Tools Atlas v0.2.0
- **Project ID:** JRY-PROJ-012
- **Role:** Software/tool discovery and integration feasibility catalog.
- **Recovered:** JARYAN_Multiplatform_Tools_Atlas_v0.2.0.zip (18 entries; ZIP integrity PASS).
- **Verified:** nine JSON files parse; service worker and embedded app JavaScript syntax PASS.
- **Dataset:** 54 app families, 37 taxonomy nodes, 62 source rows, 12 integration patterns, 9 roadmap gates and 8 ideas.
- **Limitations:** curated seed, not exhaustive; browser E2E, physical device, public deployment and Airtable writes NOT RUN/BLOCKED.
- **Next gate:** refresh source and pricing evidence; add schema validation, browser accessibility/E2E and data freshness controls.

### JARYAN SxC — Semantic Compression & Carrier
- **Project ID:** SXC-ROOT
- **Role:** Independent research/engineering project; not a JARYAN runtime module.
- **Recovered:** JARYAN-SxC-Semantic-Compression-Carrier-v0.1.zip (12 entries; ZIP integrity PASS).
- **Status:** conceptual specification for EXACT, PERCEPTUAL and SEMANTIC_GENERATIVE modes; no production implementation or universal 1GB→1KB claim.
- **Next gate:** implement a deterministic text proof, publish benchmark assumptions and reconstruction verification before any integration proposal.

### Experience Kit — Beta/Gamma source lineage
- **Project ID:** EXP-KIT-ROOT
- **Role:** Independent local-first capture and knowledge product.
- **Recovered:** 04_EXPERIENCE_KIT.zip (105 entries; outer and four nested ZIPs integrity PASS).
- **Static verification:** seven JavaScript files syntax PASS; two Android manifests XML PASS; four PWA/package JSON files parse PASS.
- **Gamma backend:** compileall PASS; test_gamma.py PASS; test_v09.py PASS; end_to_end.py timed out (BLOCKED/TIMEOUT).
- **Release status:** Gamma source bundle is a handoff candidate; APK build and Xiaomi device QA NOT RUN; release gate remains closed.
- **Next gate:** run Android build, actual file/camera/microphone/notification/persistence/backup tests on target hardware; resolve end-to-end timeout.

### HCE Master Package v2.1.0
- **Artifact ID:** HCE-PACKAGE-2.1.0
- **Role:** HCE documentation, skill and enforcement starter.
- **Recovered:** HCE_Master_Package_v2.1.0.zip (12 entries; ZIP integrity PASS).
- **Verified:** 11/11 manifest SHA-256 values match.
- **Limitations:** placeholder scanner self-matches its own regex patterns; manifest checker expects a required_files format distinct from MANIFEST.json; package explicitly says it is not installed or benchmarked.
- **Next gate:** exclude scanner self-source, add schema validator and project-specific build/test gates.

### Partial pilot bundles
- **Artifact IDs:** JRY-PILOT-DATA-INFRA-0.2 and JRY-PILOT-KNOWLEDGE-LANGUAGE-0.2
- **State:** each ZIP integrity PASS; each manifest explicitly labels PARTIAL_PILOT; do not describe as complete products.
