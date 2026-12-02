# Project Passports and Portfolio Boundaries
**ID:** JRY-PORTFOLIO-PASSPORTS-001 · **Version:** 0.1.0

## Portfolio policy
A project passport is the identity record for one project. It prevents names, source repositories, artifacts and historical claims from being conflated. The entries below are discovery-level records, not implementation certification.

### JARYAN V8 — Universal Workbench
- **Project ID:** JRY-PROJ-001
- **Role:** Canonical JARYAN product direction.
- **Mission:** Convert selected intent into verified, reusable outcomes.
- **Core capabilities:** Work Units, knowledge infrastructure, capability execution, evidence and handoff.
- **Repository observed:** `metsam-mastem/-JRYAN` (public documentation repo, runtime identity unresolved).
- **State:** Charter/knowledge base in progress; runtime completeness not established.
- **Next proof:** Complete one vertical Work Unit and validate the resulting package.

### JARYAN ZERO
- **Project ID:** JRY-PROJ-002
- **Role:** Mobile prototype / early workbench validation.
- **Reported features:** Add Idea, Reload persistence, Create Project, next action, search/filter, JSON export/restore.
- **Evidence class:** REPORTED from prior project context; historical tests not rerun here.
- **Next proof:** Recover exact source bundle, inspect code and manifests, rerun install and acceptance on target Android device.

### JARYAN 3D Workbench
- **Project ID:** JRY-PROJ-003
- **Role:** Asset-to-scene inspection capability prototype.
- **Evidence:** Acceptance report lists source-level structural inspector and tests; browser/WebGL QA NOT RUN; Khronos validation NOT RUN; CAD fidelity BLOCKED.
- **Boundary:** Not equivalent to the whole JARYAN Workbench.
- **Next proof:** Inspect archive, run unit/CLI tests, validate GLB with official validator, browser smoke test.

### Character Studio Lab
- **Project ID:** JRY-PROJ-004
- **Role:** Character/creative tooling prototype.
- **Evidence:** Four named ZIP artifacts and SHA-256 values found in library.
- **State:** Package bytes not inspected in this pass; hashes are historical index values, not revalidated.
- **Next proof:** Materialize each archive, inspect file tree, malware/secret scan, hash verification, license and build review.

### FileForge
- **Project ID:** JRY-PROJ-005
- **Role:** File processing / artifact pipeline candidate.
- **Evidence:** `jaryan_fileforge.py` source previously inspected; current execution and package not verified.
- **Next proof:** Retrieve exact source and tests; inspect security, file handling, CLI and packaging.

### SAEQE
- **Project ID:** SAEQE-ROOT
- **Role:** Independent project stream.
- **Boundary:** No integration edge approved.
- **Next proof:** Maintain separate charter and repository identity.

### MESHFORGE
- **Project ID:** MESHFORGE-ROOT
- **Role:** Separate local MVP / platform stream identified in gate review.
- **Boundary:** Not part of JARYAN runtime by default.
- **State:** Gate review reports partial local MVP; no universal release claim.

## Passport update requirements
Update a passport only with source-backed changes. Include repository, artifact, version, owner, dependencies, license, status, tests, known limitations and next acceptance gate.
