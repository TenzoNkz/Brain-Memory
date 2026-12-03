# Shared Bug and Vulnerability Register

This is the global index of defects and failure mechanisms that may affect more than one registered repository. Detailed diagnosis, source evidence, remediation and test output remain in each affected project's canonical repository.

## Applicability classifications

| Classification | Required action |
|---|---|
| GLOBAL_REQUIRED | The same defect/exposure is confirmed across all compatible registered bodies. Each compatible body must adopt the mitigation. |
| REQUIRED_IF_AFFECTED | Each body must inspect its exposure. Affected bodies must remediate; unaffected bodies must record evidence for NOT_APPLICABLE. |
| PROJECT_LOCAL | The issue is specific to one project. Keep the complete record locally and link it here when it teaches a reusable lesson. |
| NOT_APPLICABLE | The body is demonstrably unaffected or incompatible. Record the technical reason and source evidence. |
| UNVERIFIED | Evidence is insufficient. Do not prescribe a universal fix. |

## Record requirements

Each record must contain a stable ID, first-discovered project, exact affected component/dependency and version, source commit/path, reproduction or proof, severity, confidence, applicability per project, required action, owner decision where needed, remediation commits, test/CI evidence and residual risk.

A bug discovered in one repository triggers a documented impact assessment for every body that could share the component, dependency, workflow or pattern. Do not assume that the other repository has the same bug merely because it uses a similar stack.

## Active global findings

No cross-project defect has been confirmed at the initial shared-brain adoption baseline.

## Project-local sources requiring separate treatment

| Source | Initial classification | Reuse rule |
|---|---|---|
| JE X FYZ OTA regression/protection records | PROJECT_LOCAL | Preserve the JE-specific protocol and security invariants. Evaluate general OTA/release lessons only; do not import JE OTA behavior into LOGOS. |
| LOGOS S10 power, thermal, coolant and GPIO risk records | PROJECT_LOCAL | Preserve LOGOS-specific electrical and physical safety constraints. General risk-analysis methods may be promoted; circuit assumptions may not. |

## Resolution rule

A finding is not globally closed until every applicable body has a verified fix or a documented evidence-backed NOT_APPLICABLE disposition. Link exact local commits and verification evidence. A global registry update alone is not a fix.

## BUG-BRAIN-017 — Contradictory active Child lane permissions

- Status: RESOLVED BY DEC-BRAIN-017.
- Class: Governance / task-dispatch consistency.
- Symptom: Child policies, manifests, starters and task templates simultaneously described full task-scoped access and universal Build App read-only/path-lock rules, causing duplicate approvals and non-executable repair handoffs.
- Root cause: Later role-specific clauses were not reconciled when the Parent authority model was updated.
- Resolution: One Parent-owned decision now defines full-repository read, Diskusi decision/memory/task-packet writes, Code Full task-scoped implementation and Build App repair only through exact REPAIR_ALLOWLIST paths/operations with a default three-cycle cap.
- Applicability: JE X FYZ and LOGOS S10; all future registered Children after compatibility assessment.
- Safety: No path or high-impact action is implicitly granted. Production, signing/secrets, permission escalation, Firmware, device and physical actions remain separately gated.

## DEC-BRAIN-019 — stale Build App permission-model conflict — resolved by canonical role/task schema

- Status: RESOLVED BY DEC-BRAIN-019 adoption; Child policy/checker/workflow alignment is in progress under `BRAIN-GLOBAL-CHILD-EXECUTION-RESET-001`.
- Symptom: Parent starter/AGENTS and Child local policy documents retained universal Build App read-only clauses while the Parent owner decision and active task templates described task-scoped repair writes. Conflicting active authority caused execution preflight stops and unclear handoffs.
- Resolution: Parent Diskusi is global Child-Diskusi equivalent with role-relevant READ/WRITE; Parent Eksekusi is global Child Code Full and must not perform App build operations; Child Build App remains Child-local and may commit only minimum evidence-led repairs defined by exact WRITE_OBJECTIVE/WRITE_SCOPE in its BUILD_APP_TASK. WRITE_SCOPE=NONE is run-only; non-empty scope requires an explicit path/operation list, retry cap and complete workflow diff checks.
- Applicability: Brain-Memory, JE X FYZ and LOGOS S10; preserve project-specific App/Firmware, BLE/P1, OTA, electrical/thermal, release, security and physical safety constraints.
- Evidence: OWNER-DECIDED / SOURCE-INSPECTED — DEC-BRAIN-019 in `DECISION_LOG.md` and package v2; exact adoption commits and CI are added after each repository validates.
