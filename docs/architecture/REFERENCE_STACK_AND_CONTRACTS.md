# Layered Reference Stack and Contracts

Status: Research/architecture reference; implementation choices remain open.

## Bottom-up stack
- L0 Physical substrate: CPU/GPU/NPU, RAM, storage, network, sensors, power and thermal envelope.
- L1 Firmware and boot: UEFI/ACPI or board-specific boot, secure boot, watchdog and telemetry.
- L2 Kernel/drivers: Linux/Android/Windows driver surfaces, IOMMU, device interfaces and hardware runtime.
- L3 Host OS/system image: candidate systems selected by device support and reproducibility.
- L4 Isolation/resource plane: services, cgroups, namespaces, seccomp, AppArmor/SELinux, rootless containers, VMs and quotas.
- L5 Model runtime fabric: replaceable local inference engines and external model APIs.
- L6 Agent harness: planner, tool registry, model router, memory, checkpoints, policy, approvals, verifier, event log and recovery.
- L7 Application intelligence: source/docs ingestion, API/UI inspection, static/dynamic analysis and capability extraction.
- L8 Workflow compiler: translate intent into a dependency graph of capabilities and execution paths.
- L9 Device mesh: Android, desktop, browser, USB, local network, sensors and optional remote compute nodes.
- L10 Experience layer: chat/voice, workspace, task panels, dashboards and optional advanced visual environments.

## Core contracts
- Hardware Capability Contract: device identity, drivers, supported operations, performance envelope, power/thermal state and access policy.
- Module Manifest: ID, version, hash, license, dependencies, target architecture, lifecycle hooks, permissions, resource envelope, health check and rollback.
- Model Backend Contract: API surface, modalities, context length, quantization, accelerator, memory use, concurrency and health.
- Agent Tool Contract: input/output schema, side effects, permission ceiling, idempotency, timeout, audit fields and verification.
- Workflow Contract: trigger, inputs, capability graph, checkpoints, approvals, outputs, verification, recovery and provenance.
- Device Adapter Contract: transport, pairing/trust, capabilities, permissions, connection state, telemetry and revocation.

## Plane separation
- Data plane: files, tensors, telemetry and task artifacts.
- Control plane: policy, scheduling, module lifecycle, model routing and workflow execution.
- Management plane: inventory, updates, health, evidence, logs, backup and administration.
- Experience plane: user-facing surfaces independent from data/control contracts.

## Package semantics
A ZIP or other archive is only a distribution envelope, not a security boundary. A package manifest should include signatures, content hashes, SBOM, license metadata, dependency graph, target architecture, minimum core version, permissions, install/upgrade/remove/rollback behavior, resource estimate, health checks and offline availability.

## Candidate module boundaries
Core runtime, hardware inventory, device broker, package manager, model router, inference backends, agent runtime, policy engine, knowledge index, software inspector, workflow compiler, UI composer and device adapters.

Do not turn this entire stack into services prematurely. Start with contracts and modules in a modular monolith; isolate only where trust, runtime, or device boundaries require it.
