# ADR-0001: Modular Monolith as Default

- Status: PROPOSED
- Date: 2026-12-03

## Context
JARYAN requires multiple domains, workers, adapters, and clients, but premature microservices would add deployment, network, observability, and data-consistency overhead before domain boundaries are validated.

## Decision
Use a modular monolith with explicit domain/application/contracts boundaries as the default. Isolate edge workers or execution processes only where runtime or trust boundaries require it.

## Consequences
- Easier local-first packaging and mobile/low-resource workflows.
- Enforce module boundaries through contracts and tests.
- Revisit service extraction only with measured scaling, ownership, or fault-isolation evidence.

## Status note
This ADR is a proposed architecture decision and requires user review before canonical adoption.
