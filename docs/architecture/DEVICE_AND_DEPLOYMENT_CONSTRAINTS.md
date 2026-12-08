# Device and Deployment Constraints

**Status:** User-context constraints reported in prior project discussions; recheck before release decisions.

## Primary experience
- Android-first, mobile-capable workflow.
- Target devices discussed: Xiaomi/Redmi Note 13 Pro family; exact 4G/5G variant was not consistently confirmed.
- Android 16 / HyperOS context appeared in recent app metadata; verify actual target OS before build configuration.
- Low-resource assumptions: mobile-only execution may be necessary; avoid requiring a powerful workstation.
- Secondary hardware discussed: older low-resource Windows laptop and a slow 2-in-1 Windows tablet.

## Architectural consequences
- Keep the client lightweight.
- Prefer local persistence and resumable queues.
- Move heavy builds and workloads to explicitly authorized workers when needed.
- Provide exportable source/artifacts and a path that does not depend on a single cloud account.
- Do not require root or privileged Android access.
- Respect scoped storage, runtime permissions, background execution restrictions, and Android lifecycle.
- Test file picker, MIME handling, audio/video/image capture, persistence, restore, and permission denial on physical devices.

## Cloud and vendor constraints
- Local-first and self-hostable are preferred.
- External model/provider use may be allowed through replaceable adapters.
- Do not provision Supabase Cloud or other paid cloud infrastructure without explicit approval.
- Avoid silent Google account/service dependencies where a portable alternative is feasible.
- GitHub/Vercel/Lovable/Render/Airtable are possible tools, not assumed mandatory dependencies.

## Release gate
A web preview or desktop test does not prove Android readiness. Require a signed APK/AAB build record, install evidence, permission-flow tests, offline tests, and physical-device acceptance before declaring Android release readiness.
