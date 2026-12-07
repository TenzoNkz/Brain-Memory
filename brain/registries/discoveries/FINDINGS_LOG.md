# Global Discoveries and Findings

This log records verified repository observations and reusable lessons. Dated snapshots must be refreshed before being treated as current operational state.

## FIND-BRAIN-001 — Brain-Memory starts as an empty global container

- Date observed: 2026-11-30 (Asia/Jakarta)
- Evidence class: SOURCE-INSPECTED
- Source: [TenzoNkz/Brain-Memory](https://github.com/TenzoNkz/Brain-Memory), main, initial commit c19c35a21468d45dac5f5005a92faca6754e1437.
- Finding: The repository was public, its default branch was main, and its initial tree contained only README.md with the title “Brain-Memory”.
- Reusable lesson: Establish the global authority, operating model, memory ownership and sync contract before adding project-specific content.
- Status: Initial foundation now recorded by the first Brain setup commit; re-fetch main to identify the new head.

## FIND-BRAIN-002 — JE X FYZ provides mature repository governance patterns

- Date observed: 2026-11-30 (Asia/Jakarta)
- Evidence class: SOURCE-INSPECTED
- Sources: JE X FYZ README.md, MASTER_PROMPT.md, MEMORY_INDEX.md, SKILLS_INDEX.md and 00_WORK_STATUS.md on main.
- Finding: JE X FYZ has a repository-first shared-memory model, one master operating authority, compact checkpoints, work-status/project-state/handover separation, explicit evidence classes, bounded command-only work-package dispatch, canonical document ownership, a tracked-file review register and reusable engineering skills.
- Additional observation: SKILLS_INDEX.md lists 16 project workflows and states that canonical .agents/skills definitions have byte-identical .github/skills compatibility mirrors.
- Reusable lesson: Extract the system's governance and engineering method, not the product's Flutter/ESP32-C3/BLE/OTA implementation.
- Time-sensitive snapshot: Its 2026-11-29 21:14 Asia/Jakarta status record says WAITING_OWNER, CODE_FULL workspace and no ready Code WP. It records main HEAD f164e4b836f0b097302e9346733053b6a8cb6969. This is a dated snapshot, not a live task authorization.

## FIND-BRAIN-003 — LOGOS S10 already adapts JE's process discipline

- Date observed: 2026-11-30 (Asia/Jakarta)
- Evidence class: SOURCE-INSPECTED
- Sources: LOGOS S10 README.md, REPOSITORY_GUIDE.md, MEMORY_INDEX.md, SKILLS_INDEX.md, MASTER_PROMPT.md and 00_WORK_STATUS.md on main.
- Finding: LOGOS explicitly names JE X FYZ as its primary reusable reference for repository governance, status lifecycle, memory ownership, bounded task dispatch, recovery, risk-adaptive review, validation and inventory discipline.
- Additional observation: LOGOS SKILLS_INDEX.md lists nine project-specific workflows. Its repository guide states the local technical and safety authorities remain LOGOS-specific.
- Reusable lesson: The global Brain should consolidate common methods once and keep each project's specialized skills and safety contracts local.

## FIND-BRAIN-004 — Existing project workspaces do not yet match the Brain two-mode model

- Date observed: 2026-11-30 (Asia/Jakarta)
- Evidence class: SOURCE-INSPECTED
- Sources: JE X FYZ README.md and MASTER_PROMPT.md; LOGOS S10 README.md and REPOSITORY_GUIDE.md.
- Finding: Both project repositories currently document three separate conversations/workspaces: Diskusi, Eksekusi Code and Eksekusi Build App.
- Consequence: Brain-Memory's two-mode, one-conversation operating model is not automatically active in either project repository.
- Required follow-up: A separate owner-scoped adoption task must reconcile the project Master Prompts, status/checkpoint schemas and starter prompts before changing the behavior of those project workspaces.

## FIND-BRAIN-005 — Permission-policy difference must be reconciled before source-repository edits

- Date observed: 2026-11-30 (Asia/Jakarta)
- Evidence class: SOURCE-INSPECTED + OWNER-DECIDED
- Sources: JE X FYZ MASTER_PROMPT.md section 2; LOGOS S10 MASTER_PROMPT.md and REPOSITORY_GUIDE.md; owner instruction recorded in DEC-BRAIN-003.
- Finding: The current JE Diskusi policy describes broad read-only limits over executable source, tests, configuration and workflows, while the owner's new Brain policy allows Diskusi to update non-App/non-Firmware files. LOGOS also relies on its local master policy for authorization.
- Consequence: The new permission model is recorded as the Brain target, but it must not be assumed to override the live master prompt inside a body repository. Until an explicit adoption commit reconciles each local policy, follow the more restrictive current local rule for that project's operations.
- Status: Adoption gap; not yet propagated.

## FIND-BRAIN-006 — LOGOS hardware facts require strict evidence separation

- Date observed: 2026-11-30 (Asia/Jakarta)
- Evidence class: SOURCE-INSPECTED
- Sources: LOGOS S10 README.md, active checkpoint section in CHAT_TRANSFER.md and hardware references linked by README.md.
- Finding: ESP32-S3 DevKitC-1 N16R8 and Peltier 12708 [12 V / 8 A] are owner-selected, while exact module/PCB and exact Peltier manufacturer/variant/datasheet verification remain pending. A native Kotlin/Compose application task is specified as a local simulator only, not hardware integration.
- Reusable lesson: Preserve the difference between owner selection, source inspection, exact datasheet verification, implementation, build evidence and physical validation. Do not promote a selected component or UI simulator into a verified physical system.


### FIND-BRAIN-004 resolution — 2026-11-30

- Status: RESOLVED — both bodies now use one continuing conversation with `Diskusi!` and `Eksekusi!`.
- JE X FYZ exact body commit: `79afa0ee66863045c617781d8b5e784d04b67aad`; run `46310241970` SUCCESS.
- LOGOS S10 exact body commit: `a6067125a9495eef0bf5e426d8bb19146bfecd5a`; run `46310288786` SUCCESS.
- Supersedes the original migration-gap statement above. Historic three-workspace references remain in dated audit logs only and do not govern current operation.

### FIND-BRAIN-005 resolution — 2026-11-30

- Status: RESOLVED — JE and LOGOS Master Prompts now allow Diskusi to directly maintain files outside App source and Firmware source; App/Firmware implementation is reserved for Eksekusi tasks.
- Both local starters, README/navigation and memory indexes were aligned to the shared permission model.
- Local project requirements and the stricter hardware/physical-safety controls remain authoritative.
- This resolution covers repository governance. It does not authorize source modifications or physical operations outside a bounded task.


## FIND-BRAIN-007 — Stale handover HEAD fields after status-only commits

- Date observed: 2026-11-30 (Asia/Jakarta)
- Evidence class: SOURCE-INSPECTED
- Severity: LOW — operational documentation drift; no source regression identified.
- Confidence: HIGH.
- Applicability: REQUIRED_IF_AFFECTED — both registered bodies are affected.
- JE X FYZ source: `TenzoNkz/JEXFYZ-App`, `main` HEAD `2e3b538e18dba5726e4e9686748fdd19a416daff`; `HANDOVER.md` blob `b5fccf8c980fd9c57cc691936e5dfccee0f8cc90` states current main HEAD `e01d938b00f3829b88092156a42395e7b64a4d58`. The live `00_WORK_STATUS.md` blob `7535120bb84fae98317d71e481621274dc991908` correctly distinguishes the validated governance/content commit `79afa0ee66863045c617781d8b5e784d04b67aad` from the later status-only main HEAD.
- LOGOS S10 source: `TenzoNkz/Logos-S10-App`, `main` HEAD `687eecbb38845917f1aa707d3a16166490e6158d`; `HANDOVER.md` blob `d5767614e34f03125a71fcd5715beb560973a1d0` states current main HEAD `bfcf343e2e163ae8dda759fafac9201d2e161951`. The live `00_WORK_STATUS.md` blob `805c165230ef56bb0c6ccbf34ef3c925e2da6348` correctly distinguishes the validated governance/content commit `a6067125a9495eef0bf5e426d8bb19146bfecd5a` from the later status-only main HEAD.
- Proof of drift: each recorded live HEAD is a status-only commit that changes only `00_WORK_STATUS.md`; the local Documentation Validation workflows exclude that path, so the successful validation remains correctly attached to the earlier content commit rather than the status-only HEAD.
- Finding: the `HANDOVER.md` current-HEAD labels are stale in both bodies. This is a handover refresh/wording issue, not evidence that the content validation failed or that product source changed.
- Required action: update or remove the stale current-HEAD fields in each handover; retain the exact validated content commit and CI run separately. Each body must read back its handover and confirm the current status marker.
- Status: OPEN — documentation-only adoption follow-up proposed; no project repository was modified during this audit.

## FIND-BRAIN-008 — JE X FYZ PROJECT_STATE retains superseded three-workspace wording

- Date observed: 2026-11-30 (Asia/Jakarta)
- Evidence class: SOURCE-INSPECTED
- Severity: LOW — current-state documentation consistency.
- Confidence: HIGH.
- Applicability: PROJECT_LOCAL — JE X FYZ only.
- Source: `TenzoNkz/JEXFYZ-App`, `main` HEAD `2e3b538e18dba5726e4e9686748fdd19a416daff`, `PROJECT_STATE.md` blob `c2d6e5bde966c3f86977c5e2430061695028705e`.
- Finding: `PROJECT_STATE.md` includes active-looking sections titled “Shared project memory — canonical source for all three workspaces” and “Current repository task and three-chat routing”, including old Build App routing language. Current `README.md`, `MASTER_PROMPT.md`, `MEMORY_INDEX.md` and `00_WORK_STATUS.md` establish one continuing conversation with only `Diskusi!` and `Eksekusi!`. The Memory Index explicitly marks the three-workspace model as superseded, but the current-only Project State still repeats it.
- Required action: reconcile those active Project State sections to the two-mode model and current task routing while preserving dated historical evidence, hardware hold and all existing App/Firmware safety limitations.
- Status: OPEN — project-local documentation-only follow-up proposed; no project repository was modified during this audit.


## FIND-BRAIN-009 — LOGOS Master Prompt described retired three-starter model

- Date observed: 2026-11-30 (Asia/Jakarta)
- Evidence class: SOURCE-INSPECTED
- Severity: LOW — operating-instruction inconsistency.
- Confidence: HIGH.
- Applicability: PROJECT_LOCAL — LOGOS S10.
- Source: `TenzoNkz/Logos-S10-App`, pre-cleanup `main` HEAD `687eecbb38845917f1aa707d3a16166490e6158d`, `MASTER_PROMPT.md` blob `00f849a3ee8f2aa1b24bc27d2981fe7d651d0a55`.
- Finding: Section 9 said `CHAT_TRANSFER_PROMPTS.md` contained three role-specific starters and referred to Prompt 2 and Prompt 3, while the current README, active checkpoint, transfer file and starter document use one continuing conversation with Diskusi! and Eksekusi!.
- Required action: replace the stale starter-maintenance rule with the one-starter/two-mode rule without changing execution, hardware or safety permissions.
- Status: RESOLVED — `MASTER_PROMPT.md` updated at content commit `539747d401507799a61b78b37954be6f70a465d8`; final current docs validation is recorded below.

### FIND-BRAIN-007 resolution — 2026-11-30

- Status: RESOLVED — both project handovers no longer publish stale "current main HEAD" values. They distinguish validated governance/content evidence from live branch identity and instruct the next interaction to fetch live main.
- JE X FYZ: HANDOVER.md blob `aa8ace37fab13461affe19c52d3aee129fb98bc1`; latest documentation cleanup main HEAD `d2f14dd573821d15a7e16066be133a301544167d`; Documentation Validation run `46312822004`, exact SHA, SUCCESS.
- LOGOS S10: HANDOVER.md blob `dead2a61b16368da56c617ddae40afdd02ace867`; latest documentation cleanup main HEAD `b501ea140d90ef805b3703ea9c8e9e048222838e`; Documentation Validation run `46312828458`, exact SHA, SUCCESS.
- No App/Firmware source, build, release or physical operation was part of this remediation.

### FIND-BRAIN-008 resolution — 2026-11-30

- Status: RESOLVED — JE `PROJECT_STATE.md` now documents one continuing conversation with Diskusi!/Eksekusi! and a single bounded task route. Old WP and hardware-hold evidence remains preserved.
- JE X FYZ: PROJECT_STATE.md blob `1d4e10869da22d77a54e2b2eab200a97b1041e7e`; final current documentation cleanup main HEAD `d2f14dd573821d15a7e16066be133a301544167d`; Documentation Validation run `46312822004`, exact SHA, SUCCESS.

### FIND-BRAIN-009 resolution — 2026-11-30

- Status: RESOLVED — LOGOS `MASTER_PROMPT.md` now documents one copy-ready starter for one continuing conversation; no stale Prompt 2/Prompt 3 dispatch instructions remain in the active policy.
- LOGOS S10: MASTER_PROMPT.md blob `d37006c8962ec6c596ad5002f1e50bc74af01480`; final current documentation cleanup main HEAD `b501ea140d90ef805b3703ea9c8e9e048222838e`; Documentation Validation run `46312828458`, exact SHA, SUCCESS.


## FIND-BRAIN-010 — Cross-repository security and dependency-tooling uplift candidates

- Date observed: 2026-11-30 (Asia/Jakarta)
- Evidence class: SOURCE-INSPECTED + official upstream documentation/release metadata reviewed.
- Severity: MEDIUM — security and maintenance capability gap; no active vulnerability or compromised repository was established by this review.
- Confidence: HIGH for the inspected workflow/skill/configuration state; tool coverage remains subject to each tool's documented limitations.
- Applicability: REQUIRED_IF_AFFECTED — both project bodies contain GitHub Actions workflows and should evaluate the shared workflow-security controls; language-specific dependency scanners remain conditional on actual manifests/lockfiles.
- Global source: `TenzoNkz/Brain-Memory`, main HEAD `fa3ae9176a132ee0ff6b78b338429d7a07d6fff7`, `TOOLS/TOOL_PLUGIN_REGISTRY.md` prior blob `03b56b8a6178ffc79151c00bcc73bff1b11908d9`.
- JE source: `TenzoNkz/JEXFYZ-App`, main HEAD `f9e8d416d7fb8f4158eece53e93ee35533cee0c4`; Documentation Validation workflow blob `db16115a4564b96a3328dfbdde5867642b670549`; `pubspec.lock` blob `7475e368d4c6c237c726a61a38631b75bb84f0c1`; `github-actions-triage` skill blob `252cbf1ac50edac89c5fbda7c57ac2261aefdf91`; `code-review` skill blob `08944ea149006db8a7fa1236fffefb74315080a8`; `CODEX_AGENT_TOOLING.md` blob `b90a92331546525570d456da66137b557ca3d71d`; `SKILLS_INDEX.md` blob `81f752ed1bcbf9cca25569b73f305f58029b8490`.
- LOGOS source: `TenzoNkz/Logos-S10-App`, main HEAD `80b5d1289cdc58c9d65799b103f2350d26e9a0b9`; Documentation Validation workflow blob `35ab2729561e70d428b05e2518034d4e2e785ed7`; `github-actions-triage` skill blob `ebd58d131b618251770a93685e1c6b6d90093c27`; `code-review-and-verification` skill blob `a6817f712fa9e0989095a26513aa40782b644d1e`; `SKILLS_INDEX.md` blob `a6a2d4ab27ebbb20e5fc1f369f077eb40a1d40b5`.
- Finding: both project skill catalogs already contain code review and GitHub Actions triage workflows, but no root `.github/dependabot.yml` was found in either repository. JE has an active Pub lockfile. LOGOS currently has no root Gradle version catalog or `app/build.gradle.kts` at the inspected paths; its active requirements checkpoint remains open and App implementation remains a draft. Neither current Actions triage skill explicitly names actionlint or zizmor as repeatable workflow checks.
- Upstream candidates reviewed: OpenAI Codex Security (plugin changelog 0.1.32; CLI/package version must be checked separately); zizmor 1.33.1; actionlint 1.7.12; OSV-Scanner 2.7.1; native Dependabot, CodeQL and Secret Scanning/Push Protection. Exact upstream pins, licenses, compatibility, install state and limitations are in `TOOLS/TOOL_PLUGIN_REGISTRY.md`.
- Reusable lesson: improve existing review skills and add a small, explicit security-toolchain workflow before adding a large new skill catalogue. Use actionlint for workflow correctness, zizmor for workflow security, OSV-Scanner for manifest/lockfile CVEs, Dependabot for reviewed update PRs, and CodeQL only for supported languages. Do not apply Flutter-only tools to LOGOS.
- Safety/privacy note: Codex Security has Read/Write capabilities; begin with local read-only scans, check package/plugin versions and configured provider data policy, and do not auto-apply fixes. Do not introduce API-key-backed scheduled GitHub scans without owner approval.
- Status: OPEN — recommendations and bounded adoption proposals recorded; no project body, App/Firmware source, dependency, CI workflow, GitHub setting or plugin installation was changed by this review.

## FIND-BRAIN-017 — One Parent work order, role-scoped Child execution

- Date: 2026-12-03.
- Provenance: Owner-approved DEC-BRAIN-017 and live Parent/JE/LOGOS policy, checkpoint, task-template and workflow audit.
- Finding: Repeated approvals caused by overlapping Child path walls can be removed by treating the Parent READY package as the single authorization for its exact enumerated paths across all named repositories, while preserving task-scoped Child roles.
- Reusable rule: All Child roles read the full repository; Diskusi writes decisions and memory/task packets only; Code Full implements CODE_WORK_PACKAGE; Build App runs the App build and repairs only exact paths/operations in REPAIR_ALLOWLIST, with a default three-cycle maximum.
- Applicability: All currently registered Children; future Children after compatibility review.
- Limits: Repositories remain separate and require verified commits. Do not claim automatic synchronization. High-impact production, security, release, signing, Firmware and physical actions remain separately gated.

## FINDING-BRAIN-019 — task-scoped build repair needs one canonical schema — 2026-12-04

- Evidence class: OWNER-DECIDED / SOURCE-INSPECTED.
- Finding: Parent and Child starters/policies/checkers/workflows had drifted between a strict Build App read-only rule and task-scoped repair authority. The contradiction blocked valid executor handoffs; legacy REPAIR_ALLOWLIST also acted as a fixed-folder permission wall instead of task purpose.
- Reusable rule: Parent Diskusi may write role-relevant discussion artifacts across assigned repositories; Parent Eksekusi is Code Full for the exact READY package but never runs App builds. Child Build App remains Child-local and may perform only evidence-led repairs through exact WRITE_OBJECTIVE/WRITE_SCOPE. WRITE_SCOPE=NONE is read-only for that task, not a permanent role limitation; non-empty scope requires exact paths/operations, marker, retry state/cap and full diff validation.
- Safety: No feature authority, unlisted path, dependency/lockfile, Firmware, signing, secrets, release/publication, production or physical operation is implied.
- Applicability: Brain-Memory, JE X FYZ and LOGOS S10. Record adoption independently with each repo commit and exact-SHA tests/CI.


## FIND-BRAIN-020 — Child Build App trigger payload must be explicit and Code Full CI must not start APK creation — 2026-12-04

- **Evidence class:** OWNER-DECIDED / SOURCE-INSPECTED / CI-VERIFIED for the prior source-validation result only.
- **Severity:** MEDIUM — task-handoff/automation sequencing defect; no source-code or product defect is asserted.
- **Confidence:** HIGH for the inspected workflow and task-packet behavior at the exact source snapshots below.
- **JE evidence:** `TenzoNkz/JEXFYZ-App` main `c74f96cefaba35f363d522fd1699aab02b79a6f7`; `.github/workflows/jexfyz-app-debug-build.yml` blob `4256ac04e91fc27ace371ec7865bd838b8f27d82` already accepted owner-only `workflow_dispatch` and owner-authored `issues.opened/reopened` with title `JE X FYZ — EKSEKUSI BUILD APP DEBUG TRIGGER`, marker `JEXFYZ_APP_DEBUG_BUILD_V1`, and exact `TASK_ID` / `EXPECTED_SOURCE_SHA` fields. The linked Build App task in `brain/operations/CHAT_TRANSFER.md` described only workflow_dispatch and omitted the issue body, so the Build App executor did not have a complete trigger payload. JE Source Validation run `47277230951` / job `144853834175` was SUCCESS on exact source `d738bab10174a80a12c3fe0468d930b1c2cb7850`; this was source-quality CI, not an App build.
- **LOGOS evidence:** `TenzoNkz/Logos-S10-App` main `5d4e21dc7c5b8bd5b09b42c2dc434b7d435ff586`; `.github/workflows/app-code-validation.yml` blob `2ca9b4da71a4cad8c7bfa315c36b4f4c61928d67` runs Flutter Source Validation on App pushes. Its separate `.github/workflows/app-validation.yml` blob `5b281981cbb84a989c3dada1d1604fcf060a7784` starts initial Build App only through owner issue/workflow_dispatch; ordinary pushes intentionally skip the Build App steps, while task-marked repair pushes require the task in progress, retry enabled, failure evidence, exact repair marker, scope and cycle budget. LOGOS's `docs/templates/BUILD_APP_TASK_TEMPLATE.md` already specifies issue title, unique marker and exact task/source payload. LOGOS current task slots were NONE/NONE and superseded tasks 002/003 remain closed.
- **Root cause:** The JE workflow trigger itself existed. The active Build App task and starter did not provide the required issue title/marker/body or instruct the Build App lane to create the owner-authored trigger. An earlier proposed `workflow_run` from Code Full success was the wrong lifecycle and has been superseded.
- **Reusable rule:** Code Full push => source validation only. Child Build App READY task => Build App-owned owner issue or owner workflow_dispatch => initial Build App. Optional follow-up push => Build App retry/build only when exact task IN_PROGRESS/retry/marker/WRITE_SCOPE/cycle gates pass. Code Full completion never auto-starts APK creation.
- **Applicability:** GLOBAL_REQUIRED process standard; LOGOS is already compliant in workflow and task template, while JE's task packet/starter/template required a local handoff correction. Future compatible Children must use local trigger titles/markers and preserve the same lane separation.
- **Resolution state:** Parent decision DEC-BRAIN-020 recorded. JE current Build App packet now includes exact issue title/body; its Build App starter directs initial issue creation from the Build App lane. LOGOS needs no workflow change and must not revive superseded Build App tasks. No trigger issue, workflow dispatch, APK, AAB or artifact was created during this review.


## FIND-BRAIN-021 — Standardize Child App build self-repair while retaining a separate Release stage — 2026-12-05

- **Evidence class:** SOURCE-INSPECTED; owner-directed cross-repository process finding.
- **Sources:** JE X FYZ main `f8e49beab0fc74461e06249fbb0b2fc39dbabdca`; LOGOS S10 main `0f56cc51f8524f54b24a47ad0430768a004018eb`; Parent decision DEC-BRAIN-020 and current local workflow/task records.
- **Observation:** Both Children separate Code Full source validation from initial Build App. LOGOS's Build App workflow supports owner-triggered initial execution and task-marked push continuation for exact WRITE_SCOPE repairs. Its completed task 004 produced a Debug APK and verified artifact round trip (run 47372455755 / job 145178660420). JE has a distinct Debug Build workflow and a separate signed Release workflow; a previous JE task parser failure shows that task-slot/packet/workflow parity is essential. The current JE parser Code Full task is completed, but its run-only Build App task remains pending post-fix Build App acceptance.
- **Reusable lesson:** The common architecture should be Code Full → Source Validation only → owner-triggered Child Build App → task-scoped self-repair → non-publishing APK/QC/artifact verification → later separately owner-authorized Release. Do not merge the Debug Build and production Release triggers or allow ordinary Code Full pushes to publish.
- **Required controls:** exact task and source/tree provenance; owner identity; issue or workflow_dispatch initial gate; IN_PROGRESS/retry/failing-step/marker/full-diff/cycle guards for repair pushes; regression coverage; complete logs/read-back; single expected APK and SHA/round-trip verification.
- **Applicability:** GLOBAL_REQUIRED for the Android/mobile companion App delivery process in every registered compatible Child. Project-specific Release credentials, product behavior, build tools and hardware constraints remain local.
- **Current limitations:** LOGOS has no approved production Release workflow at this time. JE's production Release workflow must remain separate from Debug APK acceptance. Global implementation adoption is pending the bounded Parent work package and each Child's exact-SHA validation.

## FIND-BRAIN-022 — Make checkout-free GitHub CLI operations repository-explicit — 2026-12-08

- **Evidence class:** SOURCE-INSPECTED / TEST-VERIFIED / CI-VERIFIED / BUILD-VERIFIED.
- **Source:** JE X FYZ TenzoNkz/JEXFYZ-App; repair baseline 74e4c10dbb160de6817e6ba8e4fe81b6dab5eb97; current main at report time 1e382be01dbbd7b928bf124b49bf13932b46481e.
- **Observed failure:** The checkout-free signed Release publisher in run 47881518896 / job 146852214189 failed because gh release attempted to infer repository context without a local Git repository. Build and signed payload preparation had already passed, but publication and downloaded-asset checks did not run.
- **Reusable solution:** Add --repo "$GITHUB_REPOSITORY" to every repository-scoped gh call in a checkout-free job, including indirect/command-substitution gh release view calls and the post-publication gh release download calls. Do not fix this by reflexively adding checkout if artifact-only publishing is intentional.
- **Regression strategy:** Parse the actual named publisher and verification steps and assert each gh release invocation includes the explicit repository. Assert the publisher still has no checkout. In JE this is test_publisher_gh_release_commands_always_use_explicit_repository, covering eight publisher invocations and two downloads.
- **Verified outcome:** Exact-SHA Source Validation run 47883997632 / job 146856036977 and Documentation Validation run 47883997402 / job 146856011736 succeeded on 74e4c10... Fresh issue #61 triggered run 47885089634; preflight, build, and publish all succeeded. The existing jexfyz-latest release now targets source 1e382be01dbbd7b928bf124b49bf13932b46481e and contains exactly one APK plus one corresponding source ZIP. The signed workflow confirmed V1/V2/V3 signatures and completed download/hash/byte-equality verification for both assets.
- **Cross-child applicability:** LOGOS S10 live workflows at main 6a5b3ccfb859beae54aa236e69b3435ffcc8285c have no gh release commands; its extant repository-scoped gh issue close calls explicitly pass --repo. This specific Release-publisher failure mechanism is therefore NOT_APPLICABLE to the inspected LOGOS workflow set. Apply the rule to any future checkout-free GH CLI operation in any child.
- **Limit:** This is a process/integration lesson, not evidence of universal GitHub CLI failure. It does not generalize JE product code, signing configuration, release permissions or physical/device acceptance to another repository.
