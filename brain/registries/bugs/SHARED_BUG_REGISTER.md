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
