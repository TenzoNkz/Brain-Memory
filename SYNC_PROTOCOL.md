# Cross-Repository Brain Sync Protocol

## 1. Canonical ownership

Tenzo Brain-Memory owns reusable cross-project rules and lessons. Each project repository owns its own product and implementation truth.

Examples:
- The Brain may own a reusable code-review method; JE X FYZ owns its Flutter, BLE/P1 and OTA contracts; LOGOS S10 owns its ESP32-S3, Peltier, power, thermal and coolant contracts.
- The Brain may own a generic checkpoint pattern; each project owns its active checkpoint and task IDs.
- The Brain may own a generic evidence vocabulary; each project records its own source SHAs, test results, measurements and safety evidence.

A global summary must not replace the original project record.

## 2. Initial adoption pattern

Each project repository should eventually contain a small Brain integration pointer (for example, BRAIN_MEMORY.md) that records:
- canonical Brain repository: TenzoNkz/Brain-Memory;
- consumed Brain commit SHA or release tag;
- applicable global files/sections;
- project-local profile and authority links;
- date of last reconciliation;
- known adoption gaps.

**Initial adoption verified 2026-11-30:** both JE X FYZ and LOGOS S10 now contain a root `BRAIN_MEMORY.md` pointer pinned to policy revision `a4a96884bec9964010686cbc16d87afaac218c7e`. Their local two-mode single-conversation instructions, starter prompts, memory indexes and navigation have been reconciled. Exact final repository commits and Documentation Validation evidence are recorded in `PROJECTS/ADOPTION_MATRIX.md`. This confirms governance/documentation adoption, not automatic background synchronization or plugin installation.

## 3. Update flow

1. Inspect the live project repository and identify a reusable change or discovery.
2. Decide whether it is truly cross-project or project-local.
3. If reusable, record the distilled rule in the relevant Brain file with provenance.
4. Commit and verify the Brain update.
5. For each affected project, prepare a scoped adoption change. Do not assume that editing the Brain automatically updates another repository.
6. Pin the reviewed global policy revision in the project's integration pointer and update local instructions only where required. Metadata-only Brain closeout commits do not alter the adopted policy revision; changes to reusable rules or registries require a new review and adoption.
7. Re-run applicable documentation, link, inventory and workflow checks. Record exact results and commit SHAs.
8. Refresh the project's local memory and the Brain changelog as applicable.

## 4. New repository onboarding

For every new repository:
- Register the canonical repository name, default branch, purpose and project owner.
- Read its live README, master instructions, memory index, project state and relevant security/safety documents.
- Map App and Firmware source boundaries before permitting Diskusi direct edits.
- Import reusable Brain rules and adapt them to the project's framework, hardware, safety profile and release model.
- Add the project's Brain integration pointer with a pinned commit.
- Record incomplete adoption openly; do not imply automatic intelligence or synchronization.

## 5. Contribution back to the Brain

A project may contribute a global improvement when:
- the problem and source evidence are identifiable;
- the proposed lesson is not dependent on one project's product assumptions;
- its general applicability is explained;
- conflicting project constraints are considered;
- the owner decision or approval status is recorded.

Do not promote an unverified hypothesis into a universal rule. Keep project-specific lessons in the project profile or link to their canonical records.


## 6. Shared bug intelligence is a cross-body responsibility

When a bug, vulnerability, regression or failure mechanism is found:
1. Record it in `BUGS/SHARED_BUG_REGISTER.md` with exact component/version, source path, commit, evidence and severity.
2. Assign GLOBAL_REQUIRED, REQUIRED_IF_AFFECTED, PROJECT_LOCAL, NOT_APPLICABLE or UNVERIFIED.
3. Require every potentially affected body to inspect its exposure.
4. Require affected bodies to remediate and record exact validation; unaffected bodies record the technical reason and evidence.
5. Close the global finding only after all applicable bodies are resolved.

A similar-looking stack is not proof that two bodies share the same bug. Never copy a fix without reviewing the target project's architecture and tests.

## 7. Shared tool and plugin intelligence

All tools and plugins discovered in a body must be evaluated for the other compatible bodies and recorded in `TOOLS/TOOL_PLUGIN_REGISTRY.md`. Include official source, immutable pin/version, license, security, data/permission implications, compatibility, actual install state and required adoption action.

GLOBAL_REQUIRED items must be adopted or carry a concrete blocker in every compatible body. RECOMMENDED items must be evaluated by every body. PROJECT_LOCAL tools remain scoped to their originating body. A registry entry does not prove installation or account connection.

## 8. One common minimum, local safety authority

Every body inherits `CORE/SHARED_ENGINEERING_STANDARDS.md`, but its local requirements, safety contracts, source, tests and physical evidence remain authoritative. A stricter project-specific safety rule is never weakened by global standardization.


## 9. Current initial adoption baseline — 2026-11-30

- Global policy revision adopted by both bodies: `a4a96884bec9964010686cbc16d87afaac218c7e`.
- JE X FYZ final body commit: `79afa0ee66863045c617781d8b5e784d04b67aad`; exact-SHA Documentation Validation run `46310241970`, job `141494757098`, SUCCESS.
- LOGOS S10 final body commit: `a6067125a9495eef0bf5e426d8bb19146bfecd5a`; exact-SHA Documentation Validation run `46310288786`, job `141494908126`, SUCCESS.
- The adopted policy is pinned at `a4a...`; the current Brain `main` may subsequently advance for adoption metadata without changing that policy content. Every project interaction must still compare live Brain `main` and inspect newer bug/tool/standards registry records.
- No universal bug was confirmed across both project bodies at the baseline. No `GLOBAL_REQUIRED` plugin install was approved or executed. All plugin/tool install and runtime claims remain evidence-gated.
