# Parent Execution Package — BRAIN-JE-LOGOS-CLEAR-001

- Status: PARTIAL / BLOCKED — Stage A COMPLETED with exact-SHA validation; task 003 failed its sole zero-repair Debug attempt at preflight step 3. No APK/artifact, no retry or Release. A future Debug attempt requires a separately owner-approved successor package/task.
- Owner decision: DEC-BRAIN-023 — 2026-12-07. This amendment remains inside the same named, owner-designated Parent takeover. The existing Parent Eksekusi! conversation is the sole executor; do not open a new Parent chat or reset its counter.
- Parent Diskusi role: prepare this exact handoff and persist its own bounded save-state/status only. Parent Diskusi does not implement Child code, run Source/Documentation Validation, trigger a workflow, build/QC an APK, download/verify an artifact, sign or publish a Release.
- Phase 1 disposition: PARTIAL / BLOCKED, consumed. LOGOS task 004 was verified COMPLETED. JE task 002 remains BLOCKED with 3/3 repairs exhausted. Amendment 1 does not reopen task 002, create a fourth repair, reuse issue #52/#53, or erase Phase 1 evidence.
- Objective: resolve the JE Debug Build workflow's incorrect assumption that generated Gradle wrapper binaries are committed; align it with the repository's established Release workflow bootstrap, validate the exact new source, run a fresh JE Debug task and its complete QC/artifact round trip, then update the existing JE signed Release only after Debug acceptance. Preserve LOGOS as completed with no rebuild. Report all hardware/Firmware/physical boundaries as WAITING_OWNER / BLOCKED.
- Sole executor and sequence: the existing Parent Eksekusi! conversation, next owner message PROMPT 4/10. Child chats must not concurrently edit or trigger this work. The Child task slots are updated only by Parent Eksekusi as part of this package.

## 1. Live evidence and baselines at Parent Diskusi preparation

| Repository | Live main | Recursive tree | Inventory | Verified disposition |
|---|---|---|---:|---|
| Brain-Memory | 7e10b9e18b6c73e9766090e4dc715324a4b7e152 | 48f4d515eebe0a3d312b9e02feb99a034f4e58e5 | 157, complete | Parent package prepared; re-fetch current main before execution. |
| JE X FYZ | a7d71b4c8457bc09bccc50d8a19483363cc38bde | a61ca23a7d0474cf84a1ffa90004c092bc523f81 | 348, complete | Task 002 BLOCKED; exact source/docs validation passed; Debug failed before Java/Flutter. |
| LOGOS S10 | c3467d61c9719cb3b705deb2aea82ff208e0e2e8 | 4c71bb17f6501b7371837e0e0a88eb4592361e2b | 279, complete | Task 004 COMPLETED; prior APK/artifact verified; no rebuild. |

These are preparation snapshots, not execution-side pins. Parent Eksekusi must fetch all three live main heads, complete recursive trees (truncated=false), task slots, files, issue events, runs/jobs and artifacts again at the start. Reconcile only compatible metadata drift. Do not proceed on a conflicting implementation/source SHA, duplicate active task, changed Release state or incomplete tree.

### JE — exact failure and root cause reconciliation

- Current main: a7d71b4c8457bc09bccc50d8a19483363cc38bde; final task-002 workflow/test repair SHA: ae2f6490c3d40ad01c5818a75c04c3f2839d9ed2.
- Documentation Validation run 47683021774 / job 146188190907: SUCCESS on that exact SHA.
- Flutter Source Validation run 47683021831 / job 146188191136: SUCCESS on that exact SHA.
- Debug run 47683021824 / job 146188191395, attempt 1: preflight passed through owner/task/source/repair/Source Validation checks; step 4 Verify complete Flutter project failed before Java/Flutter setup. The step required android/gradlew, android/gradlew.bat and android/gradle/wrapper/gradle-wrapper.jar, which are absent from the exact source tree. No Flutter/Gradle/APK/QC/upload/download step ran; artifact count was zero.
- Task JE-DEBUG-APK-LATEST-002 remains BLOCKED, REPAIR_CYCLES_USED=3/3, REPAIR_RETRY_ENABLED=NO. Issue #53 is consumed trigger history; issue #52 is immutable task-001 history. Do not rerun either issue, reopen them, create a fourth repair commit or relabel task 002 READY.
- Important source finding: the absence of committed wrapper binaries is intentional repository design, not a missing App source file. The existing Release workflow .github/workflows/jexfyz-app-build-trigger.yml explicitly says generated wrapper binaries are intentionally not tracked. It installs Gradle 9.3.1 through the already pinned gradle/actions/setup-gradle@8da46b539cd8fe6ab27ca75128919a18d757604c, then creates a temporary executable gradlew shim containing exec gradle "$@" when needed. The shim is generated inside the workflow workspace; it is not committed. The Debug workflow's three-file requirement is inconsistent with this canonical build pattern.
- Current app/android/settings.gradle declares Android Gradle Plugin 9.1.1. Official Android compatibility guidance specifies Gradle 9.3.1 and JDK 17 for AGP 9.1.1. Preserve Java 17, Flutter 3.47.2 and Gradle 9.3.1; do not upgrade or downgrade dependencies/toolchains as part of this fix.
- The correct recovery is a new workflow-contract Code Work Package: align the Debug workflow with the existing runtime Gradle provisioning pattern, and test the contract. Do NOT add gradlew, gradlew.bat, gradle-wrapper.jar or gradle-wrapper.properties to Git.

## 2. Stage A — READY Code Work Package

### JE-DEBUG-GRADLE-BOOTSTRAP-ALIGNMENT-001

- Status: READY_FOR_EXECUTION_COMMAND under this Parent package.
- Owner / Parent authorization: DEC-BRAIN-023, BRAIN-JE-LOGOS-CLEAR-001 Amendment 1.
- Objective: align the non-publishing Debug Build workflow with the repository's established runtime-only Gradle setup so that a clean checkout builds without committed Gradle wrapper binaries. Resolve the failure at Verify complete Flutter project without changing App source, Android build configuration, dependencies, Release workflow or security gates.
- Execution baseline: use the latest main and current file contents automatically. Do not require the owner or Parent Diskusi to provide a Base SHA, tree SHA or target-blob SHA. Reconcile only compatible metadata drift; stop for a real conflict in either implementation file or the authorization.
- Exact implementation WRITE_SCOPE — MODIFY only:
  1. .github/workflows/jexfyz-app-debug-build.yml
  2. tests/repository/test_je_app_workflow_contract.py
- No other implementation path is authorized. Task/checkpoint/status/problem/documentation records listed in the Child metadata scope below are separate record-only writes, not additions to this two-path implementation diff.
- Required implementation:
  1. Provision Java 17 and Flutter 3.47.2 as currently pinned.
  2. Add the same immutable Gradle setup action pin already used by the Release workflow: gradle/actions/setup-gradle@8da46b539cd8fe6ab27ca75128919a18d757604c with gradle-version: "9.3.1".
  3. Before any Android Gradle task, create a temporary app/android/gradlew shell shim only when an executable launcher is absent. Its behavior must delegate arguments to the provisioned Gradle executable (exec gradle "$@") and it must be made executable. Do not generate or commit a wrapper JAR, Windows launcher, wrapper properties or other wrapper binaries.
  4. Move or revise Verify complete Flutter project so it runs after Gradle setup and launcher preparation. Verify the tracked Flutter/Android project inputs (pubspec.yaml, pubspec.lock, Android settings, app Gradle configuration), the temporary executable launcher and the expected Gradle 9.3.1 toolchain. It must not require gradlew.bat, gradle-wrapper.jar or gradle-wrapper.properties.
  5. Keep the workflow's ordinary-push no-op behavior. Only its existing owner-authored issue trigger or owner-only workflow_dispatch may initiate an initial Debug APK run. Source Validation and Code Full pushes must not trigger APK packaging.
  6. Add regression coverage in the existing repository contract test for the exact Gradle action pin/version, setup ordering, runtime shim behavior/executable bit, and absence of committed-wrapper prerequisites. Exercise the actual workflow fragment or helper where practical; reject weakening or deleting unrelated owner/task/source/repair/artifact tests.
- Preserve unchanged: permissions contents: read, actions: read; pinned action SHAs; ubuntu-24.04; exact owner identity/title/body marker and main-branch checks; task-slot uniqueness/state parser and exact packet extraction; source SHA/tree provenance; successful exact-SHA Source Validation run/job API verification; repair ancestry/scope/cycle gates; locked Pub resolution; formatter, analyzer and all Flutter tests; APK app identity/version/debug flag/debug-certificate checks; one-artifact, SHA-256 and byte-for-byte download round trip; concurrency and no-self-write rules; separate production Release workflow.
- Required exact-source verification: Documentation Validation and Flutter Source Validation must both reach terminal SUCCESS for the same final implementation commit SHA. Record their exact run IDs, successful job IDs and SHA. Inspect the complete implementation diff from the executor's start SHA: exactly the two WRITE_SCOPE paths above. Read back both final blobs and compare them with the final tree.
- Stop if the existing Release workflow pattern cannot be mirrored without changing a protected gate; the setup action pin or Gradle 9.3.1 cannot be used; a required implementation path is outside the two-file scope; source/docs validation fails and cannot be corrected within that exact scope; or an unrelated App/Firmware/security defect is encountered.
- Exclusions: all app/** Dart/Kotlin/Android source and Android Gradle configuration; pubspec.yaml/pubspec.lock; wrapper binary or property files; dependencies; assets; Firebase; production Release workflow; signing configuration/secrets; token permissions; new workflow triggers; publishing; Firmware/BLE/P1/Wi-Fi/OTA; hardware/device/serial/GPIO and physical operations.

## 3. Stage B — fresh JE Debug Build task, only after Stage A closes

Create a new task; do not reuse task 002, issue #53 or issue #52.

### JE-DEBUG-APK-LATEST-003

- Create and persist the complete Child BUILD_APP_TASK only after Stage A implementation is committed, both required validations are terminal SUCCESS on the exact same final source SHA, the complete tree is fetched and the exact task packet/status row are read-back verified.
- Exact source SHA and recursive tree SHA: set from the actual Stage A final commit; never copy the historical task-002 SHA.
- Source Validation run/job/result and exact SHA: use the new terminal SUCCESS evidence for that exact source SHA. Documentation Validation must also be terminal SUCCESS on the same SHA.
- Build authorization mode: DEPENDENT_CODE_FULL_BUILD; source closeout type: CODE_FULL_COMPLETED.
- Expected environment: GitHub-hosted ubuntu-24.04; Java 17; Flutter 3.47.2 stable; Gradle 9.3.1 installed by the pinned Gradle setup action; locked Pub dependencies.
- Expected Android identity: application ID com.horizontalzzz.jexfyz; Flutter package version 1.0.0+3; Android version name remains Telegram @horizontalzzz; Debug manifest remains debuggable and uses Android debug certificate identity CN=Android Debug, O=Android, C=US.
- Expected output: app/build/app/outputs/flutter-apk/app-debug.apk.
- Initial trigger: one owner-authored event for the exact new task only. Preferred route is owner-only workflow_dispatch on main with task_id=JE-DEBUG-APK-LATEST-003 and expected_source_sha=<exact Stage A SHA>. If the active connected executor cannot dispatch, create one fresh issue authored by the repository owner, after verifying no identical unconsumed issue exists:
  - Title: JE X FYZ — EKSEKUSI BUILD APP DEBUG TRIGGER
  - Body:
    ~~~text
    JEXFYZ_APP_DEBUG_BUILD_V1
    TASK_ID=JE-DEBUG-APK-LATEST-003
    EXPECTED_SOURCE_SHA=<exact Stage A SHA>
    ~~~
  - Do not reuse/reopen #52 or #53. Verify the new issue author/title/body and the resulting workflow run/job.
- This is a run-only Build App task: WRITE_OBJECTIVE=NONE; WRITE_SCOPE=NONE; REPAIR_BASE_SHA=<exact Stage A SHA>; MAX_REPAIR_CYCLES=0; REPAIR_RETRY_ENABLED=NO; REPAIR_CYCLES_USED=0/0; REPAIR_COMMIT_MARKER=NONE. A failure is a stop condition and requires a separately scoped successor; no implicit repair allowance.
- Required Build App gates: exact task and owner trigger; exact source/tree and validation provenance; Gradle 9.3.1 runtime provisioning and launcher shim; locked dependencies; formatter; analyzer; all Flutter tests; non-publishing Debug APK build; APK non-empty; package/application ID and version identity; debuggable=true; Android debug-certificate identity; APK size and SHA-256; exactly one artifact named jexfyz-debug-apk; download the same artifact and verify file count, size, SHA-256 and byte-for-byte equality. Record each actual run/job/step and toolchain; never infer a skipped step succeeded.
- Preserve read-only Actions token permissions and the no-workflow-self-write rule. Do not create an APK/AAB or artifact from a normal push or Source Validation run.

## 4. Stage C — conditional, already owner-authorized JE signed Release

- Owner authorization is the separately recorded 2026-12-06 request to make the JE App a Release. DEC-BRAIN-023 preserves that authorization only after successful Debug Build/QC; it does not authorize bypassing any Release guard.
- Do not start until JE-DEBUG-APK-LATEST-003 satisfies every Debug APK, identity, artifact and byte-round-trip gate above.
- Use only the existing .github/workflows/jexfyz-app-build-trigger.yml; do not modify it, create another workflow, alter signing, or change secrets/permissions.
- Target only the existing GitHub Release ID 403010611 and stable tag jexfyz-latest. This updates the existing GitHub Release; it is not a Play Store, Firebase production or other store upload.
- Existing owner issue trigger must match title JE X FYZ — EKSEKUSI BUILD APP TRIGGER and body marker JEXFYZ_EKSEKUSI_BUILD_TRIGGER_V1. Create one fresh owner-authored issue only after Debug acceptance and after checking that no identical unconsumed Release trigger is already open. Do not reuse historical/closed issues.
- Preserve the expected production certificate from the existing workflow: DN CN=JE X FYZ, OU=JE X FYZ, O=JE X FYZ, L=Indonesia, ST=Central Java, C=ID; SHA-256 dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0. Never disclose or read secret values into logs/chat.
- Verify mandatory signing secrets are consumed only by the existing workflow, V1/V2/V3 APK signatures, official certificate identity, one APK plus one corresponding source ZIP, exact source/tag target, Release ID, names, sizes, digests and fresh download byte/hash identity. If a secret or required gate is unavailable or fails, stop as BLOCKED / WAITING_OWNER. Do not edit secrets, substitute a key or bypass a gate.
- Do not create a new Release, change the stable tag outside the existing workflow, upload to Play Store/Firebase, publish Firmware/BIN, or perform device/physical operations.

## 5. LOGOS S10 — preservation and no-rebuild disposition

- Current main at preparation: c3467d61c9719cb3b705deb2aea82ff208e0e2e8, complete 279-entry tree.
- LOGOS-APP-DEBUG-BUILD-004 remains COMPLETED. Build run 47372455755 / job 145178660420 passed the substantive Flutter/Android, APK, one-artifact upload/download and byte-for-byte round-trip gates.
- APK payload: 157,838,350 bytes; SHA-256 8a4ab4a7dd243310a5be863150494e61f9e12571e6ee66d7ae2e67d57a461feb. Artifact logos-s10-ultra-debug-apk, ID 15860161922; archive 79,119,420 bytes; archive digest f091f24d979f160ee30bd69540b5dd3cbb936ecb776dae1bc1d1196bc491bb49; recorded expiry 2026-12-18 16:12:02 UTC.
- Re-fetch current main, task state and artifact metadata. Compare all current App/build inputs against the verified build source. If unchanged and artifact is still available, preserve task 004 as COMPLETED and do not rebuild. If artifact has expired, report retention loss; do not infer a build is needed or trigger another one without a new scoped owner decision.
- No LOGOS Release workflow or authorization exists. Do not create or publish a Release. LOGOS App remains a local simulator; it does not prove ESP32-S3 control, Firmware or hardware acceptance.

## 6. Exact persistence and changed-path allowlists

### Brain-Memory Parent paths

- MODIFY brain/operations/PARENT_EXECUTION_PACKAGE.md — this package; Parent Eksekusi may append exact execution closeout without erasing this amendment.
- MODIFY brain/operations/CHAT_TRANSFER.md — Parent Diskusi may write only inside PARENT_DISKUSI_STATE_START/END; Parent Eksekusi may update only its own ACTIVE_CHECKPOINT_START/END during execution. Preserve both roles' independent counter/history.
- MODIFY brain/operations/00_WORK_STATUS.md — current snapshot and later exact execution projection; preserve prior dated history.
- MODIFY brain/registries/projects/INDEX.md, ADOPTION_MATRIX.md, JE_X_FYZ.md, LOGOS_S10.md — role exception, current adoption/result summaries and exact source pointers.
- Do not modify DECISION_LOG.md, policies or global standards; DEC-BRAIN-023 already supplies authority. Do not mark Parent Documentation Validation as run: no applicable Parent workflow exists.

### JE X FYZ paths

Code Work Package implementation diff — MODIFY exactly:
- .github/workflows/jexfyz-app-debug-build.yml
- tests/repository/test_je_app_workflow_contract.py

Package-authorized task/evidence records — operations are exact and file-specific:
- MODIFY brain/operations/CHAT_TRANSFER.md — preserve task 002 as BLOCKED history; add the new Code Work Package; after its closeout create the fresh task-003 Build App packet with exact SHA/tree/run/job; maintain one active slot and matching status row.
- MODIFY brain/operations/00_WORK_STATUS.md — current status projection must match the active checkpoint/task slots; preserve prior history.
- ADD brain/registries/problems/records/JE-PROBLEM-DEBUG-GRADLE-BOOTSTRAP-MISMATCH-001.md — separate record for the Debug/Release Gradle bootstrap contract mismatch.
- MODIFY brain/registries/problems/README.md — index the new record and retain the task-002 incident record/history.
- MODIFY docs/validation/APP_BUILD_NOTES.md — document the runtime Gradle 9.3.1 setup and non-committed shim as the current Debug/Release pattern; do not rewrite the historic release evidence.
- MODIFY brain/memory/PROJECT_STATE.md and brain/memory/HANDOVER.md — current verified state and next action only.
- MODIFY brain/memory/CHANGELOG.md — append-only dated entry.
- MODIFY evidence/app/APP_BUILD_REPORT.md — append-only Build App/Release attempts and exact results after they actually occur.
- Do not add or modify any other JE path. Record-only paths do not widen the two-path implementation diff.

### LOGOS S10 paths

- READ ONLY. No LOGOS file, task slot, issue, workflow, build, artifact, Release, Firmware or physical operation is authorized by Amendment 1. Preserve completed task 004 and its evidence.

## 7. Global invariants and stop conditions

- Parent Eksekusi is the only executor for this amendment. Parent Diskusi performs no Child implementation, workflow, build, QC, artifact download, signing or Release operation.
- Re-fetch all live heads, full recursive trees, relevant file blobs, task rows/packets, Issues, Actions runs/jobs and artifact metadata before execution. Require exact SHA/tree/provenance. No stale assumptions or inferred success.
- Preserve every owner, repository-owner trigger, main-branch, task-ID, SHA/tree, Source Validation API, read-only token, repair ancestry/scope/cycle, artifact integrity, debug certificate and Release signing/certificate gate.
- Task 002 remains BLOCKED with 3/3 cycles exhausted; no fourth repair and no retry. Issue #53 and #52 are consumed historical trigger records. The only fresh Build task is 003 and it is created only after Stage A exact-SHA validations pass.
- No wrapper binaries are to be committed. Do not add wrapper files, change AGP/Kotlin/Google Services versions, edit Gradle project configuration or change dependencies/lockfiles.
- No App feature/UI/source changes; no Firebase behavior, Release workflow or permissions changes; no new secret, credentials, signing key or key rotation.
- If any implementation change needs an unlisted path, a weakened gate, different Gradle/JDK/Flutter toolchain, or a Release workflow/secret change, stop and prepare a new exact-scope decision. Do not improvise.
- If Stage A source/docs checks fail outside a safe exact two-file correction, stop. If task-003 Build App fails, it has zero repair cycles and stops. If Release is not fully eligible, do not trigger it.
- No Firmware compilation/flashing, BLE/P1, Wi-Fi/OTA, USB/serial/GPIO/device, power/load energization, Peltier/pump/fan control, hydraulic or thermal testing, firmware publishing, store upload or physical/bench acceptance. All hardware/Firmware/physical work remains WAITING_OWNER / BLOCKED with owner-supplied prerequisites.
- Final acceptance is truthful and componentized: Stage A code/CI; JE Debug APK/QC/artifact; JE existing signed Release (only if fully passed); LOGOS existing Debug artifact; and each hardware/Firmware/physical blocker separately. Do not claim the entire JE/LOGOS portfolio is clear while any required stage is blocked, skipped, expired or unverified.

## 8. Handoff

The existing Parent Eksekusi! conversation is the only intended consumer. Its last saved counter is PROMPT 3/10 — NORMAL; the next owner message in that separate conversation is PROMPT 4/10. It must load this entire package and the latest Parent status/checkpoint, then re-fetch all three current repository heads and exact target files before acting. This package is READY for that conversation; no Child workflow, Debug build, artifact operation or Release has been triggered by Parent Diskusi.

## Execution closeout — 2026-12-07 — PROMPT 5/10

- Stage A `JE-DEBUG-GRADLE-BOOTSTRAP-ALIGNMENT-001`: COMPLETED. Exact implementation base `b6c3452e320ce4b8fb911a8205a162a8d6c9e25e`; final implementation SHA `7e465596a302efa6aec4720732558ed425cbd1b5`; complete tree `3ca00bc4fb382c478dbc3d0faf681ea52a75b391` (348 entries, truncated=false). Exact diff was only MODIFY `.github/workflows/jexfyz-app-debug-build.yml` and MODIFY `tests/repository/test_je_app_workflow_contract.py`.
- Runtime Gradle 9.3.1 provisioning and temporary executable launcher shim are implemented; Java 17 and Flutter 3.47.2 remain pinned. No Gradle wrapper binaries/properties were committed. Owner/task/source/repair/permission, APK identity/debug-certificate and artifact round-trip gates remain.
- Documentation Validation run `47700300551` / job `146242574406` SUCCESS and Flutter Source Validation run `47700300623` / job `146242611317` SUCCESS on the exact same final Stage A SHA. Ordinary-push Debug run `47700300741` / job `146242576538` SKIPPED with zero artifacts.
- Stage B task `JE-DEBUG-APK-LATEST-003` was created only after both validations were terminal SUCCESS. It is run-only (`WRITE_OBJECTIVE=NONE`, `WRITE_SCOPE=NONE`, `MAX_REPAIR_CYCLES=0`, retry `NO`, cycles 0/0) and pinned to source SHA `7e465596a302efa6aec4720732558ed425cbd1b5` / tree `3ca00bc4fb382c478dbc3d0faf681ea52a75b391`.
- Owner-authored issue #54 triggered Debug run `47701429020` / job `146246137307`. Preflight step 3 failed because Child `BUILD_APP_TASK` status row omitted Markdown backticks around the task ID; the job log explicitly says the row must contain an allowed state and one backticked task ID. Owner identity, issue title/body, task ID and expected SHA were present. Java/Flutter/Gradle, project verification, Pub, formatter, analyzer, Flutter tests, APK, metadata/certificate, upload/download and round-trip steps were all SKIPPED; zero artifacts.
- Task 003 disposition: `IN_PROGRESS / BLOCKED — PREFLIGHT_STATUS_ROW_FORMAT_MISMATCH`. Consumed issue #54 must not be reopened or reused. No rerun, job re-run, replacement issue, metadata-only retry, source repair or task-scope widening is authorized. Task 002 remains BLOCKED at 3/3; issues #52/#53 remain untouched.
- JE Child closeout metadata is committed at `46b4ec924cdea3c36e9fba8e2ea5c52b164ababc`; final Child recursive tree has 349 entries, `truncated=false`. It records the failure and blocked state only; it is not a new Debug attempt.
- LOGOS remains READ ONLY: `LOGOS-APP-DEBUG-BUILD-004` COMPLETED; run `47372455755` / job `145178660420` SUCCESS; artifact `15860161922` remains unexpired through `2026-12-18T16:12:02Z`. No rebuild or Release.
- Existing JE signed Release ID `403010611` / tag `jexfyz-latest` was not started and is ineligible because task 003 did not pass Debug/QC/artifact gates. Firmware, BLE/P1, OTA, device, serial/GPIO, hardware, flashing and physical operations were not performed.
- Current disposition: **PARTIAL / BLOCKED**. Stage A is accepted; task 003 is stopped under its zero-repair/NO-retry gate; the existing Release remains conditional. Any future JE Debug run requires a separately owner-approved successor package and fresh task. Do not widen this amendment.
- Current Parent main before this persistence: `0650ad4ac27f5951db2296787211b2b44dc2754c`; complete recursive Parent tree was re-fetched. Parent Eksekusi counter advances to PROMPT 5/10. Parent Diskusi remains PROMPT 1/10 and its bounded save-state is not modified.


---

## BRAIN-JE-DEBUG-RECOVERY-001 — READY_FOR_PARENT_EKSEKUSI — 2026-12-07

- **Status:** READY_FOR_PARENT_EKSEKUSI — new successor recovery package, separate from consumed BRAIN-JE-LOGOS-CLEAR-001 Amendment 1. Do not reopen or amend Amendment 1.
- **Owner instruction / authorization:** Owner request in Parent Diskusi on 2026-12-07: “Tolong perbaiki blocked itu bisa?” This package narrowly authorizes recovery of the blocked JE repository-test Source Validation route and, only after exact-SHA source/documentation validation succeeds, one fresh non-publishing JE Debug APK task/run. It does **not** authorize Release, signing, store publication, Firmware, device or physical actions.
- **Sole executor:** the existing Parent Eksekusi! conversation. Parent Diskusi prepares this package and persists its own bounded state only. Parent Eksekusi remains at PROMPT 5/10; its next owner message is PROMPT 6/10. Do not open/reset another Parent chat. Child chats must not concurrently modify or trigger these named paths/tasks.
- **Objective:** close the currently blocked JE status-row contract-test successor by making repository contract-test changes trigger the existing read-only Flutter Source Validation workflow. Then issue a new task ID and fresh owner-authored trigger for one Debug build/QC/artifact attempt. Preserve all consumed task/issue history, leave LOGOS unchanged, and do not run Release.
- **Consumed history / no-repeat rules:**
  - Parent package BRAIN-JE-LOGOS-CLEAR-001 Amendment 1 / Phase 2 remains PARTIAL / BLOCKED. Stage A is completed; task JE-DEBUG-APK-LATEST-003 failed its sole zero-repair attempt at Debug preflight step 3 (run 47701429020 / job 146246137307), with zero artifacts. Issue #54 is open but consumed. Do not edit/reopen/reuse #54, rerun its event/job, or repair task 003.
  - JE-DEBUG-APK-LATEST-002 remains BLOCKED at 3/3 repair cycles; issue #53 is consumed. Task 001 / issue #52 is consumed history. Do not reopen, edit or reuse issues #52/#53.
  - Child successor JE-DEBUG-STATUS-ROW-CONTRACT-TEST-001 has a one-file test-only commit 6be9fe91740f928c31bcfbe2e5fbe38e990222f2. Documentation Validation run 47776747807 / job 146485721618 succeeded (75/75 repository tests; 142 Markdown files). Flutter Source Validation was NOT TRIGGERED because its push.paths excludes tests/repository/**. The Debug Build push workflow correctly SKIPPED by design (run 47776747763); no APK/artifact exists from that run.
  - The live status row and matching task packet now carry the required Markdown backticks and matching identity/state; the regression test exercises the real Debug workflow parsers. Do not weaken the parser or rewrite the consumed task/issue.
- **Live preparation baseline (re-fetch before any write):**

| Repository | main at preparation | Recursive tree | Count / completeness |
|---|---|---|---|
| Brain-Memory | 6afaf1ac11294a34dbe3f09e0b881ed9a6ee192d | 9f76fe2e5972612c8d15f2e92c10864b97d9fddf | 157 entries / 98 blobs; truncated=false |
| JE X FYZ | 580959f4fea464b9ad98db80ce3e7f1dfb9d2191 | b490565b5f4f3bf024e5dcba772ef3fd198f5858 | 349 entries / 238 blobs; truncated=false |
| LOGOS S10 | 6a5b3ccfb859beae54aa236e69b3435ffcc8285c | 1df84f39706c1af216c67e42268343c38ffe1bdc | 279 entries / 174 blobs; truncated=false |

These are preflight references only. Re-fetch all live main heads and full recursive trees and require truncated=false. Re-fetch every exact target blob immediately before writing. Stop for a material conflict or any changed task/issue/source state; do not silently widen the package.

### Stage A — resolve exact-SHA Source Validation availability

**New Code Work Package:** JE-DEBUG-TEST-SOURCE-VALIDATION-TRIGGER-001

- **Status:** READY_FOR_EXECUTION_COMMAND under this Parent package.
- **Objective:** add tests/repository/** to the existing push.paths filter of the read-only Flutter Source Validation workflow and add a repository contract test for that path-filter behavior. This lets the already committed status-row contract regression be validated on the exact commit, and ensures future repository contract-test-only changes receive the required Source Validation event.
- **Exact implementation WRITE_SCOPE — MODIFY only:**
  1. .github/workflows/jexfyz-app-validation.yml — add the single tests/repository/** path to the existing push.branches: [main] paths list. Preserve its existing workflow self-path, App source/test paths, event type, branch restriction, action pins, toolchain, contents: read permissions and all validation steps. Do not add workflow_dispatch, pull-request, schedule or any additional event.
  2. tests/repository/test_je_app_workflow_contract.py — add regression coverage that asserts tests/repository/** is present under the existing main push-path filter and that the validation workflow remains read-only and is not an App Build or Release trigger. Preserve every existing Debug parser, task-packet, owner, provenance, Gradle and artifact contract test.
- **Exact base target blob references:**
  - JE main 580959f4fea464b9ad98db80ce3e7f1dfb9d2191; tree b490565b5f4f3bf024e5dcba772ef3fd198f5858.
  - .github/workflows/jexfyz-app-validation.yml blob 65581d785331a7fde67c8d66a109f5178959615f.
  - tests/repository/test_je_app_workflow_contract.py blob 6a4fd5e0166e307136b1c845d210a44905ead2df.
- **Why this should trigger validation:** the existing workflow already includes its own path .github/workflows/jexfyz-app-validation.yml in push.paths; modifying that workflow therefore triggers the read-only Source Validation workflow on the final push. Adding tests/repository/** closes the repeatable path-filter omission. The separate Documentation Validation workflow runs repository tests and Markdown checks; neither workflow is permitted to create an APK.
- **Required acceptance on one identical final implementation SHA:**
  1. Focused repository contract tests pass, including the new tests/repository/** path-filter assertion and the existing live status-row / packet consistency tests.
  2. Documentation Validation reaches terminal SUCCESS; record run ID, successful job ID, commit SHA, repository test count and Markdown result.
  3. Flutter Source Validation (.github/workflows/jexfyz-app-validation.yml) is actually triggered by the push and reaches terminal SUCCESS on the exact same commit SHA; record run ID, successful job ID, locked Pub, formatter, analyzer and Flutter test results.
  4. Re-fetch main, full recursive tree (truncated=false), compare from the executor-resolved start SHA, prove the implementation diff contains exactly the two listed MODIFY paths, and read back both blobs.
  5. Verify ordinary-push Debug Build remains SKIPPED and produces no artifact. This is expected; do not interpret it as a failure or trigger a build from Stage A.
- **No changes / exclusions:** no Debug Build workflow change; no App source, Dart/Kotlin, Android Gradle configuration, Gradle wrapper/toolchain, dependency or lockfile change; no Release workflow, signing, permission, secret, credential or trigger change; no Firmware/BLE/P1/Wi-Fi/OTA/device/serial/GPIO/physical action.
- **Stage A stop/recovery:** if either validation is failed, absent, non-terminal or on a different SHA, keep this package PARTIAL / BLOCKED. Do not issue a Build App task/trigger. Diagnose only from the actual run/job log. Any correction outside the two files requires a separately authorized successor; do not weaken gates.

### Stage B — one fresh, run-only JE Debug Build, only after Stage A passes

**New Child Build App task:** JE-DEBUG-APK-LATEST-004

- Create the complete task packet only after Stage A is committed, both validations are terminal SUCCESS on the same exact SHA, the complete tree is fetched, and the new task packet/status row are read back and verified as mutually consistent.
- Preserve task 003 as terminal BLOCKED and all issue history. Do not amend task 003, reopen #54, or reuse #52/#53.
- Pin all task provenance from the actual Stage A result: final source SHA, recursive tree SHA, Documentation Validation run/job, Flutter Source Validation run/job, exact toolchain and current App identity. Never copy task 003's failed run as successful validation.
- Set BUILD_APP_TASK status READY_FOR_BUILD_COMMAND and the matching packet Status to the same exact state. The current status row must contain exactly one backticked JE-DEBUG-APK-LATEST-004 task ID and the allowed state; the active checkpoint must contain exactly one matching task packet.
- This is strictly run-only: WRITE_OBJECTIVE=NONE; WRITE_SCOPE=NONE; REPAIR_BASE_SHA=<exact Stage A SHA>; MAX_REPAIR_CYCLES=0; REPAIR_RETRY_ENABLED=NO; REPAIR_CYCLES_USED=0/0; REPAIR_COMMIT_MARKER=NONE; failing-step record NONE. A failure is terminal for this task; no retry, metadata-only re-run or repair.
- Initial trigger: inspect all OPEN JE issues and their exact body/task IDs immediately before action. Issues #52/#53/#54 are historical consumed events even though they remain OPEN. If and only if no unconsumed owner-authored issue exists for task 004, create one fresh owner-authored issue using the exact current Debug workflow schema:
  - Title: JE X FYZ — EKSEKUSI BUILD APP DEBUG TRIGGER
  - Body:
    ~~~text
    JEXFYZ_APP_DEBUG_BUILD_V1
    TASK_ID=JE-DEBUG-APK-LATEST-004
    EXPECTED_SOURCE_SHA=<exact final Stage A SHA>
    ~~~
  - Verify owner TenzoNkz, exact title/body/task/SHA, resulting issue number and that a single workflow run consumes this trigger. Do not create a second issue or repeat the issue event.
- Build/QC acceptance requires terminal SUCCESS for every task preflight, exact source/tree and Source Validation API provenance, Gradle 9.3.1 runtime provisioning, Java 17, Flutter 3.47.2, locked Pub, formatter, analyzer, all Flutter tests, Android Debug APK, package ID com.horizontalzzz.jexfyz, Flutter package version 1.0.0+3, Android version name Telegram @horizontalzzz, debuggable manifest, Android Debug certificate identity, one non-empty APK artifact named jexfyz-debug-apk, and exact downloaded artifact count/size/SHA-256/byte-for-byte round trip. Record actual run/job/step logs and APK digest. Do not infer skipped gates as success.
- Expected output path: app/build/app/outputs/flutter-apk/app-debug.apk.
- Build App stop/recovery: any task preflight or build/QC/artifact gate failure leaves task BLOCKED with zero repair cycles. Do not rerun the issue, re-dispatch, edit the task row as a retry, or create another trigger under this package. A new attempt needs a new owner-approved successor package/task.
- Stage B does not authorize Release, APK signing with production credentials, jexfyz-latest updates, Play Store/Firebase upload, AAB, or any publication.

### LOGOS S10 — explicit preservation

- LOGOS remains READ ONLY. Keep LOGOS-APP-DEBUG-BUILD-004 COMPLETED and artifact 15860161922 unchanged. Do not rebuild, create a LOGOS task/issue, modify its source/workflow, or create/publish a LOGOS Release.
- Firmware, ESP32-S3, electrical, thermal, hydraulic, condensation and physical/bench validation remain WAITING_OWNER / BLOCKED. No firmware compile/flash, BLE/P1, Wi-Fi/OTA, USB/serial/GPIO/device access, energizing loads, or hardware operation is included.

### Exact repository/path/operation allowlists

**Brain-Memory Parent — MODIFY only:**
- brain/operations/PARENT_EXECUTION_PACKAGE.md — append this successor package's actual execution closeout; preserve Amendment 1 as consumed historical evidence.
- brain/operations/CHAT_TRANSFER.md — Parent Eksekusi may modify only ACTIVE_CHECKPOINT_START/END; Parent Diskusi may modify only PARENT_DISKUSI_STATE_START/END. Preserve the other role's region and independent counter.
- brain/operations/00_WORK_STATUS.md — current interaction projection and append-only dated closeout; preserve prior history.
- brain/registries/projects/JE_X_FYZ.md — update current exact JE result and handoff only after verified evidence.
- brain/registries/projects/ADOPTION_MATRIX.md — update JE Parent package outcome only after verified evidence; preserve LOGOS row and immutable prior outcomes.

**JE X FYZ — MODIFY only:**
- .github/workflows/jexfyz-app-validation.yml — Stage A only.
- tests/repository/test_je_app_workflow_contract.py — Stage A only.
- brain/operations/CHAT_TRANSFER.md — Stage A Code Work Package and, only after Stage A acceptance, Stage B Build App packet/current task slot; preserve task 001/002/003 and all historical packets byte-for-byte.
- brain/operations/00_WORK_STATUS.md — current slots/status projection only; preserve dated history and exact state/packet consistency.
- docs/validation/APP_BUILD_NOTES.md — append/update the current repository-test Source Validation path-trigger note after Stage A passes.
- brain/registries/problems/records/JE-PROBLEM-DEBUG-BUILD-STATUS-ROW-001.md — append a verified follow-up only after the parser/status-row regression is source-validated and the fresh Debug run reaches the relevant gate; do not delete earlier failure evidence.
- evidence/app/APP_BUILD_REPORT.md — append-only actual task-004 trigger/run/job/step/QC/artifact results, including failures and skipped gates. No result may be written before it occurs.

**No other repository/path/operation is authorized.** All unspecified files, folders, issues, workflow definitions, releases and external systems are excluded.

### Dependencies, invariants and final exit

- Re-fetch all live heads, complete recursive trees, target blob SHAs, task packets/status rows, active issues, workflow runs/jobs and artifact lists before acting. Serialize writes per repository. Read back every modified file and inspect the complete diff.
- Preserve action pins, branch main, contents: read, Flutter 3.47.2, Java 17, Gradle 9.3.1, existing parser strictness, exact task packet extraction, Source Validation API verification, Android identity/debug certificate checks and artifact integrity. No privilege escalation or workflow self-write.
- No new dependencies or lockfile edits. No App feature changes. No change to .github/workflows/jexfyz-app-debug-build.yml or .github/workflows/jexfyz-app-build-trigger.yml.
- Never run Stage B until both Stage A validations succeed on the same SHA and the active task packet/status row are exactly consistent.
- Do not start a Release. The former conditional 2026-12-06 Release authorization did not mature because task 003 failed; it is not carried into this fresh successor task. A later Release requires a separate explicit owner instruction bound to a successful new APK/artifact.
- Package closeout is componentized: Stage A code/CI; Stage B Debug build/QC/artifact; LOGOS preserved as previously verified; each Firmware/hardware/physical item remains blocked or waiting on concrete owner evidence. Do not claim blanket JE/LOGOS completion if any gate fails, is skipped, expires or remains unverified.
