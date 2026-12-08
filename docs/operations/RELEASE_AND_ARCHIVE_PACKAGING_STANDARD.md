# Release and Archive Packaging Standard
**ID:** JRY-REL-PACK-001 · **Version:** 0.1.0

## Required archive layout
```
JARYAN-KNOWLEDGE-AND-PROJECT-BUNDLE/
├── README.md
├── MANIFEST.json
├── CHECKSUMS.sha256
├── CHANGELOG.md
├── docs/
├── schemas/
├── manifests/
├── graph/
├── tree/
├── source-register/
├── artifacts/
│   ├── source/
│   ├── prototypes/
│   ├── builds/
│   └── reports/
├── tests/
├── scripts/
└── evidence/
    ├── validation/
    ├── build/
    └── release/
```

## Archive rules
- Preserve original artifact names and directory structure where possible.
- Do not silently substitute summaries for original source.
- Include license and provenance for third-party code and assets.
- Exclude credentials, tokens, private keys, passwords, private account data and unrelated personal information.
- Include a manifest with source URI, source version, byte size, checksum, license, project ID, evidence class and inclusion decision.
- Include checksums for every file and verify them after archive creation.
- Include validator output, test output and known limitations.
- Keep generated indexes and vector embeddings marked as rebuildable derived data.
- Distinguish source, generated output, compiled binary and release artifact.

## Release gate
Archive creation: PASS only when archive opens and every member is listed.  
Integrity: PASS only when every checksum verifies.  
Coverage: PASS only when expected manifest items reconcile with included/excluded/blocked items.  
Security: PASS only when secret and sensitive-data scans pass.  
Build/test: separate states; never infer from archive integrity.  
Reproducibility: record exact commands, tool versions and environment.

## Deliverables planned for JARYAN
1. Knowledge-only archive.
2. Source-and-prototype archive with project boundaries.
3. Full release bundle containing the first version, current repository snapshot, evidence, schemas, indexes and checksums.
These can be separate ZIPs to keep downloads manageable and prevent mixing source with generated evidence.
