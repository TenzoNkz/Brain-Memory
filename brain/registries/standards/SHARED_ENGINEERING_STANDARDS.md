# Shared Engineering Standards

These are the cross-project minimum standards for registered Tenzo repositories. Project-specific requirements and stricter safety controls remain authoritative.

## 1. Repository-first truth
Inspect the live branch, commit, tree, source, configuration, tests and workflow before making claims. Stale prompts, memory summaries and chat recollection are navigation aids, not implementation evidence.

## 2. Minimal-correct / anti-AI-slop
- Solve the demonstrated problem with the smallest maintainable change.
- Avoid unnecessary abstractions, dependencies, duplicated frameworks, generated filler and speculative features.
- Preserve product identity, existing architecture and owner-approved contracts.
- Prefer measurable acceptance criteria and evidence over aesthetic claims or vague "best practices".

## 3. Risk-adaptive review
Scale review depth to failure impact. Hardware, power, thermal, physical safety, security, authentication, firmware, release and migration work requires deeper analysis and fail-closed gates than low-risk documentation changes.

## 4. One canonical owner per fact
Project-local requirements, source behavior, hardware identity and validation evidence belong in the owning project repository. Brain-Memory stores distilled reusable lessons and links to local evidence. Avoid duplicate competing truth.

## 5. Bounded execution
Every execution task specifies one repository, objective, base SHA, exact allowed paths, exclusions, invariants, dependencies, acceptance criteria, required evidence and stop conditions. One Eksekusi command consumes one task only.

## 6. Evidence integrity
Distinguish owner-reported, source-inspected, datasheet-verified, static-checked, test-verified, CI-verified, build-verified and bench-verified evidence. A tool being listed is not installed; a workflow being defined is not passed; a compile is not physical validation.

## 7. Memory continuity
Record durable owner decisions, bugs, discoveries, rejected options, tool choices and blockers in canonical files. Keep checkpoints concise and current; preserve historical evidence in append-only logs or archives. Do not dump raw transcripts.

## 8. Shared bug intelligence
A meaningful bug triggers an applicability review across every body that may share the affected component, dependency, protocol or workflow. Applicable bodies must remediate; unaffected bodies must record why. No blanket copy/paste fix.

## 9. Shared tool/plugin management
A useful plugin discovered in one project must be evaluated by all other compatible projects. GLOBAL_REQUIRED tools must be adopted or blocked with evidence; RECOMMENDED tools must be evaluated. Compatibility, license, security, version pin and actual installation evidence are mandatory.

## 10. Tests and CI
Inspect workflow triggers, path filters, permissions and commands. Verify terminal results on the exact commit SHA. Report skipped, untriggered, blocked and not-run checks distinctly. Never rerun blindly.

## 11. Security and physical safety
Use least privilege, immutable dependency/action pins where practical, no secret leakage and explicit production/release gates. Software checks never prove electrical, thermal, mechanical or physical safety.

## 12. Change review and read-back
Re-fetch target SHA before writing, serialize changes to shared main, review the complete diff, preserve history and read back every changed file and final commit. Update the local inventory and canonical changelog.

## 13. Android/mobile companion-App framework baseline

- Flutter is the default and required framework for Android/mobile companion Apps in all registered Child repositories.
- A non-Flutter framework requires explicit owner approval and a documented project-local exception that records the product need, rationale, trade-offs and compatibility evidence. A framework choice is not inferred from a legacy implementation or stale profile.
- Pin Flutter/Dart SDK and package versions in each project and verify compatibility locally. The global rule does not prescribe one universal SDK/package version.
- This standard does not convert Firmware, embedded display drivers, desktop/web interfaces or other non-mobile components to Flutter. Required platform-native interop remains allowed when it is part of a Flutter App's scoped implementation.
- App implementation, App-owned tests, assets, Android runner/configuration, dependencies and authorized build/QC belong to the Child's Eksekusi Build App! lane and BUILD_APP_TASK. Firmware and explicitly assigned repository-Code implementation belong to Eksekusi Code Full! and CODE_WORK_PACKAGE. The slots remain separate.
- Shared Flutter engineering practices do not transfer another project's product UI, BLE/protocol, hardware, localization, persistence, release or safety assumptions. Local requirements and stricter safety constraints remain authoritative.


## 14. Ten-prompt conversation lifecycle

- Apply a maximum of 10 owner/user messages to every Parent or Child conversation. The counter is per actual subchat, not per repo or work package.
- Increment once per separately submitted user message. Multiple tasks in one message remain one count. Assistant messages and tool operations are excluded.
- The first user message containing a new conversation's transfer starter is 1/10.
- Show `PROMPT n/10 — STATUS` at the end of every assistant response: 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED.
- Prompt 8 warns; prompt 9 creates the complete Transfer Prompt; prompt 10 closes the current bounded request and hands off without starting another scope.
- Preserve exact source count, repository state, task slots, blockers, evidence and next authorized action in the transfer. Reset the counter to 1/10 only in the new conversation.
- If the count is not verifiable, label it UNVERIFIED. Never fabricate a counter.
- This is a workflow safeguard against uncontrolled context growth, not a technical guarantee against client lag, stalls or force-closes.

## 15. Parent dedicated conversations and durable response memory

- Brain-Memory has exactly two separate Parent conversations: `Diskusi!` and `Eksekusi!`. They each use a complete independent starter and a separate 10-message counter; a command is not a mode switch inside one chat.
- Parent Diskusi writes durable planning state only inside the bounded Parent Diskusi save-state region of `brain/operations/CHAT_TRANSFER.md` and the matching `brain/operations/00_WORK_STATUS.md` snapshot.
- Parent Eksekusi consumes one READY package at a time and writes only its exact allowlist. Each package includes the active execution checkpoint in `brain/operations/CHAT_TRANSFER.md` and matching `brain/operations/00_WORK_STATUS.md` as mandatory per-answer persistence paths.
- Before each user-facing response, each Parent conversation commits and verifies a concise outcome/state note in its assigned checkpoint and status. Notes retain decisions, source SHAs, commits, task state, evidence, blockers, counter and next action—not private reasoning or verbatim transcripts.
- If a required persistence path is not in the READY package, Eksekusi stops for an explicit scope amendment. If write/read-back fails, report `NOT SAVED` and do not imply durable continuity.
- Parent Diskusi and Eksekusi counters never increment one another. Their genuinely new starter messages each begin at 1/10. Every Child retains its own local three-conversation topology and counters.
- Transfer is explicit: Diskusi prepares READY package; the owner starts the distinct Eksekusi conversation using its full starter; Eksekusi reloads live state and executes; closeout is saved before handoff.

## 14. Shared-team execution contract — DEC-BRAIN-017

All Child roles read the full repository. Diskusi writes canonical decisions, checkpoints, status/memory and approved task packets only. Code Full implements its task-scoped CODE_WORK_PACKAGE. Build App executes BUILD_APP_TASK and may make minimum build-blocking repairs only within explicit REPAIR_ALLOWLIST paths and operations; the default MAX_REPAIR_CYCLES is three. A Parent READY package is the single authorization for its exact enumerated operations across named repositories; no duplicate Child approval is required. Every repository still receives its own commit, exact-SHA validation and read-back.

Build App may not add features, reinterpret requirements, weaken tests, change dependencies/lockfiles, Firmware, secrets, token permissions, production/release/signing, hardware or physical state without a separate explicit authorization. Preserve all completed task records and historical evidence.

## DEC-BRAIN-019 execution-contract standard

Use the Parent-as-team authority model: (1) Parent Diskusi is global discussion/research with role-relevant cross-repository READ/WRITE and no folder deny-list; (2) Parent Eksekusi is the coordinated equivalent of Child Code Full and Child Build App for exact READY Parent paths, phases and operations and may perform source validation, App build/QC and artifact verification when explicitly listed; (3) Child Build App remains available for Child-local work outside the Parent package and may make only task-declared minimum repairs through WRITE_OBJECTIVE/WRITE_SCOPE. Parent App/build phases must name source provenance, workflow/trigger, artifact gates, repair scope and stop conditions. WRITE_SCOPE must be NONE or exact path/operation entries, never a wildcard. NONE requires MAX_REPAIR_CYCLES=0; non-empty scope requires a declared 1–3 cap, default 3, with retries only when IN_PROGRESS and justified by exact failing-step evidence. Workflows verify full changed-path diffs and repair markers. These role capabilities never authorize unlisted paths, feature changes, dependencies/lockfiles, Firmware, signing/secrets, release, production or physical operations.


## Standard Child App delivery and repair lifecycle — DEC-BRAIN-021

Every registered Child follows the same delivery sequence while preserving its own product, toolchain and release requirements:

`Diskusi → CODE_WORK_PACKAGE → Code Full → exact-SHA Source Validation → Child Build App → non-publishing APK/artifact QC → separately authorized Release`.

The three Child conversations remain separate and independently limited to 10 owner/user messages each: `Diskusi!`, `Eksekusi Code Full!`, `Eksekusi Build App!`. There is no fourth Release chat.

Code Full source commits may trigger source-quality CI only. Build App's initial run requires its exact READY task plus owner-authored issue or owner-only workflow_dispatch. Build App may repair an observed task-relevant App source/test/build-configuration failure only within exact task WRITE_OBJECTIVE and WRITE_SCOPE. A valid repair requires same task IN_PROGRESS, recorded failing run/job/step, retry YES, unique task marker, full diff validation and a maximum of three task-declared repair/revalidation cycles (1–3). WRITE_SCOPE=NONE is run-only and has zero cycles. One cycle may repair multiple related in-scope failures before full revalidation.

No ordinary push may start a Build App run or publish a release. Release is a later explicit owner-authorized stage in the existing Child Build App chat, bound to the completed APK's exact source/artifact identity, version/tag, channel, notes and signing/permission gates. Project-specific release workflows remain local. Never invent release credentials or product/hardware assumptions.
