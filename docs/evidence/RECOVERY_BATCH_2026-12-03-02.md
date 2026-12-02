# Recovery Batch 02 — 2026-12-03
**Record:** JRY-EV-RECOVERY-002 · **Status:** PARTIAL · **Purpose:** Extend source recovery and executable evidence without collapsing separate product identities.

## Newly recovered raw archives
### DØP / JARYAN liquid companion 0.1.1
- Archive: `DOP_JARYAN_0.1.1_SOURCE_HANDOFF.zip` (47,979 bytes; 34 entries).
- ZIP integrity: PASS.
- Source JavaScript syntax: PASS (`node --check src/app.js`).
- Browser smoke: PASS; 29/29 functional checks, 9 viewport widths (320–1365 px), no horizontal overflow, no console/page errors.
- Product status: browser prototype; chat is scripted; capture is page-session only; no live AI, persistent store, Experience Kit connection or Android APK/AAB.
- Integration contract: proposed only; no live Experience Kit adapter. DØP is documented as part of the JARYAN Experience Ecosystem, with Experience Kit as intended host.
- Evidence: README, PROJECT_MANIFEST.json, docs/PRODUCT_BRIEF.md, docs/ARCHITECTURE.md, docs/EXPERIENCE_KIT_CONTRACT.md, docs/ANDROID_HANDOFF.md, docs/TEST_REPORT_0.1.1.md and docs/ACCEPTANCE.md.

### JARYAN Multi-App Commander vertical slice 0.1.0
- Archive: `JARYAN_Multi_App_Commander_Vertical_Slice_0.1.0.zip` (77,961 bytes; 67 entries).
- ZIP integrity: PASS.
- Embedded V8 Master Integration Bundle verifier: PASS (43 files hashed; required files present; JSON parsed).
- Focused Commander core tests: PASS (12/12) using `PYTHONPATH=modules python -m unittest discover -s modules/multi_app_commander/tests -v`.
- Capabilities evidenced in source/tests: capability-based deterministic tool selection, local atomic JSON persistence, append/hash-chained evidence ledger, tamper detection, L0/L1/L2 approval scope, hard denial of Supabase Cloud.
- Boundary: no automatic external writes, Git push/merge, deployment, cloud DB mutation or remote Codex execution. Airtable receipt is a historical read-back artifact, not proof of continuous synchronization.
- Important distinction: a first test invocation without `PYTHONPATH=modules` failed import discovery; rerun with the documented package path passed. Record the successful exact command, not the failed invocation as a product defect.

## Discovered by Library metadata / text search; raw bytes not obtained
### JARYAN Independence Core v0.2 Hardened Bundle
- Library artifact identified and indexed content inspected.
- Product promise: provider-neutral local workspace; capability first, provider optional; local-first routing; replaceable Git/AI/MCP providers; user-owned export/import.
- Security design includes sandboxed filesystem root, fixed-argument process invocation, approval gates, loopback-only API, request limits, secret redaction and adapter isolation.
- Roadmap includes BANKE persistence, provider SDK, local SRE and multi-device.
- Raw ZIP materialization was denied; no fresh execution or archive integrity claim is made in this batch.

### JARYAN Enterprise Fusion v0.4.0
- Library artifact identified and README/architecture/SAT/MCE manifests indexed.
- Described as a local-first modular monolith with React RTL UI, IndexedDB/outbox/checkpoints, adapter boundaries, API/backend, portable OfflineHub companion, local vault and policy controls.
- SAT/MCE identifies production gates still open: real IAM/OIDC/WebAuthn, complete tenant/object authorization, DAST, SIEM, multi-user conflict resolution, load/soak and production backup/restore.
- Its manifest explicitly lists required gates and unverified gates. Do not equate its “commercial-ready-platform-prototype” label with production approval.
- Raw ZIP materialization was denied; no fresh build/test or ZIP integrity claim is made.

### JARYAN V8 Universal Workbench 8.0.0
- Library metadata confirms an artifact with this title and size 129,047 bytes.
- Raw-byte materialization was denied; contents, checksums, source equivalence and release state remain UNKNOWN.
- Do not infer it supersedes 0.1.0 or any other V8 package until its contents and provenance are inspected.

## Portfolio interpretation
- DØP is a JARYAN experience-companion prototype with a proposed Experience Kit boundary.
- Multi-App Commander is a separately packaged V8 module/vertical slice; its own decision log says the canonical V8 repository was not identified at that checkpoint.
- Independence Core is a provider-neutral execution/runtime branch candidate; it requires explicit owner decision before being declared the canonical runtime.
- Enterprise Fusion is a separate organization/workflow platform prototype within the JARYAN family; its code was not merged into the knowledge repository.
- Experience Kit remains a separate project/repository with its own Alpha/Beta/Gamma lineage. DØP's adapter is only a contract, not an integration.

## Outstanding source recovery
1. Obtain authorized raw-byte access to V8 8.0.0, Independence Core and Enterprise Fusion archives.
2. Inspect duplicate and later versions of Capture Workbench, Character Studio and DOP/JARYAN Android shells; compare manifests/checksums before superseding any artifact.
3. Inspect the 0.1.x → 0.8 hardening chain and record per-version deltas and exact test commands.
4. Reconcile local Git snapshot, Canonical Repository Staging and live GitHub repository identity.
5. Keep private credentials, account recovery records, and unrelated projects outside the public repository.
