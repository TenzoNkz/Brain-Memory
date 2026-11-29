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

The integration pointer is not yet installed in JE X FYZ or LOGOS S10. Do not claim either repository consumes a particular Brain revision until the pointer and any required local policy adaptations have been committed and verified.

## 3. Update flow

1. Inspect the live project repository and identify a reusable change or discovery.
2. Decide whether it is truly cross-project or project-local.
3. If reusable, record the distilled rule in the relevant Brain file with provenance.
4. Commit and verify the Brain update.
5. For each affected project, prepare a scoped adoption change. Do not assume that editing the Brain automatically updates another repository.
6. Pin the adopted Brain commit in the project's integration pointer and update local instructions only where required.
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
