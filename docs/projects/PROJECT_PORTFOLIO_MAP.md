# Project Portfolio Map — Curated Context

**Important:** This is a context map, not an instruction to merge these projects into JARYAN. Each project keeps its own identity and repository unless explicitly changed.

## JARYAN V8
- Direction: Universal Workbench; canonical JARYAN product.
- Core themes: local-first, Android-first experience, capability contracts, provider independence, BANKE knowledge layer, AIR experience layer, HCE evidence and governance.
- Recent design direction: Capability & Execution Loop integrated as a capability.
- Known constraints: low-resource Android/mobile-first workflow; avoid unnecessary Google/cloud lock-in; no Supabase Cloud without approval; no root or sandbox bypass.
- Status: product direction known; target architecture is not equivalent to fully implemented product.

## BANKE
- Role: living, versioned knowledge/memory/indexing/provenance/standards layer.
- Must connect knowledge to retrieval, decisions, execution, status, and reuse; not become an unstructured idea warehouse.
- Keep concept/layer boundary; do not assume a separate deployed service.

## AIR
- Role: interaction and experience layer; Android-first workbench and user-facing surfaces.
- Specific implementation status requires repository/device evidence.

## Experience Kit
- Android knowledge/experience capture system.
- Proposed flow: Capture → Raw Vault → Draft → Review → Experience → Search/Relations/Timeline/Audit/Sync/Export.
- Experience Card fields: what, why, how, who, where, when.
- Prior handoff reported Alpha/Beta builds and installation on Xiaomi; media input/permissions/file chooser issues remained. These are historical reports, not independently re-tested.

## JARYAN Project Handbook
- AppDeploy deployment was reported READY in an October 2026 deployment note.
- Local prototype and hosted OCR service have distinct capability boundaries.
- OCR output is a draft and requires human review; QR should carry identifier metadata only, not confidential form content.
- Handbook gate report listed several browser/device/restore/QR tests as NOT RUN; JSON schema parsing PASS.
- Verify current deployment and source before relying on old status.

## JARYAN FORGE / Full-Stack Agent Operating System
- Architecture proposal for local-first product engineering environment.
- Layers included AIR experience, Intent Compiler, Orchestration Kernel, Capability Graph, BANKE Knowledge Core, Execution Fabric, HCE Verification, Reality Ledger, Portability.
- Modular monolith + edge workers preferred; Go vs TypeScript backend intentionally unresolved in the referenced blueprint.
- Authority tiers L0/L1/L2 and human approval for high-impact actions.
- This is a proposal/reference document, not proof of full implementation.

## Material Processor V0.1 / Workshop
- Material processor concept for low-footprint modular home workshop use, initially plastic bottles and possible fiber/string output.
- Constraints included wet/dry separation, food/non-food separation, safety, modularity, low cost.
- Workshop business direction: convert available waste materials into repeatable, sellable products; avoid hobby-only output.
- Treat all build status and customer/revenue claims as historical reports unless current evidence is supplied.

## Creator / Marketplace ecosystem
- Concepts include handmade/art products, decorative goods, gadgets, apparel, food and services, used/refurbished/upcycled items, marketplace and gallery.
- Persian-first with multilingual expansion; Iranian payment/localization requirements were discussed.
- No assumption that this is integrated into JARYAN core.

## Other streams explicitly kept separate
- SAEQE Memory & Continuity (separate product stream; do not merge without explicit instruction).
- EKTA and Atomic-Z-Customi-Z (separate project identities; details require their own source packets).
- Idea-to-Project Engine / Media Adapter and Creative Media Engine: related design work, but integration requires an ADR and provenance review.
