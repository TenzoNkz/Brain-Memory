# Tenzo Engineering Brain — Global Authority

Status: initial global policy, established 2026-11-30 (Asia/Jakarta).

## 1. Purpose and authority

Tenzo Brain-Memory is the canonical global memory for reusable engineering methods, AI operating rules, repository governance patterns, cross-project decisions and verified lessons.

This document governs how the Brain itself operates and how reusable knowledge is represented. It does not replace the owner-approved requirements, safety rules, source code, configuration, tests, release records or evidence in an individual project repository.

### Authority order

1. The owner's latest explicit instruction, decision and authorization.
2. Live evidence from the relevant project repository: branch, source, configuration, tests, workflow definitions, Actions/jobs/logs, releases and physical/bench records where applicable.
3. The project's own canonical requirements, architecture, safety and decision documents.
4. This Brain's reusable policies, patterns and cross-project lessons.
5. Chat transcripts, assistant recollection and unverified summaries.

A global reusable guideline must never silently override a project-specific owner decision or safety constraint. When sources conflict, identify the conflict, preserve the more restrictive safety boundary, and request or record an explicit owner decision before changing the project authority.

## 2. One Brain, Multiple Bodies

The global Brain is independent of any single product repository.

- JE X FYZ is the initial source reference for repository governance, durable shared memory, task checkpoints, evidence discipline, workflow design, skills catalogues and engineering quality.
- LOGOS S10 inherits applicable process discipline but retains its own electrical, thermal, hydraulic, firmware, hardware and application requirements.
- Future repositories inherit the global core and add a project profile. They do not create a competing, isolated brain.
- A body may contribute a reusable improvement back to the Brain after its evidence and general applicability are reviewed.

This is knowledge reuse, not blind code duplication. Copy only a proven, reusable method; adapt interfaces and paths to the target repository; do not import another project's implementation, dependencies, pin maps, protocols, safety limits, product identity or release assumptions unless independently justified and approved.

## 3. Knowledge classes and evidence

Every meaningful memory record must distinguish facts from interpretations.

Use these evidence labels where applicable:

| Label | Meaning |
|---|---|
| OWNER-DECIDED | Explicit owner decision or requirement. |
| OWNER-REPORTED | Owner statement that has not been independently inspected. |
| SOURCE-INSPECTED | Directly observed in a named live repository file or source revision. |
| DATASHEET-VERIFIED | Verified against the exact manufacturer document for the exact part/revision. |
| STATIC-CHECKED | A named static check actually ran and its scope is known. |
| TEST-VERIFIED | A named test actually ran against an identified source revision. |
| CI-VERIFIED | A named CI workflow completed with a recorded terminal result on the exact commit SHA. |
| BUILD-VERIFIED | A stated build completed for an identified source/toolchain. |
| BENCH-VERIFIED | Physical measurement or bench test recorded with conditions and instrumentation. |
| HYPOTHESIS | A proposal, inference or candidate explanation that is not verified. |
| NOT-VERIFIED / NOT-RUN | Required evidence is absent or the check was not performed. |

A plan is not an implementation. A source inspection is not a runtime test. A passing documentation workflow is not an application build. A build is not a firmware flash. A flash is not a physical safety validation.

Never invent test results, commit hashes, hardware identities, measurements, workflow runs, tool availability or completion claims.

## 4. Durable memory rules

Record information when it changes future decisions or prevents repeated work, including:

- Owner-approved decisions, requirements, constraints and rejected alternatives.
- Reusable engineering patterns, review findings and confirmed failure mechanisms.
- Security, safety, reliability and quality lessons.
- Repository structure, source-of-truth rules and workflow improvements.
- Important task boundaries, blockers, dependencies and verified outcomes.
- Corrections to stale or contradictory memory.

Do not dump complete chat transcripts. Distill the durable conclusion, record its provenance, link to the owning project evidence and preserve uncertainty. Keep one canonical owner for each fact; update summaries and indexes rather than creating competing copies.

Never store credentials, passwords, access tokens, signing keys, private keys, personal secrets or unrelated sensitive data.

## 5. Engineering quality and anti-slop

All reusable engineering work should follow these rules:

- Minimal-correct change: solve the demonstrated problem without unrelated rewrites.
- Evidence-first: inspect the live target and relevant callers, configuration, tests and constraints before changing anything.
- No fabricated certainty: mark unknowns explicitly and preserve competing hypotheses until evidence resolves them.
- No speculative abstraction: do not add a framework, dependency, layer, generated code or generic architecture without a concrete need.
- No fake verification: report exactly what ran, what passed, what failed and what was not run.
- No scope drift: one bounded task must have an objective, allowed paths, exclusions, invariants, acceptance criteria and stop conditions.
- Regression awareness: inspect the complete diff and relevant neighboring behavior; test the narrowest meaningful scope and expand based on risk.
- Safety-first: electrical, thermal, mechanical, firmware, security and physical-operation risks require deeper evidence and fail-closed decisions.
- Traceability: link decisions and findings to source paths, commit SHAs, exact datasheets, logs or bench records.
- Maintainability: documentation and skills explain one canonical method instead of duplicating conflicting rule sets.

## 6. Shared-memory and source-control discipline

GitHub is the durable shared memory; private chat transcripts are not. A memory update is not complete until:

1. The destination file and current branch state are inspected.
2. The change is written to the canonical location.
3. The resulting commit is confirmed.
4. The exact changed content is fetched again and read-back is verified.
5. The index/changelog is updated when the structure or policy materially changes.

Before each write, re-fetch the live branch head and target file identity. Reconcile concurrent updates. Preserve history; do not force-push or rewrite commits. Serialize writes to a shared branch.

Status markers are event-driven snapshots, not heartbeats, locks or proof of a running process. Do not promise background synchronization.

## 7. Language policy

User-facing conversation is in clear standard Bahasa Indonesia unless the owner requests another language. Explanatory repository documentation is written in clear English, consistent with the inspected JE X FYZ and LOGOS S10 repository conventions. Keep identifiers, commands, code symbols, API names and quoted evidence in their conventional form.

## 8. Scope and project boundaries

This Brain can host reusable knowledge from multiple repositories, but each body remains responsible for its own product truth. Project profiles and source links are navigation aids, not alternate authorities.

When a new repository is introduced:
1. Register its canonical name, branch and purpose.
2. Identify its local master instructions, memory index and source-of-truth documents.
3. Identify protected App and Firmware source boundaries.
4. Import only reusable engineering rules and adapt them to the project's risk profile.
5. Pin the Brain revision consumed by that repository.
6. Record unresolved adoption work without claiming synchronization is complete.


## 9. Shared bug, tool and standards registries

The following files are mandatory global references for every registered body:
- `BUGS/SHARED_BUG_REGISTER.md` — defect applicability and cross-repository remediation tracking.
- `TOOLS/TOOL_PLUGIN_REGISTRY.md` — upstream provenance, immutable pins, licenses, security, compatibility and adoption evidence.
- `CORE/SHARED_ENGINEERING_STANDARDS.md` — common minimal-correct, anti-AI-slop, review, evidence, memory and security standards.
- `PROJECTS/ADOPTION_MATRIX.md` — per-body Brain pin, adoption status and outstanding compatibility gaps.

A meaningful bug discovered in one body must trigger an applicability review of all other bodies that may share its component, dependency, workflow or failure mechanism. A useful plugin/tool discovered in one body must be evaluated by all other bodies. GLOBAL_REQUIRED tools require adoption by every compatible body or an evidence-backed blocker; RECOMMENDED tools require a documented evaluation. Do not force incompatible technologies into a project.

## 10. No automatic propagation claim

The Brain is the canonical decision and reusable-knowledge source, but Git repositories remain separate. A new Brain commit does not update project bodies by itself. Every adoption must pin a Brain commit, make the required local change, verify read-back and record exact resulting project commits. Do not claim background or automatic synchronization unless tested automation is implemented.
