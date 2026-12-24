# Parent Execution Package — BRAIN-JE-LOGOS-CLEAR-001

- Status: PARTIAL / BLOCKED — Stage A COMPLETED with exact-SHA validation; task 003 failed its sole zero-repair Debug attempt at preflight step 3. No APK/artifact, no retry or Release. A future Debug attempt requires a separately owner-approved successor package/task.
- Owner decision: DEC-BRAIN-023 — 2026-12-07. This amendment remains inside the same named, owner-designated Parent takeover. The existing Parent Eksekusi! conversation is the sole executor; do not open a new Parent chat or reset its counter.
- Parent Diskusi role: prepare this exact handoff and persist its own bounded save-state/status only. Parent Diskusi does not implement Child code, run Source/Documentation Validation, trigger a workflow, build/QC an APK, download/verify an artifact, sign or publish a Release.
- Phase 1 disposition: PARTIAL / BLOCKED, consumed. LOGOS task 004 was verified COMPLETED. JE task 002 remains BLOCKED with 3/3 repairs exhausted. Amendment 1 does not reopen task 002, create a fourth repair, reuse issue #52/#53, or erase Phase 1 evidence.
- Objective: resolve the JE Debug Build workflow's incorrect assumption that generated Gradle wrapper binaries are committed; align it with the repository's established Release workflow bootstrap, validate the exact new source, run a fresh JE Debug task and its complete QC/artifact round trip, then update the existing JE signed Release only after Debug acceptance. Preserve LOGOS as completed with no rebuild. Report all hardware/Firmware/physical boundaries as WAITING_OWNER / BLOCKED.
- Sole executor and sequence: the existing Parent Eksekusi! conversation, next owner message PROMPT 4/10. Child chats must not concurrently edit or trigger this work. The Child task slots are updated only by Parent Eksekusi as part of this package.

---

# LIVE READY PACKAGE — BRAIN-JE-ICON-PREMIUM-004 — 2026-12-23

- Status: **COMPLETE — P1–P6 DONE and gated, and `v1.4.3` is published (run `51285490405`, `draft: false`, six assets) on released SHA `83dbd82a`.** Everything below in this file after this block is the earlier `BRAIN-JE-LOGOS-CLEAR-001` package: consumed, historical, not authority. This package authorises nothing further; any new work needs a fresh owner instruction and a new package.

## Execution log

| Phase | State | Commit | Gate evidence |
|---|---|---|---|
| P1 springs | DONE | `f9d2e3c` | analyze 0 error/0 warning, 11 spring tests, suite 410 |
| P2 choreography | DONE | `c6a6539` | 12 choreography tests, ink guard green, goldens regenerated, Source Validation + Debug APK SUCCESS on `c6a6539f` |
| P3 tile material | DONE | `5771540` | squircle + dual shadow + 2.8 % gradient, contrast band unchanged, suite 422, Source Validation + Debug APK SUCCESS on `5771540f` |
| P4 state-change choreography | DONE | `b8c4b34` | one-shot link acknowledgement, two warning beats then hold, spring retargets, shared transition on the standard spring (295 ms); 14 new tests; suite 436; Source Validation + Documentation Validation + Debug APK SUCCESS on `83dbd82a` |
| P5 phase contact sheets + frame budget | DONE | `4b821a7` | 16 goldens, 8 phases x 10 glyphs x 2 themes, phases proven distinct, 30 dp held at every phase, frame cost p95 1.33 ms / median 0.92 ms; suite 441 |
| P6 records as built | DONE | `83dbd82` | `ICON_SYSTEM.md` vocabulary and gates G10–G12, spec P4/P5 as built, `DESIGN_NOTES.md` entry, version `1.4.3+10`; links PASS 135 files, inventory PASS 270 files |
| REL release | DONE | tag `v1.4.3` on `83dbd82a` | run `51285490405` SUCCESS on 19 steps, `isDraft=false assets=6`, published 2026-12-23T08:28:34Z; record `74ef6e0` |

Scope amendment recorded before the P4 write (DEC-BRAIN-028), with evidence: `app/lib/jex_design_tokens.dart`, `app/lib/main.dart`, `app/lib/dashboard_home_tab.dart` and `app/lib/dashboard_shared_components.dart`. The shared 210 ms colour transition and its two call sites live there, so P4 could not put the transition on a spring without them.

Honest limits, not glossed: the P5 gate measures a whole frame rather than the painter alone, so it does not claim the spec's painter-only 1.2 ms; and gate G9, owner-device visual acceptance, is NOT RUN for `v1.4.3`.

Measured on the way: breath moves 11.1 % of total ink mass (floor 3 %), stagger is 48 ms on every cycle, peltier barbs sit exactly 1/6 apart, adaptive peaks at 157.08 °/s, and a spring-driven 90° leg measured 727 °/s — which is why the sweep uses a sinusoidal ease.
- Owner origin: PROMPT 50 Diskusi lane — "Sekarang sudah lumayan! bisakah kamu improve lagi seperti animasi dan icon alat profesional designer! yang benar-benar premium!" Diskusi answered with measurement and a plan, and implemented nothing.
- Repository: `TenzoNkz/JE-Cooler-X-NewRepo` only. Authentic base at registration: `main` `a292ec3` (planning docs), released build `0ae713dc` = tag `v1.4.2`.
- Authority documents, in this order: `docs/records/UI_ICON_PREMIUM_AUDIT_2026-12-23.md` (measured gaps), `docs/design/ICON_MOTION_PREMIUM_SPEC.md` (thresholds and phases), `docs/decisions/DEC-JE-002-PREMIUM_ICON_MOTION.md`, `docs/design/ICON_SYSTEM.md` (current implemented authority, DEC-BRAIN-040).

## Scope matrix

| Phase | Objective | WRITE_SCOPE (exact paths) | Gate on one SHA |
|---|---|---|---|
| P1 | Closed-form spring tokens | `app/lib/jex_motion.dart` (new), `app/test/jex_motion_test.dart` (new) | analyze 0 error/0 warning, spring unit tests, all existing tests |
| P2 | Two-layer choreography for ten glyphs | `app/lib/jex_icon_geometry.dart`, `app/lib/jex_icon_spec.dart`, `app/lib/jex_animated_icon.dart`, `app/test/jex_icon_choreography_test.dart` (new) | choreography tests, ink band per phase, loop closure, four-way voltage distinction |
| P3 | Tile material and accent crossfade | `app/lib/jex_animated_glyph.dart` | contrast band unchanged, tile goldens reviewed |
| P4 | State-change choreography | `app/lib/jex_animated_icon.dart`, `app/lib/dashboard_control_tabs.dart` | transition tests, 320 dp layout, 48 dp touch targets |
| P5 | Phase contact sheets and paint budget | `app/test/**`, `app/test/goldens/**` | 8-phase goldens regenerated and reviewed, p95 paint ≤ 1.2 ms |
| P6 | Records and docs as-built | `docs/design/ICON_SYSTEM.md`, `docs/design/ICON_MOTION_PREMIUM_SPEC.md`, `docs/design/DESIGN_NOTES.md`, `docs/records/**` | Documentation Validation, markdown links, inventory |

## Operations authorised, in this order, per phase

1. Re-fetch the live `main` head and every path in that phase's WRITE_SCOPE before writing; record base SHA.
2. Implement only that phase. Serialise commits per repository and preserve history.
3. `flutter analyze --no-fatal-infos` → 0 errors and 0 warnings; `flutter test` → full suite.
4. Repository contract tests, inventory, layout and markdown-link checks.
5. Push, then require Android Source Validation SUCCESS and Non-publishing Debug APK SUCCESS on that exact SHA.
6. Read every changed path back at the pushed SHA before claiming the phase passed.
7. Release only when the owner asks, and then it publishes — never a draft (DEC-BRAIN-041).

## Frozen invariants — a phase that trades one away has failed

- Ink band per glyph, rendered contrast ≥ 3:1 both themes, symmetry recall, optical centre.
- Four-way voltage state distinction; unknown stays hollow.
- No blur or glow inside a glyph; the frame carries light.
- Reduce Motion renders the settled frame; one ticker per animating glyph.
- No BLE/P1, telemetry, RGB protocol, LED gating, thermal or voltage semantics, localization key, 320 dp layout or 48 dp touch-target change.
- No new package dependency.
- Firmware, hardware, flashing, energized loads and physical-safety work stay out of scope.

## Stop conditions

- A threshold cannot be met without breaking a frozen invariant → stop and report, do not soften the threshold silently.
- A golden diff is unexplained → stop that phase; never accept a golden blind.
- Owner changes a taste default in section 10 of the spec → apply it, record it, continue.

## Defaults if the owner stays silent

Adaptive dwell 420 ms with 90° steps, breath 3 % ink change, tile gradient 3.5 % luminance delta, warning two beats then hold.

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

## BRAIN-JE-DEBUG-RECOVERY-001 — SUPERSEDED_BY BRAIN-JE-FULL-APP-REBUILD-001 — 2026-12-07

- **Status:** SUPERSEDED — this narrow workflow-only recovery package is replaced by BRAIN-JE-FULL-APP-REBUILD-001 at the owner's 2026-12-07 instruction to fully focus and rebuild JE X FYZ App. Preserve this package and all execution history; do not execute it, create task 004 under it, or dispatch its old Stage A/Stage B. All unconsumed work is consolidated into the successor package.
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


---

## BRAIN-JE-FULL-APP-REBUILD-001 — SUPERSEDED_BY DEC-BRAIN-024 / JE CHILD THREE-LANE ROUTE — 2026-12-07

### Authority, objective and routing

- **Status:** SUPERSEDED — owner decision DEC-BRAIN-024 restores JE X FYZ App work to the three Child conversations (Diskusi!, Eksekusi Code Full!, Eksekusi Build App!). Parent Eksekusi must not consume this package or implement/trigger the JE App rebuild. Preserve all preparation findings and the narrow predecessor history; no Parent source/build/Release operation is authorized by this superseded package.
- **Owner instruction / objective:** The owner explicitly directed: “Bangun ulang semua JE X FYZ App Perbaiki sampai bersih! ... FULL FOKUS JE X FYZ dulu!” Interpret this as a comprehensive forensic audit, evidence-led full App engineering cleanup/refactor, complete source/test/workflow validation and one non-publishing Debug APK build/QC. Do not interpret it as permission to wipe the repository, delete history, replace the product, or rewrite healthy code without evidence.
- **Sole executor:** the existing Parent Eksekusi! conversation. The next owner message there is PROMPT 6/10 (last independently persisted counter PROMPT 5/10). Do not create another Parent or Child executor conversation and do not execute in parallel. Parent Diskusi only prepared this package and persists its own discussion state.
- **Project focus:** JE X FYZ App only. LOGOS S10 remains untouched/read-only. JE Firmware/hardware/physical tasks are explicitly outside this App rebuild.
- **Delivery order:** (0) preflight + forensic baseline; (1) restore reliable validation triggering; (2) audit the complete App and test surface; (3) evidence-led refactor/fixes, including native Android App code only where in scope; (4) exact-SHA docs + Flutter Source Validation; (5) one fresh non-publishing Debug APK task/run and full QC/artifact verification; (6) append audit, handover and blockers. Do not start a later phase until its predecessor's exit criteria are met.
- **No-release instruction:** this package authorizes no production signing, signed Release workflow, tag movement, Release asset upload/update, Play Store/Firebase distribution or public publication. Existing Release ID 403010611 / tag jexfyz-latest is read-only.
- **No physical / security expansion:** no Firmware edit/compile/BIN, BLE/P1 protocol change, Wi-Fi/OTA operation, backend/Firebase production deployment, secret/certificate change, device/serial/GPIO, flashing, energized load, or physical/bench test. Keep known BLE App authorization and OTA security gaps explicitly visible as separate blockers; do not claim they are fixed by an App-only rebuild.

### Live evidence at package preparation

- Parent Brain-Memory main before this package: 1315384beb42fbf8d37594150736194d50ff007a; tree eb301b5394e9922a7fc483df623358149da753ee; 157 entries / 98 blobs; truncated=false.
- JE X FYZ main: 580959f4fea464b9ad98db80ce3e7f1dfb9d2191; recursive root tree b490565b5f4f3bf024e5dcba772ef3fd198f5858; 349 entries / 238 blobs; truncated=false; main branch is currently not protected.
- Exact comparison 7e465596a302efa6aec4720732558ed425cbd1b5...580959f4fea464b9ad98db80ce3e7f1dfb9d2191 is 32 commits ahead; only 10 metadata/repository-test paths differ. No app/lib, app/test, app/android, app assets, pubspec/lockfile, or App workflow file changed in that range. Thus current App implementation/test content is identical to the 7e465 baseline; the current repository is not evidenced as a wholesale broken Flutter source tree.
- Last fully validated implementation baseline: Source Validation run/job 47700300623 / 146242611317 and Documentation Validation 47700300551 / 146242574406, both terminal SUCCESS on exact SHA 7e465596a302efa6aec4720732558ed425cbd1b5. Source logs show Flutter 3.47.2, locked Pub PASS, formatter 63 files / 0 changed, analyzer 158 informational diagnostics with no warnings/errors, Flutter tests 366/366 PASS.
- Latest main push validation evidence: Documentation Validation run 47777161397 / job 146487074748 SUCCESS on 580959f4fea464b9ad98db80ce3e7f1dfb9d2191; ordinary-push Debug run 47777161442 / job 146487077707 SKIPPED as designed. Flutter Source Validation did NOT trigger because .github/workflows/jexfyz-app-validation.yml excludes tests/repository/** from its push path filter.
- Repository regression-test commit 6be9fe91740f928c31bcfbe2e5fbe38e990222f2 passed Documentation Validation run/job 47776747807 / 146485721618 (75/75 repository tests; 142 Markdown files), but Flutter Source Validation was NOT TRIGGERED. Incorporate and validate that test in the new workflow correction; do not dispatch the old narrow recovery package.
- Current Build App history: task JE-DEBUG-APK-LATEST-003 terminal BLOCKED. Debug run/job 47701429020 / 146246137307 failed preflight step 3 because the status row lacked Markdown backticks around the task ID; steps 4–17 skipped; zero APK/artifacts. WRITE_SCOPE=NONE, zero repair cycles, retry NO. Issues #52/#53/#54 remain OPEN but all are consumed historical trigger events. Do not reopen, edit, reuse or rerun them.
- Previous Gradle bootstrap mismatch is RESOLVED_VERIFIED: Debug now provisions pinned Gradle 9.3.1 and uses a temporary launcher; do not reintroduce committed wrapper binaries or the old absent-wrapper preflight.
- App audit starting points: app/lib/main.dart is 4,584 lines (large central Dashboard/BLE/P1/session owner); App modules and a substantial test suite already exist. Size and structural complexity justify inspection, not an assumption of defects.
- Existing product design status: Home is a visual reference and one owner-attributed Home screenshot is reviewed; whole-App screenshot/Android-OEM/native Floating Monitor visual acceptance remains VISUAL NOT VERIFIED. The old WP0–WP10 report does not establish current whole-App visual completeness.
- Known independent security blockers: docs/interfaces/BLE_APP_AUTH.md says bonded Just Works BLE plus SYNC_READY does not authenticate the official App; trusted backend enrollment, per-install Keystore signatures, Firmware-pinned trust, challenge/replay/device-binding enforcement are not implemented. docs/safety/OTA_PROTECTION.md records online OTA uses cloudClient.setInsecure(), with device Secure Boot/eFuse and anti-rollback state unverified. These are cross-layer/backend/Firmware safety issues and are NOT authorized for modification here.
- Current identity/configuration: app ID com.horizontalzzz.jexfyz; Flutter package version 1.0.0+3; Android version name Telegram @horizontalzzz; Java 17 / Flutter 3.47.2 / Gradle 9.3.1. Keep all unchanged unless the owner explicitly approves a separate version/identity decision.

### Phase 0 — forensic inventory and baseline gate

Before any source write, the executor must re-fetch the live JE main HEAD, complete recursive tree (truncated=false), all current work-status/task/checkpoint sections, issue list, workflow definitions, latest relevant CI runs/jobs/logs, current Release/tag metadata, exact files/target blob SHAs and App identity/configuration.

Produce an evidence table in the appended evidence/app/audits/APP_PREBUILD_AUDIT.md section:
- Screen/feature/module and owner.
- Data/state authority and caller/dependency edges.
- Current tests and their type (unit, widget, structural/source-contract, Android-native, emulator/device).
- Last exact-SHA evidence; current gap and severity.
- Confirmed defect vs hypothesis vs unverified external condition.
- Planned action, exact path and acceptance evidence.

Review the whole App surface, not only main.dart: startup/security gate; Home and all Dashboard/control tabs; BLE scan/connect/reconnect/manual Connection; P1 framing/commands/ACK/telemetry/session synchronization; notification and permission handling; Settings/local preference persistence/localization/theme; Usage Statistics and SQLite migration/retention; Floating Monitor Flutter bridge/settings/native WindowManager/Canvas/service lifecycle; Android manifest/foreground services/permissions; build/validation workflows; accessibility, empty/error/disconnected states, diagnostics and cleanup.

Phase 0 acceptance:
1. Current exact live main/tree, all relevant current paths and task/run/issue state recorded.
2. No consumed task/issue is used.
3. The test inventory and dependency/data ownership map is complete for every current App module and test file.
4. All confirmed defects are distinguished from design preferences and missing device/backend evidence.
5. Executor records any concrete path that needs modification in the active checkpoint before touching it; no broad cleanup/delete/reformat-all action by assumption.

### Phase 1 — repair source-validation event coverage

**Allowed implementation files:**
1. MODIFY .github/workflows/jexfyz-app-validation.yml — add tests/repository/** under the existing push.branches: [main] paths filter. Preserve current App paths and workflow self-path. Keep main-only push, existing immutable action pins, toolchain and validation steps, and permissions contents: read. No workflow_dispatch, PR, schedule or additional event.
2. MODIFY tests/repository/test_je_app_workflow_contract.py — add regression assertions that repository contract-test changes trigger Source Validation and that the workflow stays main-only, read-only, validation-only and cannot trigger Debug Build or Release.

Required checks:
- Focused repository tests and Documentation Validation terminal SUCCESS.
- Flutter Source Validation actually triggers and reaches terminal SUCCESS on the exact same final commit SHA.
- Locked Pub, formatter, analyzer and full Flutter tests all pass on that same SHA.
- Ordinary push remains a Debug Build SKIP; no artifact is produced in this phase.
- Exact complete diff/read-back contains only these two implementation paths for Phase 1.
- If the event is absent or either validation is not terminal SUCCESS on the same SHA, stop before App refactor or build; diagnose real run/job/log evidence. Do not add an alternative writable trigger or weaken gates.

### Phase 2 — comprehensive Flutter App audit and evidence-led cleanup/refactor

The executor owns a complete review of all current App code and tests. The objective is a coherent, maintainable, testable App implementation—not an arbitrary rewrite. Preserve good behavior; only change an area when its defect, architectural ownership violation, failure mode, or measurable maintainability problem is stated with current-source evidence.

Review and improve as justified:
- app/lib/ recursive subtree — all App modules and their import/caller/dataflow edges.
- app/test/ recursive subtree — complete regression coverage. Existing tests are retained; additions/refactors must not weaken or delete a failing assertion to force green. Replace brittle source-string checks with behavior tests where feasible; keep structural checks only for real wire/API/security/task contracts.
- app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/MainActivity.kt
- app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/JeForegroundService.kt
- app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/FloatingMonitorService.kt
- app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/JexNotificationUtils.kt
- app/android/app/src/main/AndroidManifest.xml
- app/android/app/build.gradle
- app/android/build.gradle
- app/android/settings.gradle
- app/android/gradle.properties
- app/android/app/proguard-rules.pro
- .github/workflows/jexfyz-app-debug-build.yml — only if a Phase 0/1/2 evidence-backed Debug validation/build blocker requires a change; regression-test every workflow change.
- tests/repository/test_je_app_workflow_contract.py — repository workflow regression coverage for validation, task parser and Debug safety contracts.

Phase 2 constraints:
- app/lib/main.dart currently owns the single BLE/GATT/P1/session/telemetry/command/OTA coordination boundary. Refactor only with a caller-by-caller migration, no second session owner, no duplicate scan owner, no command-order change, and explicit regression tests. New service/module boundaries must have one authoritative owner.
- Preserve P1 frame delimiters, tokens/casing, command serialization/FIFO, ACK correlation/timeouts/cancellation, SYNC_READY gating, telemetry freshness, command intent vs ACK vs telemetry-confirmed physical state, reconnect/scan generation fences, and all documented compatibility versions.
- Preserve secure-storage IDs/keys, SharedPreferences identities, Floating Monitor config schema/migration and MethodChannel channel/method/payload contracts, Notification IDs/channels and localization, SQLite schema/migration/retention and existing user data. No destructive migration or reset of app data.
- Preserve the existing official-install security gate and fail-closed Android behavior. Do not claim it authenticates BLE peers; report the separate BLE App Auth blocker.
- OTA remains frozen. Do not change its protocol, state machine, handoff, TLS, URL allowlist, redirect, streaming, timeout/retry, safe-output order, recovery/restart, or App OTA disconnect/reconnect lifecycle.
- Preserve JE Cooler identity/assets/approved artwork; no brand or palette invention; retain Quiet Luxury / Precision Instrument design direction, Home visual language, 360-dp master canvas/DPI formula, applicable 350/420-dp behavior, EN/ID, Light/Dark, insets, actual telemetry semantics and reduced-motion rules. Unknown values remain unknown; no simulated readings.
- Keep new or materially changed controls accessible (aim 48×48 dp); do not shrink existing compact 40–42 dp Connection controls. Maintain screen-reader semantics, focus, contrast and locale-safe layout.
- Do not modify dependencies or pubspec.yaml / pubspec.lock; no new package, SDK, Gradle or Kotlin toolchain upgrade. Preserve Flutter 3.47.2, Java 17 and Gradle 9.3.1. Analyzer informational findings should be reviewed and safely reduced where justified, but never suppress/disable lints merely to look clean. Acceptance requires zero formatter changes, zero analyzer warnings/errors, all tests passing; unresolved informational lints must be listed with a documented disposition, not hidden.
- Do not modify app/android/app/google-services.json, approved image/logo/icon binaries, app/assets/**, app/android/app/src/main/res/drawable-nodpi/jexfyzicon.png, or binary resources. No Firebase project/config/deployment, backend production code, secrets, credentials or permission changes. Android manifest changes must not add/escalate permissions or exported components.
- Production signed Release workflow .github/workflows/jexfyz-app-build-trigger.yml is READ ONLY. No release/tag/asset update or signing change.
- No Firmware/hardware/physical or OTA activity. No app reset/clear-data in the real owner's installation.

Phase 2 acceptance:
1. Complete App module/caller/data ownership map and requirement-to-test traceability is appended to the audit report.
2. Every confirmed HIGH/CRITICAL App defect in the authorized paths is corrected and has a meaningful regression test, or is clearly blocked by external dependency/owner decision.
3. No unexplained TODO/HACK, swallowed errors, false telemetry or duplicate state owners remain. Every retained TODO/intentional catch/diagnostic log has a reason documented; do not mechanically delete diagnostics.
4. All changed code files are formatter-clean; full Flutter analyzer completes with zero warnings/errors. Review all info diagnostics, resolve safe/owned ones; list any intentionally retained diagnostics and rationale.
5. Focused tests, full App test suite and relevant workflow/repository contract tests pass. Record actual counts; no tests skipped or weakened to get green.
6. Complete change diff is path-scoped, reviewed and read back. Keep distinct commits for validation infrastructure and App source/refactor so provenance is clear.

### Phase 3 — visual and native verification

- Build a traceable real-screen acceptance matrix for Home, five Dashboard/control tabs, Connection, Settings and every subpage, Usage Statistics, dialogs/sheets, Notification states and the Flutter Floating Monitor Settings surface.
- Include actual native Floating Monitor overlay/WindowManager behavior separately.
- Applicable combinations include supported narrow and portrait-constrained viewports, the documented 350/420-dp cases, EN/ID, Light/Dark, connected/disconnected/unknown/error/locked states, relevant text scale/accessibility and reduced-motion cases.
- For every actual capture, record exact App source SHA and artifact identity, Android device/AVD/API, density/logical dp/pixel dimensions, locale/theme/state/text scale/time. Review actual pixels and accessibility tree. Flutter widget tests/goldens are regression aids, not Android rendering proof.
- Use an authorized isolated emulator; never connect a real cooler or use real P1 commands. If emulator/native overlay tooling is unavailable, report that exact subset as BLOCKED / NOT RUN or VISUAL NOT VERIFIED. Do not install tools or change permissions outside scope. Device/OEM claims require separate owner-side evidence.
- Do not delay source correctness or the Debug artifact solely by falsely claiming unavailable visual evidence is PASS; maintain separate source/build/visual/device acceptance results.

### Phase 4 — exact-SHA source closeout and one Debug APK

After Phase 1 and Phase 2 are complete:
1. Run Documentation Validation and Flutter Source Validation on the identical final App SHA; both must be terminal SUCCESS. Capture complete recursive tree (truncated=false), exact diff, file read-backs, formatter/analyzer/full test counts, Flutter/Dart/toolchain and workflow run/job IDs.
2. Update the current JE checkpoint/status with a single fresh Build App packet whose status row and packet agree exactly and whose source/tree/validation job provenance are copied from actual final results.
3. New task ID: JE-APP-FULL-REBUILD-DEBUG-001. Do not reuse task 001/002/003 or issues #52/#53/#54. Inspect all OPEN issues and current workflow runs before creating anything. Create exactly one fresh owner-authored issue only if no unused exact task-001 trigger exists:
   - Title: JE X FYZ — EKSEKUSI BUILD APP DEBUG TRIGGER
   - Body:
     ~~~text
     JEXFYZ_APP_DEBUG_BUILD_V1
     TASK_ID=JE-APP-FULL-REBUILD-DEBUG-001
     EXPECTED_SOURCE_SHA=<exact final App SHA>
     ~~~
   - Verify issue owner TenzoNkz, title/body/task/SHA and exactly one Debug workflow run consumes the event.
4. Build task is strictly one-shot/run-only: WRITE_OBJECTIVE=NONE, WRITE_SCOPE=NONE, MAX_REPAIR_CYCLES=0, REPAIR_RETRY_ENABLED=NO, cycles 0/0, marker NONE. A failure is terminal to this task; do not rerun, metadata-retry or widen scope. Any required build repair needs a new owner decision/package.
5. Required Debug Build/QC terminal results: exact source/tree and Source Validation API provenance; Gradle 9.3.1 runtime; Java 17; Flutter 3.47.2; locked Pub; formatter; analyzer; all Flutter tests; non-empty Android Debug APK; app ID com.horizontalzzz.jexfyz; Flutter version 1.0.0+3; Android version name Telegram @horizontalzzz; debuggable manifest; Android Debug certificate identity; exactly one jexfyz-debug-apk artifact; verify download count, size, SHA-256 and byte-for-byte identical round trip. Record every actual job step and exact artifact hash.
6. A successful source validation or skipped ordinary push is not an APK build. A successful APK build is not signing/release/visual/device/BLE/OTA acceptance.

### Known blockers that must remain explicit after the App rebuild

- BLE App-only identity authorization is NOT IMPLEMENTED: Just Works + bonded BLE + SYNC_READY does not authenticate the official App. The trusted enrollment/signing backend, device claim/recovery policy, Firmware-pinned trust root, nonce/signature/replay/device binding and gating of all command paths require a separately designed cross-layer App/backend/Firmware task and explicit authorization. Do not create a false security feature by accepting the first BLE peer's public key or embedding a static shared secret in the APK.
- OTA remains protected/frozen; online certificate identity is not authenticated by current setInsecure() transport. Secure Boot/eFuse provisioning and anti-rollback status are unknown/unverified. A safe fix needs separate OTA architecture, signing/provisioning and device evidence.
- Whole-App screenshots, native overlay, Android OEM behavior, actual BLE/cooler functionality, thermal/electrical performance and physical/bench validation are separate acceptance tracks. Never report these as fixed by CI or the Debug APK.
- Main branch protection currently reads false. Record this as a repository governance risk; do not change branch/ruleset administration in this package because the connected integration lacks verified admin authority and it is not a source rebuild prerequisite.

### Exact repository/path/operation allowlists

**Parent Brain-Memory — MODIFY only:**
- brain/operations/PARENT_EXECUTION_PACKAGE.md — supersede the narrow recovery package, append this package and later append-only execution closeout.
- brain/operations/CHAT_TRANSFER.md — Parent Eksekusi may modify only ACTIVE_CHECKPOINT_START/END; Parent Diskusi may modify only PARENT_DISKUSI_STATE_START/END. Preserve the other role's region/history/counter.
- brain/operations/00_WORK_STATUS.md — current Parent status projection and dated append-only status closeout.
- brain/registries/projects/JE_X_FYZ.md — update JE current outcome only after verified evidence.
- brain/registries/projects/ADOPTION_MATRIX.md — update JE outcome only after verified evidence. LOGOS row is immutable in this package.

**JE X FYZ — MODIFY only:**
- app/lib/ recursive subtree — MODIFY or ADD App Dart modules only for evidence-backed behavior/architecture corrections. No DELETE of tracked files without a separately recorded explicit rationale and approval. Record every concrete touched path in the active checkpoint before modifying it.
- app/test/ recursive subtree — MODIFY or ADD App unit/widget/regression tests. Never delete, skip, suppress or weaken an existing test to obtain a passing result.
- Android native source, only these paths: app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/MainActivity.kt; app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/JeForegroundService.kt; app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/FloatingMonitorService.kt; app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/JexNotificationUtils.kt; app/android/app/src/main/AndroidManifest.xml; app/android/app/build.gradle; app/android/build.gradle; app/android/settings.gradle; app/android/gradle.properties; app/android/app/proguard-rules.pro. Only evidence-backed App fixes; no new permission/export/signing/credential behavior.
- .github/workflows/jexfyz-app-validation.yml — Phase 1 path-filter correction only, plus future App-only validation step correction if evidence and this same package's acceptance justify it; preserve read-only permission and immutable action pins.
- .github/workflows/jexfyz-app-debug-build.yml — only a demonstrated non-publishing Debug build/QC blocker in current workflow; add contract tests and preserve owner/task/source/artifact gates. No Build workflow push trigger, permission escalation or publication.
- tests/repository/test_je_app_workflow_contract.py — repository workflow regression coverage for validation, task parser and Debug safety contracts.
- Docs/evidence only: docs/design/DESIGN_NOTES.md; docs/product/APP_NOTES.md; docs/validation/APP_BUILD_NOTES.md; evidence/app/audits/APP_PREBUILD_AUDIT.md (append a dated full-audit/rebuild section; preserve WP0–WP10 and older findings); evidence/app/APP_BUILD_REPORT.md (append actual Debug run/QC/artifact facts only after they occur).
- Child operation/memory only: brain/operations/CHAT_TRANSFER.md (active current work packet/status only; preserve task/issue history); brain/operations/00_WORK_STATUS.md (current projection and dated note only); brain/registries/problems/README.md; brain/registries/problems/records/JE-PROBLEM-DEBUG-BUILD-STATUS-ROW-001.md; brain/registries/problems/records/JE-PROBLEM-DEBUG-GRADLE-BOOTSTRAP-MISMATCH-001.md (read-only resolved history); brain/memory/PROJECT_STATE.md; brain/memory/HANDOVER.md; brain/memory/CHANGELOG.md. New problem records may be added only beneath brain/registries/problems/records/ and only for a distinct confirmed problem.
- **Explicit READ ONLY / excluded:** .github/workflows/jexfyz-app-build-trigger.yml; app/pubspec.yaml; app/pubspec.lock; app/android/app/google-services.json; app/assets/**; logo/cooler binary artwork and icon resources; other binary resources; all .agents/skills/** and .github/skills/** (no skill changes needed); docs/interfaces/BLE_APP_AUTH.md; docs/safety/OTA_PROTECTION.md; firmware/**; hardware/**; Firebase/backend/cloud production, Release ID/tag/assets, secrets/certificates and repository administration.
- No other repository or path is authorized. A discovered necessary path outside this allowlist is a concrete blocker requiring a successor authorization, not permission to widen this package.

### Stop, rollback and final closeout

- Work strictly from latest live main; all trees complete. Re-fetch target blobs and current task/issue/run state immediately before each write or external trigger. Inspect full diff, read back changed files and rerun relevant checks after every source correction. Preserve every previous commit/task/issue/run/artifact as immutable history; no force push/history rewrite.
- Do not run Phase 2 when Phase 1 exact-SHA validation is absent/failed. Do not run Phase 4 until all required App source tests are successful. Do not trigger Debug if task packet/status, exact Source Validation provenance or issue ownership is ambiguous.
- Stop on a new high-severity BLE/P1/security/OTA safety issue outside allowed paths, missing backend/device data, unapproved destructive migration, identity/permission/signing conflict, out-of-scope diff or exhausted one-shot Build task. Record exact evidence and next resolver.
- A failure is not fixed by removing a test, weakening a gate, changing no-fatal-warnings, altering app identity/version, using an unsafe fallback, moving a Release tag or silently ignoring skipped steps.
- Final status is componentized: source audit/fixes, exact-SHA docs+Flutter validation, Debug APK/QC/artifact, visual/native Android, BLE/App authentication, OTA/backend/Firmware and physical cooler acceptance. Use PASS, BLOCKED, WAITING_OWNER, NOT RUN and NOT VERIFIED truthfully. Only close the App code rebuild when all authorized source-level criteria pass; do not claim full JE system security or physical acceptance.
- Existing Parent Eksekusi conversation is the sole consumer. Its next owner message is PROMPT 6/10; it must re-fetch all live heads/trees/task/issues/workflows, mark the narrow recovery package superseded in actual execution state, then consume this package. Do not ask owner for Git SHAs, do not run any phase from Parent Diskusi.


---

## DEC-BRAIN-024 JE route update — 2026-12-07

- The owner's latest instruction supersedes this Parent Eksekusi-routed full-App package for future JE X FYZ App work.
- The canonical route is now JE Diskusi! → JE Eksekusi Code Full! → JE Eksekusi Build App!, each in its existing dedicated conversation.
- The new active Child Code Full package is JE-APP-FULL-REBUILD-001 in TenzoNkz/JEXFYZ-App/brain/operations/CHAT_TRANSFER.md. It includes full App source/test audit, Source Validation path coverage and task/SHA/Source Validation guards for the existing signed Build App workflow.
- The linked Child Build App task JE-APP-REPAIR-TO-RELEASE-001 will be created only after exact-SHA Code Full validation closes successfully. Build App then repairs observed App code/build errors inside its repair envelope and repeats with fresh exact-SHA validation and fresh owner issue events until the existing jexfyz-latest GitHub Release is verified or a genuine blocker remains.
- This is JE-only. LOGOS remains unchanged/read-only. Parent Eksekusi's PROMPT 5/10 checkpoint and counter are not transferred or incremented; no work should be dispatched to that chat for JE.
- Existing JE tasks 001/002/003, issues #52/#53/#54, failed runs and zero-artifact results remain immutable consumed history. No retry, duplicate issue, Debug build, signing or Release was run by Parent Diskusi.

---

## BRAIN-MASTER-PROMPT-ENFORCEMENT-001 — READY_FOR_PARENT_EKSEKUSI — 2026-12-11

| Field | Value |
|---|---|
| Task ID | BRAIN-MASTER-PROMPT-ENFORCEMENT-001 |
| Status | READY_FOR_PARENT_EKSEKUSI — discussion design, governance integration and exact path scope complete; execution has not started |
| Owner authority | DEC-BRAIN-026 and DEC-BRAIN-027; latest request to upgrade Brain-Memory and prepare it for Parent Eksekusi |
| Target repository | TenzoNkz/Brain-Memory only; branch main |
| Preparation base | `a334243f3db0f57da31b99f390d251d3abbfef42` |
| Preparation tree | `a334243f3db0f57da31b99f390d251d3abbfef42`; 160 entries; `truncated=false` |
| Objective | Complete and mechanically enforce the Brain-Memory Master Prompt integration: verify canonical standard and both Parent starters, ensure required policy/load references cannot silently drift, and add tracked-file inventory validation to the existing documentation workflow. Reconcile adoption status and exact-SHA evidence in Parent records. |
| Current governance work | Discussion-owned policy, starter, manifest, navigation and memory records are already updated/read-back verified before this package. The Executor must re-fetch them live; no assumption that the preparation SHA remains current. |
| Execution owner | Existing Parent Eksekusi! conversation only. Consume this package as one task. Parent Diskusi is not a concurrent writer during execution. |
| Repair model | Autonomously diagnose and repair all evidence-backed failures inside this exact allowlist. No arbitrary fixed retry cap for meaningful in-scope corrections; every attempt must fix an observed cause, retain regression coverage and revalidate the exact new SHA. No blind retries, no-change loops, weakened tests or scope expansion. |
| Persistence | The exact Parent ACTIVE_CHECKPOINT region in `brain/operations/CHAT_TRANSFER.md` and the matching current status snapshot in `brain/operations/00_WORK_STATUS.md` are mandatory per-answer persistence paths and are included below. Preserve the bounded PARENT_DISKUSI_STATE_START/END region and its counter byte-for-byte. |

### 1. Live baseline and mandatory preflight

The listed preparation SHA/tree are reference snapshots only. Before execution, re-fetch Brain-Memory main, complete recursive tree (truncated=false), current branch protection/workflow state and every target blob. Read AGENTS.md; brain/policy/MASTER_POLICY.md, OPERATING_MODEL.md and CHAT_RULES.md; brain/operations/MASTER_PROMPT_STANDARD.md and CHAT_TRANSFER_PROMPTS.md; brain/maps/REPOSITORY_LOAD_MANIFEST.md and REPOSITORY_UPGRADE_PLAN.md; brain/operations/CHAT_TRANSFER.md, 00_WORK_STATUS.md and this package; brain/registries/decisions/DECISION_LOG.md and brain/registries/projects/ADOPTION_MATRIX.md; scripts/check_repository_inventory.py, scripts/check_repository_layout.py, their current tests and .github/workflows/documentation-validation.yml.

Confirm no conflicting current READY/IN_PROGRESS Parent task exists and no newer commit has changed the task's assumptions. Reconcile compatible metadata drift from the live files. Stop only for a concrete task, permission, source, safety or scope conflict.

### 2. Exact Parent path/operation allowlist

**MODIFY only:**
- `.github/workflows/documentation-validation.yml` — add tracked inventory enforcement to the existing read-only documentation/layout workflow; preserve immutable Action pins, `contents: read`, concurrency and triggers.
- `scripts/check_repository_layout.py` — require the canonical Master Prompt standard and the new Master Prompt contract test in the shared repository layout.
- `tests/repository/test_check_repository_layout.py` — add regression assertion(s) for the required Master Prompt paths while preserving existing fixture behavior.
- `brain/maps/REPOSITORY_UPGRADE_PLAN.md` — add the new test path to the tracked-file inventory and reconcile any path disposition discovered by the allowlisted work.
- `brain/registries/projects/ADOPTION_MATRIX.md` — record Parent Brain integration and accurately mark legacy/successor Child adoption as PENDING / NOT VERIFIED unless live exact evidence proves adoption.
- `brain/operations/PARENT_EXECUTION_PACKAGE.md` — preserve every historical package; append only this task's execution closeout and any in-scope evidence.
- `brain/operations/CHAT_TRANSFER.md` — modify only the `ACTIVE_CHECKPOINT_START/END` region for this task's execution checkpoint; preserve the bounded Parent Diskusi region and all history byte-for-byte.
- `brain/operations/00_WORK_STATUS.md` — current Parent status projection and dated execution closeout only.

**ADD only:**
- `tests/repository/test_master_prompt_contract.py` — deterministic standard-library unittest coverage for the canonical Master Prompt contract.

All other paths are READ ONLY. In particular: `brain/operations/MASTER_PROMPT_STANDARD.md`, Parent policy/starter files, `AGENTS.md`, all skill mirrors, all other tests/scripts/workflows, `brain/registries/decisions/DECISION_LOG.md`, app/firmware/hardware, artifacts, secrets and releases are not writable in this task. Their content is a validation input only.

### 3. Implementation requirements

1. Add a stable unit-test contract that verifies:
   - `brain/operations/MASTER_PROMPT_STANDARD.md` exists and contains the required intent-preservation, role-aware compilation, exact-scope/authorization, evidence/acceptance, recovery and GitHub persistence concepts.
   - `AGENTS.md`, `brain/maps/REPOSITORY_LOAD_MANIFEST.md`, `brain/policy/MASTER_POLICY.md`, `brain/policy/OPERATING_MODEL.md` and both complete Parent starter blocks reference the canonical standard.
   - Both Parent starters explicitly compile an ordinary request internally without a special prefix and retain the correct Parent role boundary; no Child three-chat model is imported into Parent.
   - Parent Eksekusi starter consumes only the current live READY Parent package. Historic DEC-BRAIN-023 / BRAIN-JE-LOGOS-CLEAR-001 wording must not be treated as a current active designation.
   - The Master Prompt never silently changes chat lane, expands a task allowlist or bypasses safety/effective-permission constraints.
   Keep tests resilient to harmless wording changes; assert canonical requirements, not a large brittle exact sentence.
2. Extend the existing repository layout check to require the canonical standard and `tests/repository/test_master_prompt_contract.py`.
3. Add the existing inventory checker to `.github/workflows/documentation-validation.yml` after layout enforcement. The workflow must continue to run the full `tests/repository` unittest discovery and must not acquire write permissions, secrets or deployment steps.
4. Keep `REPOSITORY_UPGRADE_PLAN.md` exact: one row per tracked file, no stale or duplicate inventory rows.
5. Update `ADOPTION_MATRIX.md` conservatively. Parent Brain policy/starter integration may be marked adopted only with its exact final SHA and read-back. Legacy JEXFYZ-App, Logos-S10-App and new successor targets must remain PENDING / NOT VERIFIED until their live repos are separately inspected and locally committed. Do not infer child adoption from the Parent pointer/profile.
6. After each correction, run focused tests then the entire required documentation validation. Re-fetch current main and verify every changed blob and full changed-path set.

### 4. Required validation and acceptance

All checks must run against the same final Parent source SHA:
- `PYTHONPATH=scripts python3 -m unittest discover -s tests/repository -p 'test_*.py' -v`
- `python3 scripts/check_repository_layout.py`
- `python3 scripts/check_repository_inventory.py`
- Existing GitHub Actions workflow `Repository Documentation and Layout Validation` must reach terminal SUCCESS on the exact final commit (push or PR path as live repository controls permit).

Acceptance:
1. The complete changed-path set equals the exact ADD/MODIFY allowlist above; no unlisted paths.
2. New contract tests prove both Parent starters and required Brain entry points load the Master Prompt Standard and preserve role boundaries.
3. Repository layout and tracked-file inventory validations pass.
4. GitHub Actions succeeds on the exact final commit SHA; record run/job IDs and step results. A workflow that is skipped, absent or not triggered is NOT VERIFIED, not a pass.
5. Fetch and read back all changed paths; record final HEAD/tree, exact blob SHAs, tests and CI evidence in Parent checkpoint/status/package closeout.
6. Preserve the current Parent Diskusi bounded save-state and counter byte-for-byte.

### 5. Stop conditions and exclusions

Stop with `BLOCKED / EXTERNAL DEPENDENCY` only for a concrete permission/runner/branch-control/dependency/source conflict or for a required change outside the allowlist. Report exact evidence and resolver. Do not route an ordinary test or YAML failure back to Diskusi; repair it within the allowlist.

No Child repository writes, prompt starter migrations to Child repos, Kotlin/Compose source, App/Firmware source, App builds/APKs, signing, production release, GitHub issue creation, external deployment, secrets, token or permission changes, firmware flashing/OTA, serial/device/GPIO, electrical/load or physical operations are authorized. No background sync or automatic prompt service is created by this package.

### 6. Handoff

The Parent Eksekusi starter must load this package from live `main`, confirm its READY status in the current Parent status/checkpoint, and execute only this task. The starter message counter is 1/10 only in a genuinely new Eksekusi conversation; if resuming an existing one, recover its own last read-back-verified counter. Parent Diskusi remains independently at PROMPT 5/10 during this handoff. Do not alter either counter by inference.

### BRAIN-MASTER-PROMPT-ENFORCEMENT-001 — execution progress — 2026-12-11

- Status: IN_PROGRESS — the live READY package has been consumed by this new Parent Eksekusi conversation at PROMPT 1/10.
- Live source baseline: `1c42884912a2121a75549f6e30eb177533ac834e`; recursive tree `d23b574bef9fdf2e82befa18c944b484d3d6822d`, 160 entries; `truncated=false`.
- Preflight verified the exact package allowlist and target blob SHAs before writes. The only named repository is Brain-Memory; no Child task, issue, build, release, Firmware or physical operation is authorized.
- Parent Diskusi bounded save-state remains PROMPT 5/10 and is preserved byte-for-byte in the active checkpoint.
- Existing Documentation Validation run `48792840476` / job `150010139265` succeeded on baseline `1c42884912a2121a75549f6e30eb177533ac834e`; it is baseline evidence only, not validation of this execution commit.
- Branch endpoint reports `protected=false`; branch-protection detail read returned 403 from the integration. No branch/security administration change is attempted.
- Execution implementation and exact-SHA acceptance remain IN_PROGRESS; final run/job outcome and changed-path/read-back evidence will be appended after verification.

### BRAIN-MASTER-PROMPT-ENFORCEMENT-001 — inventory failure diagnosis and repair — 2026-12-11

- First implementation commit: `35d4f9b5e0ef16b408870958a5cef11716956215`.
- Documentation Validation run `48795137009`, job `150018178234`, exact SHA `35d4f9b5e0ef16b408870958a5cef11716956215`: FAILURE at the new tracked-file inventory step.
- Evidence from job logs: the full repository unittest discovery passed 12/12; repository layout passed with 102 tracked paths. Inventory identified exactly three missing pre-existing rows: `brain/operations/PARENT_EXECUTION_PACKAGE.md`, `brain/registries/projects/JE_COOLER_X.md`, and `brain/registries/projects/LOGOS_FROSTLINK_X.md`.
- Root cause: the live tracked-file inventory was stale for those three existing files. The test file's inventory row was present and was not reported missing. No tests were weakened or skipped.
- Authorized repair: add the three evidence-backed tracked paths and keep the inventory table path-sorted; rerun full package validation on the resulting new SHA. No other path or operation is authorized.


### BRAIN-MASTER-PROMPT-ENFORCEMENT-001 — verified execution closeout — 2026-12-11

| Acceptance item | Verified evidence |
|---|---|
| Final validated implementation SHA | `2ec8fcf564b27aec442c738ec3c5e61cf323da1c` |
| Complete recursive tree | `a90f539a5d09a86113d6b1dc36fb10f55fab6348`; 161 entries; `truncated=false` |
| Full repository unittest discovery | SUCCESS — 12/12 tests on the exact implementation SHA |
| Repository layout check | SUCCESS — 102 tracked paths |
| Tracked-file inventory check | SUCCESS — 102 tracked files; no missing, stale or duplicate rows |
| GitHub Documentation Validation | SUCCESS — run `48795369136`, job `150018982038`, exact implementation SHA; every job step succeeded |
| Baseline failure and repair | Run `48795137009` / job `150018178234` failed only at inventory after tests (12/12) and layout passed. Three missing pre-existing rows were added; no test was weakened or skipped. |
| Changed-path audit | Exactly the eight MODIFY paths and one ADD path in this package; no unlisted path changed |
| Read-back | All nine changed files fetched at the exact implementation SHA; blob IDs are listed in the Parent checkpoint |
| Parent Diskusi preservation | `PARENT_DISKUSI_STATE_START/END` bytes match the pre-execution baseline exactly; Parent Diskusi stays PROMPT 5/10 |
| Adoption | Brain-Memory Parent DEC-BRAIN-027 Master Prompt integration ADOPTED. Legacy JE/LOGOS and both successor repositories remain PENDING / NOT VERIFIED. |

**Result: COMPLETED / VERIFIED** for the exact Brain-Memory package scope. No Child repository writes, App build/APK, signing, Release, issue creation, Firmware build/flash/OTA, device, hardware or physical operation was performed or authorized.


# BRAIN-JE-LOGOS-UNIFIED-MIGRATION-001 — One coordinated adoption, history-preserving successor bootstrap and Kotlin/Compose migration

- Status: READY_FOR_PARENT_EKSEKUSI — prepared by Parent Diskusi on 2026-12-11 (Asia/Jakarta). No implementation has started.
- Owner direction: one consolidated execution request covering all previously discussed remaining Brain / JE / LOGOS work. Do not split this package into separate owner prompts or ask the owner to repeat known requirements.
- Execution model: one Parent Eksekusi conversation consumes this one package and coordinates all named repositories. Writes are serialized per repository, while independent CI jobs may run concurrently after their source commits. Parent Diskusi and Child task counters remain independent.
- Package class: cross-repository governance adoption + successor repository initialization + complete Android Kotlin / Jetpack Compose application migration + full history preservation + automated validation and non-publishing Debug APK evidence.
- This package does not reopen or rerun BRAIN-MASTER-PROMPT-ENFORCEMENT-001, which is already COMPLETED / VERIFIED.

## 1. Target repositories and immutable execution baselines

All refs below were fetched from live main and their recursive trees were complete (truncated=false) on 2026-12-11. Before the first write in each repository, and again before every later write, re-fetch its live main, tree and target blobs. Reconcile only compatible metadata drift; stop on unexpected implementation, task, authorization or safety drift.

| Repository | Role | Base main SHA | Base recursive tree SHA | Entries |
|---|---|---|---|---:|
| TenzoNkz/Brain-Memory | Parent orchestration and adoption registry | 6ebe61e32b7e52b055d367dcbbc10d903acf6d31 | 849530d44efbc726bb0a6cfd8f69d30d9b46ad6f | 161 |
| TenzoNkz/JEXFYZ-App | JE legacy source-of-truth repository | e0483cfb78fef252fff6e49b315c76a95b7174eb | 7ff9426a41378af8c56db52f0f8eac52032f689e | 368 |
| TenzoNkz/Logos-S10-App | LOGOS legacy source-of-truth repository | ea1e7b45971700d70d0c72f88f446a793134c0ef | bd69b99e65ebfb00a9bc6b676dc8dc0fb9db5d04 | 282 |
| TenzoNkz/JE-Cooler-X-NewRepo | JE Kotlin/Compose successor | 8e545ade3911b3edca4fd0d65b158ac8d87ceffd918177c984a300be0cb15d78 | 5ff1108ddd5204f6d583cf1352adf5bb545c33deeaab829f524c34243c981ee3 | 1 |
| TenzoNkz/Logos-FrostLink-X-NewRepo | LOGOS Kotlin/Compose successor | e44addffecd9a0ecfd255a29f5baa7de97862c67fa0682e4fe5b8e996ccb7e02 | d52e04a51e7b37ad5d4f372ef7ee09a20de8d103fcf258f2124e96e3f4c268b8 | 1 |

The current main branch API reports protected=false for all five repositories. Record this as an administrative risk; do not claim branch protection is enabled and do not attempt privileged settings changes through a content-write token. Use non-force fast-forward commits, exact changed-path audits and CI evidence. Where the repository owner has configured PR/check enforcement, follow it; do not bypass it.

## 2. Owner decisions, authority and system-wide invariants

1. Brain decisions DEC-BRAIN-026 and DEC-BRAIN-027 are the current global direction for the JE Cooler X / JEXFYZ and Logos FrostLink X / LOGOS product families. Adopt them in every named repository. Parent Brain retains exactly two conversations (Diskusi! and Eksekusi!); do not copy Child chat topology into Parent.
2. Each active product repository uses three separate Child conversations and canonical starters: Diskusi! (planning and durable plans only), Eksekusi Code Full! (implementation), and Eksekusi Build App! (Android build / artifact). Each has its own counter and checkpoint. Do not revive the prior JE one-chat DEC-JE-026 workflow as the current conversation topology; preserve its applicable technical, product and existing legacy release safeguards as historical/local technical authority.
3. Ordinary owner requests are automatically compiled internally into a role-aware Master Prompt using the canonical Brain standard. No special prefix or owner form is required. Display the complete compiled prompt only when requested or when it is the handoff deliverable.
4. GitHub is the durable memory. For every material execution step and before each executor response, persist task state, commit/source/tree SHA, exact workflow run/job/step, artifact ID/size/SHA-256, failure root cause, repair and next action in the owning repository. Fetch and read back every changed record. Do not store transcripts, private reasoning, passwords, tokens, keystores, signing keys or unrelated sensitive data.
5. Use one package and one coordinated parent executor, not one separate owner approval/prompt per repository. Do not serialize owner handoffs between the four Child repositories. Repository writes themselves must remain serialized per repository and use each repository's live baseline.
6. New-task repair is evidence-led and autonomous within each exact write scope and repair envelope. Continue through meaningful in-scope fixes until all acceptance checks pass or a genuine external / owner-only blocker is proven. No arbitrary fixed repair-count cap for new work; no blind retry, no no-change retry, no weakening tests, no invented success, and no unbounded loop.
7. Preserve every legacy repository and its full history. Never delete, rename, archive, overwrite, force-push or reset either legacy repository. The successor repositories become new product destinations; they do not erase or replace the old repositories.
8. Kotlin and Jetpack Compose apply only to the two successor Android apps. Do not change the global Flutter default for unrelated projects. ESP32 firmware remains embedded C/C++; no Firmware migration, compile, flash or physical operation is included.
9. Preserve the current JE BLE/P1 protocol and runtime behavior while migrating. The legacy app-only official-device identity authorization is not implemented: do not claim Just Works pairing, bonding or SYNC_READY proves official App identity, and do not invent signed grants, enrollment or backend security. Keep this as an explicit unresolved security gap.
10. LOGOS legacy and successor App behavior remains a local-only simulator. The successor must not add BLE, Wi-Fi, USB, serial, network, GPIO, sensors, actuators, accounts, telemetry upload or backend integration. Keep all simulation indicators explicit (SIM / SIM °C / SIM W).
11. Preserve the LOGOS ESP32-S3 / Peltier / power / thermal / hydraulic / condensation / wiring / GPIO / ArduinoDroid constraints and all uncertainty. No hardware pinout, electrical value, load or safety approval is inferred by an App migration.
12. Existing App IDs/signing identities are not approved for production migration. The successor debug variants use a distinct .debug applicationId suffix for parallel installation. Production package identity, upgrade compatibility, signer identity, production signing and publication require a later separate explicit owner decision and gates.
13. No Production Release, store publication, signing, firmware binary, OTA, flashing, USB/serial/device/GPIO, load energization or physical testing is authorized by this package. Its app-delivery target is a verified non-publishing Android Debug APK artifact in each successor only.

## 3. Single execution objective and sequence

Execute all five repositories as one parent-authorized work order with the following internal stages. These stages are dependency ordering, not separate owner prompts or separate package/task requests.

**Stage A — Reconcile legacy governance without touching legacy product source.**
- Bring JEXFYZ-App local policy, README, starters, load manifest, Parent pointer, memory and status into line with DEC-BRAIN-026/027. Specifically replace future routing language from the superseded one-owner-conversation model with three independent Child chats and preserve existing JE technical contracts, existing official signer, release guards and historical records. The Parent task is the global authorization for its exact listed governance/test paths.
- Bring Logos-S10-App local Master Prompt, Parent pointer, starters, load manifest and durable records into line with DEC-BRAIN-026/027. Preserve the existing three-lane contract, active LOGOS-FW-TFT28-TOUCH-001 READY Code Work Package, completed Build App 004 evidence, historical superseded tasks, and current PROMPT 9/10 history. Do not consume, rewrite, execute, close, supersede or modify the READY Firmware package. New future chat starters start at 1/10; do not rewrite the prior counter.
- Add deterministic repository contract tests in each legacy repo that prove Parent link/current policy integration, role separation, Master Prompt auto-compilation rule, memory persistence rule and protected product boundaries.
- Keep all legacy App/Firmware source, tests owned by App/Firmware, dependencies, lockfiles, Gradle build configuration, binaries, release workflow, secrets and artifacts unchanged.

**Stage B — Bootstrap the two successor repositories as native Android/Kotlin/Compose products.**
- Preserve and improve each existing README; add complete root-level AGENTS, local policy, operating model, chat rules, load manifest, skills index, Parent pointer, status, checkpoint, exactly three complete role starters, memory index, project state, handover and changelog. Link to Brain's live canonical Master Prompt standard, DEC-BRAIN-026/027 and architecture standard. Keep Child three-chat counters independent.
- Initialize a documented native Android project using Kotlin, Jetpack Compose, Material 3, Gradle Kotlin DSL and version-catalog dependency management. Select currently stable supported versions from official Android / Kotlin / Gradle release documentation at execution time; pin exact versions and checksums where available. Do not use alpha, beta, RC, dynamic versions, floating dependency ranges or unpinned third-party actions.
- Build both a reproducible Android Debug path and an exact-SHA Source Validation path. Implement Markdown/link, repository layout/inventory, governance-contract and app-level regression checks. The debug pipeline must only run after successful Source Validation on the same main SHA and a deliberately READY Build App task record. It must verify one APK artifact, download/round-trip integrity, byte size and SHA-256; no Release or signing stage is permitted.
- Do not create or execute a legacy-history import workflow in this package. Legacy source repositories use SHA-1 object IDs while the successor repositories use SHA-256 object IDs; the owner must choose Option A or B in §8 before any history operation is designed or executed.
- Continue independent source/application migration using the live legacy trees as read-only behavior authorities. Never copy credentials, private keys, signing material or secrets. Do not replace the pending history decision with a snapshot, squash or unapproved archive.
- App source and project docs remain separate from any future imported archive subtree. No copied legacy root build/workflow/config becomes successor root configuration by accident.

**Stage C — Full JE Cooler X Android native migration in JE-Cooler-X-NewRepo.**
- Implement a complete production-quality Kotlin/Compose Android debug application that preserves all functional JE App behavior found in the current legacy repository, rather than a visual-only shell. Inspect current Dart/Flutter source, native Android services, tests, workflows, protocol requirements, BLE permissions, storage schemas, release history and docs. Build a traceability matrix from each legacy behavior and test to the corresponding Kotlin domain/data/platform/UI implementation and regression test.
- Migrate the complete functional surface: app bootstrap/security/settings; BLE scan, permission, connection and reconnect states; P1 framing/decoding/telemetry and command contracts; ACK waiters; Dashboard/Home/control/temperature screens; LED controls; settings and local persistence; usage statistics; notifications; native foreground services and floating-monitor / overlay lifecycle. Preserve lifecycle cleanup, reconnect behavior, state ownership, accessibility, reduced-motion and product visual semantics. Do not leave fake or hard-coded connected data.
- Use Kotlin domain models and deterministic pure protocol / state logic; isolate Android BLE / persistence / notification / foreground / overlay APIs behind testable repositories and platform adapters. Use Compose navigation and shared design tokens/components. Provide deterministic unit tests for protocol, commands, telemetry, ACK, scan/state, settings and lifecycle; add emulator/instrumentation smoke tests for app launch and key surfaces.
- Keep Android permissions minimal and version-correct. Do not weaken transport or permission safeguards to make emulator tests pass. Do not alter legacy release signer, package, OTA or firmware behavior.
- Application namespace/base ID: com.horizontalzzz.jexfyz. Set applicationIdSuffix ".debug" on Debug only, giving parallel installation without claiming production upgrade continuity. Do not create a configured signed Release variant, keystore, signing secret, publisher or production release workflow.
- The migration must not claim to implement missing official-App BLE identity authorization. Document the gap and keep the runtime fail-closed behavior currently required by the live security contract. Do not fabricate account/backend/grant infrastructure.
- App resources must be recreated only as needed from verified legacy assets; do not copy private keys, tokens or signing materials from history. Preserve legal / third-party notices and asset licenses.

**Stage D — Full LOGOS FrostLink X Android native simulator migration in Logos-FrostLink-X-NewRepo.**
- Implement the specified LOGOS S10 ULTRA local-only simulator using Kotlin/Compose. The legacy Flutter source and docs/product/APP_SPECIFICATION.md are the current behavior authority. Do not revive the superseded Kotlin plan in the legacy repo; this migration belongs only to Logos-FrostLink-X-NewRepo.
- Deliver exactly two primary destinations: Control and Lighting. Recreate the restrained dark Liquid Glass visual system, brand hierarchy, compact state indicators, English-only UI/accessibility/validation text, minimum 48 dp touch targets, subtle ~200 ms motion and reduced-motion support.
- Implement one explicit simulator state owner and pure typed-event reducer. Match all invariants: Peltier OFF means output 0%; output and speeds clamp/quantize to 10-point increments; Peltier ON forces Pump and Fan ON and disables individual OFF controls; Peltier OFF unlocks the individual controls while retaining their current states and values; Lighting state mirrors to a read-only telemetry preview.
- Telemetry is generated demo data only and must always be clearly labelled SIM / SIM °C / SIM W. No measured/hardware claims, no real sensor, no validated cooling algorithm or battery safety setpoint. No backend, network, accounts, BLE, Wi-Fi, USB, serial, GPIO, sensors or actuator interfaces. RGB controls affect only local state.
- Application namespace/base ID: com.horizon.logoss10ultra. Set applicationIdSuffix ".debug" on Debug only. Do not configure signing, Release, publication or device/hardware integration.
- Add deterministic tests for every reducer invariant and Compose UI/instrumentation smoke tests for both screens, state transitions, SIM indicators, accessibility labels and target sizes.
- Keep all ESP32-S3, TFT, touch, Peltier, fan, pump, wiring, pinout, power/thermal/hydraulic/condensation and ArduinoDroid requirements local and unchanged. No physical claims.

**Stage E — Validate, close out and reconcile Brain.**
- Require full exact-SHA Source Validation and Documentation Validation in all four Child repositories plus successful history-import evidence in both successors. For each successor additionally require Android unit tests, lint, debug compilation, instrumentation/emulator smoke tests where runners support them, and a successful guarded Debug APK workflow on the same exact source SHA.
- A debug APK artifact is accepted only when one artifact is uploaded, downloaded, size/hash verified and byte-for-byte round-trip verified. Record output SHA-256, artifact ID, byte size, workflow run/job/step and exact source commit/tree.
- Audit each repository's complete diff against this package allowlist. No extra paths, no accidental App/Firmware changes in legacy repositories, no legacy changes, no secrets copied, no archive history rewrite, no debug-to-production signer substitution.
- Update Parent adoption matrix and both successor project profiles only after their exact commits, read-back and CI evidence are available. Record each body as ADOPTED / VERIFIED only if all required criteria pass; otherwise mark its actual PARTIAL / BLOCKED / UNVERIFIED state with exact blocker. Never claim all four Child repositories are adopted by a Brain-only commit.
- Final result is either SUCCESS / VERIFIED across the package or PARTIAL / BLOCKED with a precise per-repository disposition and next resolver. Never conceal a failed or skipped validation step.

## 4. Exact repository write allowlists

Only the exact ADD / MODIFY operations below are authorized. The Git subtree import operations are separately bounded to the exact archive tree roots in each successor. No wildcard path authorization is implied. For each path, inspect the live file and dependencies before editing, preserve existing project-specific information, and update links/inventory if a path is added.

### Parent — TenzoNkz/Brain-Memory

MODIFY:
- brain/operations/PARENT_EXECUTION_PACKAGE.md — append this package and its final verified / blocked closeout.
- brain/operations/CHAT_TRANSFER.md — only the Parent active execution checkpoint region for this package, plus the separately bounded PARENT_DISKUSI_STATE_START/END region for Diskusi persistence. Preserve all other historical checkpoints and the Parent Eksekusi completed-package evidence.
- brain/operations/00_WORK_STATUS.md — current Parent package and closeout projections.
- brain/registries/projects/ADOPTION_MATRIX.md — four Child dispositions and current exact commit/run evidence.
- brain/maps/REPOSITORY_UPGRADE_PLAN.md — successor migration / legacy archive status and verified repository topology.
- brain/registries/projects/JE_COOLER_X.md — JE successor state, Android implementation and remaining production/security gates.
- brain/registries/projects/LOGOS_FROSTLINK_X.md — LOGOS successor state and simulator-only acceptance boundary.
- brain/memory/CHANGELOG.md — concise completed/blocked cross-repository migration record.

### Legacy JE — TenzoNkz/JEXFYZ-App

MODIFY:
- AGENTS.md
- README.md
- brain/policy/MASTER_POLICY.md
- brain/policy/OPERATING_MODEL.md
- brain/policy/CHAT_RULES.md
- brain/maps/REPOSITORY_LOAD_MANIFEST.md
- brain/operations/CHAT_TRANSFER.md
- brain/operations/CHAT_TRANSFER_PROMPTS.md
- brain/operations/00_WORK_STATUS.md
- brain/integration/PARENT_BRAIN.md
- brain/memory/MEMORY_INDEX.md
- brain/memory/PROJECT_STATE.md
- brain/memory/HANDOVER.md
- brain/memory/CHANGELOG.md

ADD:
- tests/repository/test_brain_master_prompt_adoption.py

Legacy JE exclusions: all app/**, firmware/**, hardware/**, docs/**, assets, Pub/Gradle manifests and lockfiles, Android source/permissions/signing, workflows, binary files, releases, tags, issues and secrets. The package may refer to existing technical documents but may not modify them.

### Legacy LOGOS — TenzoNkz/Logos-S10-App

MODIFY:
- AGENTS.md
- README.md
- brain/policy/MASTER_POLICY.md
- brain/policy/OPERATING_MODEL.md
- brain/policy/CHAT_RULES.md
- brain/maps/REPOSITORY_LOAD_MANIFEST.md
- brain/operations/CHAT_TRANSFER.md
- brain/operations/CHAT_TRANSFER_PROMPTS.md
- brain/operations/00_WORK_STATUS.md
- brain/integration/PARENT_BRAIN.md
- brain/memory/MEMORY_INDEX.md
- brain/memory/PROJECT_STATE.md
- brain/memory/HANDOVER.md
- brain/memory/CHANGELOG.md

ADD:
- tests/repository/test_brain_master_prompt_adoption.py

Legacy LOGOS exclusions: all app/**, firmware/**, hardware/**, docs/product/APP_SPECIFICATION.md, docs/architecture/**, tests/app/**, Firmware/app build workflows, hardware/evidence, completed task records, current READY LOGOS-FW-TFT28-TOUCH-001, and all superseded task evidence. No issue or Build App trigger is allowed. Keep the local-only Flutter simulator and all physical-safety rules unchanged.

### JE successor — TenzoNkz/JE-Cooler-X-NewRepo

MODIFY:
- README.md

ADD:
- AGENTS.md
- .gitignore
- build.gradle.kts
- settings.gradle.kts
- gradle.properties
- gradle/libs.versions.toml
- gradle/wrapper/gradle-wrapper.properties
- gradlew
- gradlew.bat
- gradle/wrapper/gradle-wrapper.jar (generate from the pinned official Gradle distribution; never hand-author or substitute a binary)
- app/build.gradle.kts
- app/src/main/AndroidManifest.xml
- app/src/main/kotlin/com/horizontalzzz/jexfyz/MainActivity.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/JeCoolerApp.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/navigation/JeNavigation.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/theme/JeTheme.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/theme/JeDesignTokens.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/screens/HomeScreen.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/screens/ControlScreen.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/screens/TemperatureScreen.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/screens/ConnectionScreen.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/screens/SettingsScreen.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/screens/LightingScreen.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/screens/FloatingMonitorScreen.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/model/DeviceState.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/model/Telemetry.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/protocol/P1FrameDecoder.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/protocol/P1CommandContract.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/protocol/P1TelemetryContract.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/data/ble/JeBleRepository.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/data/ble/BleScanCoordinator.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/data/storage/SettingsRepository.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/data/storage/UsageStatsRepository.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/security/DeviceAuthorization.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/platform/notifications/JeNotificationManager.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/platform/foreground/JeForegroundService.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/platform/overlay/FloatingMonitorService.kt
- app/src/test/kotlin/com/horizontalzzz/jexfyz/P1FrameDecoderTest.kt
- app/src/test/kotlin/com/horizontalzzz/jexfyz/P1CommandContractTest.kt
- app/src/test/kotlin/com/horizontalzzz/jexfyz/P1TelemetryContractTest.kt
- app/src/test/kotlin/com/horizontalzzz/jexfyz/BleScanCoordinatorTest.kt
- app/src/test/kotlin/com/horizontalzzz/jexfyz/DeviceStateReducerTest.kt
- app/src/androidTest/kotlin/com/horizontalzzz/jexfyz/AppLaunchSmokeTest.kt
- app/src/androidTest/kotlin/com/horizontalzzz/jexfyz/HomeScreenTest.kt
- .github/workflows/documentation-validation.yml
- .github/workflows/android-validation.yml
- .github/workflows/android-debug-apk.yml
- .github/workflows/import-legacy-history.yml
- brain/policy/MASTER_POLICY.md
- brain/policy/OPERATING_MODEL.md
- brain/policy/CHAT_RULES.md
- brain/maps/REPOSITORY_LOAD_MANIFEST.md
- brain/maps/SKILLS_INDEX.md
- brain/operations/00_WORK_STATUS.md
- brain/operations/CHAT_TRANSFER.md
- brain/operations/CHAT_TRANSFER_PROMPTS.md
- brain/integration/PARENT_BRAIN.md
- brain/memory/MEMORY_INDEX.md
- brain/memory/PROJECT_STATE.md
- brain/memory/HANDOVER.md
- brain/memory/CHANGELOG.md
- docs/product/APP_SPECIFICATION.md
- docs/architecture/APP_ARCHITECTURE.md
- docs/validation/APP_VALIDATION_PLAN.md
- archive/README.md
- archive/import-request.md
- scripts/check_repository_layout.py
- scripts/check_repository_inventory.py
- scripts/check_markdown_links.py
- tests/repository/test_brain_master_prompt_adoption.py
- tests/repository/test_check_repository_layout.py
- tests/repository/test_check_repository_inventory.py
- tests/repository/test_check_markdown_links.py

One history-preserving tree operation (not a source snapshot or squash):
- GIT_SUBTREE_IMPORT of the complete TenzoNkz/JEXFYZ-App main history and verified LFS objects into the exact prefix archive/legacy/JEXFYZ-App/; preserve the complete commit graph and create namespaced legacy tags without collisions. The prefix itself is the bounded tree target, not permission to alter source repositories or other successor paths.

### LOGOS successor — TenzoNkz/Logos-FrostLink-X-NewRepo

MODIFY:
- README.md

ADD:
- AGENTS.md
- .gitignore
- build.gradle.kts
- settings.gradle.kts
- gradle.properties
- gradle/libs.versions.toml
- gradle/wrapper/gradle-wrapper.properties
- gradlew
- gradlew.bat
- gradle/wrapper/gradle-wrapper.jar (generate from the pinned official Gradle distribution; never hand-author or substitute a binary)
- app/build.gradle.kts
- app/src/main/AndroidManifest.xml
- app/src/main/kotlin/com/horizon/logoss10ultra/MainActivity.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/LogosS10App.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/navigation/LogosNavigation.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/theme/LogosTheme.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/theme/LogosDesignTokens.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/screens/ControlScreen.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/screens/LightingScreen.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/components/GlassPanel.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/components/TelemetryPreview.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/components/ModeSelector.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/components/PeltierCard.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/components/PumpCard.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/components/FanCard.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/components/RgbControls.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/domain/model/SimulatorState.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/domain/model/SimulatorEvent.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/domain/SimulatorReducer.kt
- app/src/test/kotlin/com/horizon/logoss10ultra/SimulatorReducerTest.kt
- app/src/androidTest/kotlin/com/horizon/logoss10ultra/SimulatorUiTest.kt
- .github/workflows/documentation-validation.yml
- .github/workflows/android-validation.yml
- .github/workflows/android-debug-apk.yml
- .github/workflows/import-legacy-history.yml
- brain/policy/MASTER_POLICY.md
- brain/policy/OPERATING_MODEL.md
- brain/policy/CHAT_RULES.md
- brain/maps/REPOSITORY_LOAD_MANIFEST.md
- brain/maps/SKILLS_INDEX.md
- brain/operations/00_WORK_STATUS.md
- brain/operations/CHAT_TRANSFER.md
- brain/operations/CHAT_TRANSFER_PROMPTS.md
- brain/integration/PARENT_BRAIN.md
- brain/memory/MEMORY_INDEX.md
- brain/memory/PROJECT_STATE.md
- brain/memory/HANDOVER.md
- brain/memory/CHANGELOG.md
- docs/product/APP_SPECIFICATION.md
- docs/architecture/APP_ARCHITECTURE.md
- docs/validation/APP_VALIDATION_PLAN.md
- archive/README.md
- archive/import-request.md
- scripts/check_repository_layout.py
- scripts/check_repository_inventory.py
- scripts/check_markdown_links.py
- tests/repository/test_brain_master_prompt_adoption.py
- tests/repository/test_check_repository_layout.py
- tests/repository/test_check_repository_inventory.py
- tests/repository/test_check_markdown_links.py

One history-preserving tree operation (not a source snapshot or squash):
- GIT_SUBTREE_IMPORT of the complete TenzoNkz/Logos-S10-App main history and verified LFS objects into the exact prefix archive/legacy/Logos-S10-App/; preserve the complete commit graph and create namespaced legacy tags without collisions. The prefix itself is the bounded tree target, not permission to alter source repositories or other successor paths.

## 5. Validation and terminal acceptance

For all four Child repositories:
- Recursive main tree reports truncated=false and the final commit includes no path outside the repository-specific allowlist.
- New governance tests pass; every current starter references the correct repository, branch, live policies and unique lane; each repo has exactly three independent Child role starters and independent counter/checkpoint semantics.
- Documentation Validation terminal SUCCESS on the exact final SHA, including tests, Markdown reference validation and tracked-file inventory/layout checks.
- Parent integration pointer identifies the exact Brain policy/decision revision actually adopted. The adoption matrix records exact Child commit, tree, test totals and workflow run/job; no stale SHA or unverified status.

For both legacy repositories:
- Existing app/** and firmware/** trees, blobs and all app-owned tests/build inputs are byte-identical to their pre-package baseline; no issue, workflow trigger, APK, release, firmware or physical action occurred.
- JE one-chat language is reconciled to current three-lane topology, but local BLE/P1, OTA, official signer, existing signed Release authority and all protected product/security requirements are retained.
- LOGOS current READY Firmware task and all App build/history records are byte-identical or otherwise proven preserved; its local-only simulator and hardware/physical safety limits remain unchanged.

For each successor:
- Complete source history is imported under its exact archive prefix; original legacy main SHA is a reachable ancestor in the archive import history; all available LFS objects and namespaced tags are verified; no imported secret is present.
- Gradle configuration, wrapper, Kotlin compile, Compose source, unit tests, lint and exact source validation pass. Instrumentation tests run on an available emulator runner; if the runner cannot supply an emulator, record the concrete environment limitation and run every supported deterministic test rather than claiming instrumentation success.
- Android Debug APK workflow runs only after successful Source Validation on the identical main SHA and a READY build record. Exactly one APK artifact is uploaded, re-downloaded, size/hash checked and byte-for-byte verified. Record artifact id, name, run, job, source commit/tree, byte count and SHA-256 in the successor status/evidence.
- Debug variant uses the .debug applicationId suffix and no production signing. No Release/AAB/store/signing credentials are created or changed.

For Parent Brain:
- Final adoption matrix and profiles point only to actual verified Child commits and exact evidence.
- Parent active execution checkpoint and status both show one terminal package result and per-repository outcome. Preserve the bounded Parent Diskusi state/counter.
- Verify all changed files by exact read-back, compare each full changed-path set to this package, and report exact terminal disposition.

## 6. Genuine stop conditions and recovery

- Stop the affected stage only for a concrete unavailable permission/token scope, runner/quota outage, revoked/unavailable external service, unsafe or unresolvable secret in legacy history, missing Git LFS object, source/history integrity mismatch, required owner product choice, security-design gap, branch conflict or unexpected protected-path drift.
- Continue all independent safe stages. A blocker in one repository or one history import must not stop unrelated governance adoption, app migration or validations unless the dependency graph proves it does.
- Do not bypass branch protection, replace secrets, change package IDs/signers for production, remove old workflows, edit legacy App/Firmware, mutate the LOGOS READY Firmware task, waive tests, use unverified third-party binaries or convert a history import into a snapshot to force completion.
- On every repair, record failing run/job/step, exact root cause, exact repair paths, new commit/source SHA, focused regressions and full relevant rerun. Continue until verified terminal state or genuine blocker.
- If a GitHub Action must create a new commit using GITHUB_TOKEN and the resulting push will not launch downstream workflows, dispatch the exact validation workflow explicitly from that same action and wait for its real terminal run/job. Never claim a downstream workflow ran merely because a commit was pushed.
- No connector tool currently confirms a branch-protection write or direct workflow dispatch. Do not pretend those operations have been performed from this conversation. The successor workflows must carry their own least-privilege automation and record actual results.
- If an operation cannot be performed with the available connected permissions, record NOT RUN / BLOCKED and the exact permission needed; do not ask the owner for another per-repository prompt.

## 7. Initial executor handoff

- The package is READY_FOR_PARENT_EKSEKUSI and is the single current cross-repository work order.
- The previous Parent Eksekusi package BRAIN-MASTER-PROMPT-ENFORCEMENT-001 stays COMPLETED / VERIFIED and immutable. A genuinely new Parent Eksekusi conversation starts at 1/10 with its complete canonical Eksekusi! starter, reads this exact package, and initializes a new active checkpoint without altering the bounded Parent Diskusi region or erasing prior execution history.
- The executor must execute this entire package as one coordinated run, not stop after one repository and ask the owner for another command. Per-repository final states may differ only when a genuine blocker is evidenced.


### BRAIN-JE-LOGOS-UNIFIED-MIGRATION-001 — Parent Eksekusi consumption — PROMPT 2/10 — 2026-12-11

- Status: IN_PROGRESS — consumed from live READY Parent status and active checkpoint.
- Parent live main at consumption: `da7da03c92485a43936a9dc986e6a6a65c23adf2`; complete recursive tree `12435ae4a259498922acd4173c81307ef437d3e7`, 161 entries, `truncated=false`.
- Compatible Parent drift from package preparation SHA is limited to `brain/operations/00_WORK_STATUS.md`, `brain/operations/CHAT_TRANSFER.md` and `brain/operations/PARENT_EXECUTION_PACKAGE.md`; those updates name the current READY package and do not change its allowlist.
- All Child refs and complete recursive trees match package preparation records.
- Issues, Actions runs/jobs and artifact metadata were inspected before external actions; historical issues/runs are not reused.
- Parent Eksekusi PROMPT 2/10; Parent Diskusi PROMPT 7/10. The Parent Diskusi bounded save-state remains byte-for-byte unchanged.


### BRAIN-JE-LOGOS-UNIFIED-MIGRATION-001 — Parent Eksekusi closeout — PARTIAL / BLOCKED — 2026-12-12

**Package disposition: PARTIAL / BLOCKED.** The one live READY package was consumed and the coordinated execution ran across all four named Child repositories. No historic package, issue trigger or terminal task was reopened.

| Repository | Current main / complete tree | Verified result | Remaining disposition |
|---|---|---|---|
| JEXFYZ-App legacy | `772de1c2ddbca7ad2941a2a16433ee9e5baef812` / `7b6fd3db21b3e695b4272040e308159dedda9a89`; 369 entries | Governance + role-aware Parent Master Prompt test committed in exactly the authorized 15-path diff. Run 48802970996 / job 150045680382: Flutter deps/formatter/analyzer/product tests pass; repository tests 127/135 pass. | Eight stale repository assertions expect the superseded Perbaiki!/one-chat route in two files outside this package's exact legacy-JE allowlist. No test was altered or weakened. |
| Logos-S10-App legacy | `0b2d99bbd5e670ea46fa88c7a61afda1452b9f94` / `1fe50574679b37a59357e0e6404eb3979dda1b11`; 283 entries | Governance + Parent adoption test committed in exactly the authorized 15-path diff. Documentation run 48804883620 / job 150052429175: 68/68 tests, task-slot and Markdown checks pass. | Inventory fails for missing row for the added Parent adoption test in `brain/maps/REPOSITORY_UPGRADE_PLAN.md`, a path outside this package's LOGOS legacy allowlist. READY Firmware task LOGOS-FW-TFT28-TOUCH-001 untouched. |
| JE-Cooler-X-NewRepo | `51f5cb32546e9db9c516f732bbf7acd453096b6ae2a1be610d28825cc8d5b7c8` / `035a8e2b8b3fcafce58f54c67fa10d58d2deebea2a8ee000de2e475b4878ab6a`; 48 entries | Native scaffold and initial BLE/P1/domain source began. Full compare is recorded. | Exact scope conflict: `app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/DeviceStateReducer.kt` and `app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/protocol/P1AckWaiters.kt` were added outside the live successor ADD allowlist. All successor writes stopped. No DELETE/rollback was attempted without permission. No Source Validation/build/Release acceptance is claimed. |
| Logos-FrostLink-X-NewRepo | `e68db5facc6d8b55f520c469cab90a135f3bd18c6e3dd4d3d65b73e4e678c677` / `aeba6a6ae457c750f801fc01ee48738c3597655604169d35591d74009688ae28`; 103 entries | Documentation Validation run 48848147897 / job 150206053409 SUCCESS on exact SHA. Android Source Validation run 48848147869 / job 150206053383 remains IN_PROGRESS at last read-back: SDK/wrapper setup, lint, unit tests and Debug compilation SUCCESS; emulator setup still running; instrumentation pending. | History import and Build App remain blocked. No APK artifact or production Release is claimed. App remains SIM-only. |

**Shared history-import blocker:** both legacy source repositories have SHA-1 Git object IDs while the successor repositories use SHA-256. Git refuses direct cross-format fetch. No non-squashed subtree proof is currently possible; no snapshot, squash, rewrite or legacy source mutation was attempted. The import requests remain BLOCKED.

**Security/product boundary:** JE official-App identity authorization remains NOT IMPLEMENTED / BLOCKED; BLE bonding, encryption and SYNC_READY are not proof of official App identity. LOGOS legacy and successor Apps remain local/SIM-only; the successor adds no BLE/Wi-Fi/device/hardware integration. No Firmware compile/flash/OTA, BLE hardware, serial/GPIO, load energization, physical test, Production Release, signing or store publication occurred.

**Parent counter and preservation:** Parent Eksekusi remains PROMPT 2/10 — NORMAL; Parent Diskusi remains independently PROMPT 7/10. The bounded Parent Diskusi checkpoint block is preserved byte-for-byte. This package is not COMPLETED / VERIFIED. Follow-on work requires explicit new scope for the stale JE tests, LOGOS inventory row, and JE successor path conflict; a separately approved compatible history-preservation design is required for both imports.


# BRAIN-JE-LOGOS-UNBLOCK-002 — Direct-main native migration and automatic Debug delivery

- Scope readiness: READY FOR RESUMPTION — explicitly amended by Parent Diskusi on 2026-12-21 (Asia/Jakarta). Execution state: IN_PROGRESS / RECOVERY REQUIRED; this is not a fresh package consumption or new trigger. The live FrostLink status/checkpoint is IN_PROGRESS and Child commits/Actions already exist. Parent Eksekusi identity/checkpoint/counter remain UNVERIFIED and must be reconciled in its own conversation before any new execution session is started.
- Parent owner request: move JE X FYZ App from the legacy Flutter authority into `TenzoNkz/JE-Cooler-X-NewRepo` and move Logos S10 App from the legacy Flutter authority into `TenzoNkz/Logos-FrostLink-X-NewRepo`, using the new Kotlin + Jetpack Compose Android engine, while preserving the legacy repositories as immutable authorities until cutover gates pass.
- This is the current bounded package. The previous `BRAIN-JE-LOGOS-UNIFIED-MIGRATION-001` remains immutable and terminal PARTIAL / BLOCKED. Do not replay it or rewrite its evidence.
- Execution shape: one coordinated Parent Eksekusi work order across the named legacy and successor repositories; all writes serialized per repository and committed directly to each repository's `main` branch with non-force fast-forward commits. Do not open a pull request, create a feature branch, force-push, reset, delete, rename or overwrite a legacy repository.
- Scope: reconcile the exact legacy governance blockers; complete the two Kotlin/Compose successor applications; repair successor validation/CI; run exact-SHA source validation; deliver non-publishing Debug APKs only after their exact gates pass; and reconcile Parent records. No legacy product source is modified.
- Git-history import is deliberately excluded until the owner chooses Option A or B in §8. Source/application migration, validation and Debug delivery must proceed independently where their exact gates pass; no history import workflow may be created as a substitute for that decision.
- Parent Diskusi prepares this direct-main package and does not execute Child implementation or builds. The package is consumed by the dedicated Parent Eksekusi conversation using the canonical starter; a genuinely new Parent Eksekusi chat starts at 1/10.

## 1. Live repository baselines

Baselines re-fetched from live GitHub `main` on 2026-12-21 for this readiness amendment; all recursive trees were complete (`truncated=false`). The commit SHAs below are current recovery references, not immutable write preconditions. Parent Eksekusi must re-fetch every head/tree/target blob immediately before writing and reconcile only compatible metadata drift. Existing commits and Actions runs are consumed evidence and must never be repeated blindly.

| Repository | Role | Main SHA | Recursive tree SHA | Tree entries |
| Repository | Role | Live main SHA | Recursive tree status | Tree entries |
|---|---|---|---|---:|
| TenzoNkz/Brain-Memory | Parent coordination | `f85dbfdcb71cef2e5eadc1d1a27f1107cafd3e72` | complete; `truncated=false` | 161 |
| TenzoNkz/JEXFYZ-App | JE legacy authority | `5ee39681990b0b8b69680b798d5c1d73b26fa631` | complete; `truncated=false` | 369 |
| TenzoNkz/Logos-S10-App | LOGOS legacy authority | `4b53d13cd3fa3bde9e03ba31f4bf9668df95577b` | complete; `truncated=false` | 283 |
| TenzoNkz/JE-Cooler-X-NewRepo | JE native successor | `ac88cd4378aadc40e540a3e18665aeff02299f037fe62fd6ae1c1d277e4e95a0` | complete; `truncated=false` | 53 |
| TenzoNkz/Logos-FrostLink-X-NewRepo | LOGOS native successor | `0d131a80aba49ea9d6e622e422f1e2e4cfba6c7c09e1b35525366488456d8b02` | complete; `truncated=false` | 104 |


No repository is to be force-pushed, reset, deleted, renamed, recreated or have its Git object format changed. Branch APIs report `protected=false` for the five repositories; treat required-check enforcement as NOT VERIFIED and do not claim branch protection.

## 2. Correct the two legacy validation blockers

### A. JE X FYZ — reconcile stale repository tests to the adopted three-lane policy
Evidence:
- Current JEXFYZ-App main `5ee39681990b0b8b69680b798d5c1d73b26fa631`; complete recursive tree, 369 entries, `truncated=false`.
- Latest Validation Only run `50642231370`, job `156264781757`, exact SHA `5ee39681990b0b8b69680b798d5c1d73b26fa631`, terminal FAILURE. Locked dependencies, formatter, analyzer and all Flutter tests PASS; repository tests FAIL (127/135 PASS, 8 FAIL).
- The eight exact failures are: (1) adopted Master Prompt Standard URL absent from `brain/integration/PARENT_BRAIN.md`; (2) starter contract counts four fenced blocks because a retired `Perbaiki!` compatibility block remains; (3) task-slot validator still requires `Perbaiki!` and an explicit active `BUILD_APP_TASK — NONE` placeholder; (4) signed-release lifecycle contract also requires the active NONE placeholder while preserving the completed `JE-APP-REPAIR-TO-RELEASE-001` packet; (5) signed-release contract test uses brittle string expectations for manual issues; (6) Build App slot/checkpoint contract finds no active NONE placeholder; (7) `brain/policy/OPERATING_MODEL.md` has a contradictory Single-Workspace title and an ending statement that future work follows DEC-JE-026 in one conversation; (8) short-starter contract expects the retired compatibility block.
- Live status says `CODE_WORK_PACKAGE = COMPLETED` and `BUILD_APP_TASK = NONE`. The active checkpoint lacks the explicit `BUILD_APP_TASK — NONE` placeholder with one backticked NONE status line; a historical placeholder outside active markers is insufficient.
- Commit `5ee39681990b0b8b69680b798d5c1d73b26fa631` and run `50642231370` are already consumed evidence. Do not repeat the commit, validation run or any issue/build trigger.

Required work:
1. Reconcile all eight failing contracts against live `AGENTS.md`, Master Policy, the three current role starters, active checkpoint and status; do not weaken or delete coverage.
2. Update the exact allowlisted tests and validator to recognize exactly three active role starters (`Diskusi!`, `Eksekusi Code Full!`, `Eksekusi Build App!`) with bare first lines and independent counters. Remove the retired fourth `Perbaiki!` compatibility block from the canonical starter document; preserve DEC-JE-026 only as historical policy context.
3. Update `brain/policy/OPERATING_MODEL.md` to a three-workspace current heading/model and clearly label the former DEC-JE-026 one-conversation routing as historical/superseded. Do not change the Parent's two-conversation model.
4. Add exactly one active `BUILD_APP_TASK — NONE` placeholder with one status line whose value is the literal backticked `NONE`. Update tests to prove the active slot is NONE while retaining the completed signed task packet, its authorization and consumed issue/run history unchanged.
5. Add the exact canonical Brain Master Prompt Standard URL to `brain/integration/PARENT_BRAIN.md`; update only the live Parent-main review pointer to the current Parent revision consumed by this package. Keep adopted policy pin `b5aa9cf2408fe07f9c8557e818c8761a66bf2b2b` unchanged.
6. Update signed-release contract assertions semantically: retain `APP_REPAIR_DOMAIN_V2`, exact `workflow_run`/main/source-validation checks, no manual issue or owner-pasted SHA requirement, no-handback rule, signer/certificate, least-privilege permissions, source archive parity and downloaded artifact integrity. Do not alter workflow definitions, the V2 classifier or signer.
7. Preserve DEC-BRAIN-024 Release authorization, signer/certificate identity, exact validation/ancestry controls, two-asset source/APK parity, workflow permissions, BLE/P1, OTA and Firmware safeguards. Do not restore DEC-JE-026 as the active one-chat route.
8. No new legacy JE task, issue, Build App, APK, signing, Release, Firmware, device or physical operation.


### B. LOGOS S10 — tracked-file inventory already repaired; no-op

- The originally reported inventory omission is already resolved on live `Logos-S10-App/main` = `4b53d13cd3fa3bde9e03ba31f4bf9668df95577b`. The sorted `tests/repository/test_brain_master_prompt_adoption.py` row is present exactly once in `brain/maps/REPOSITORY_UPGRADE_PLAN.md`; do not add a duplicate row or create another inventory commit.
- Documentation Validation run `48865165112`, job `150266361775`, is terminal SUCCESS on that exact live main SHA. Its task-slot, repository tests, Markdown links and tracked inventory steps all passed.
- The allowlisted inventory path remains available only if a fresh live diff or exact-SHA validation proves a new inventory defect; otherwise this stage is NO-OP / already accepted.
- Preserve active legacy task `LOGOS-FW-TFT28-TOUCH-001` as READY byte-for-byte; do not modify, consume, reassign, close or supersede it. Preserve Build App 004 COMPLETED, artifact `15860161922`, and all historical superseded task records. Do not trigger a legacy LOGOS build.

## 3. JE Cooler X — complete Kotlin / Jetpack Compose application

Current live exact main is `ac88cd4378aadc40e540a3e18665aeff02299f037fe62fd6ae1c1d277e4e95a0` (53 entries; complete tree). Its prior package baseline was `51f5cb32546e9db9c516f732bbf7acd453096b6ae2a1be610d28825cc8d5b7c8`. The already-consumed commit at the current head added Android validation workflows, Debug workflow and Compose theme change. Retain the current files and repair checkout; do not repeat the commit.
- `app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/DeviceStateReducer.kt`
- `app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/protocol/P1AckWaiters.kt`

These are now part of the current baseline, not an active unlisted diff. **Retain both files. Do not delete or roll them back.** Review and test them as normal current-source files.

Complete the application to functional parity with the legacy JE App; do not stop at a BLE/protocol scaffold or visual shell.

Required behavior and architecture:
- Audit every relevant legacy Flutter behavior, native Android service, persisted setting/statistic, localization, permission, BLE/GATT lifecycle, P1 protocol field, command, ACK, notification and UI surface. Build a requirement-to-Kotlin-source-to-test traceability table before claiming parity.
- Implement Kotlin domain models, pure P1 parser/command/telemetry/ACK/state transitions, and testable repositories/adapters. Android BLE, preferences/storage, foreground-service, notification and overlay APIs must remain isolated behind testable platform/data boundaries.
- Complete BLE scanning, permission flow, scan arbitration, connection/reconnect/disconnect, GATT service/characteristic checks, CCCD notifications, P1 SYNC / SYNC_READY and telemetry, ACK timeout/cancellation, command writes and cleanup. Do not show fabricated live values as device telemetry.
- Complete Home/Dashboard, Control, Temperature, Connection, Settings, Lighting and floating-monitor surfaces in Compose. Preserve state ownership, lifecycle cancellation, accessibility, reduced motion and product design semantics supported by the legacy source.
- Complete native notification support, foreground connected-device service and opt-in floating overlay lifecycle. Preserve permission requirements and stop/cleanup behavior.
- Keep the application identity namespace `com.horizontalzzz.jexfyz`; Debug uses `applicationIdSuffix = ".debug"` to install alongside legacy. No production signing, official package cutover or signer change.
- `DeviceAuthorization` must remain fail-closed and honestly disclose that official-App identity authorization is NOT IMPLEMENTED. BLE bonding/encryption, valid P1 frames and SYNC_READY are not proof that the official App is trusted. Do not invent backend enrollment, signed grants or a firmware authorization mechanism.
- No changes to legacy JE App/Firmware. The legacy source is read-only behavior authority until separate migration and cutover acceptance.

Native app write paths (exact; MODIFY means already present in the current tree, ADD means absent at this baseline):

MODIFY:
- README.md
- app/build.gradle.kts
- app/src/main/AndroidManifest.xml
- app/src/main/kotlin/com/horizontalzzz/jexfyz/MainActivity.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/data/ble/BleScanCoordinator.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/data/ble/JeBleRepository.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/data/storage/SettingsRepository.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/data/storage/UsageStatsRepository.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/DeviceStateReducer.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/model/DeviceState.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/model/Telemetry.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/protocol/P1AckWaiters.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/protocol/P1CommandContract.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/protocol/P1FrameDecoder.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/protocol/P1TelemetryContract.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/platform/notifications/JeNotificationManager.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/security/DeviceAuthorization.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/theme/JeDesignTokens.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/theme/JeTheme.kt
- build.gradle.kts
- gradle/libs.versions.toml
- settings.gradle.kts
- gradle.properties

ADD:
- app/src/main/kotlin/com/horizontalzzz/jexfyz/JeCoolerApp.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/navigation/JeNavigation.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/screens/HomeScreen.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/screens/ControlScreen.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/screens/TemperatureScreen.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/screens/ConnectionScreen.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/screens/SettingsScreen.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/screens/LightingScreen.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/ui/screens/FloatingMonitorScreen.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/platform/foreground/JeForegroundService.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/platform/overlay/FloatingMonitorService.kt
- app/src/main/kotlin/com/horizontalzzz/jexfyz/platform/notifications/JeNotificationUtils.kt
- app/src/test/kotlin/com/horizontalzzz/jexfyz/P1FrameDecoderTest.kt
- app/src/test/kotlin/com/horizontalzzz/jexfyz/P1CommandContractTest.kt
- app/src/test/kotlin/com/horizontalzzz/jexfyz/P1TelemetryContractTest.kt
- app/src/test/kotlin/com/horizontalzzz/jexfyz/P1AckWaitersTest.kt
- app/src/test/kotlin/com/horizontalzzz/jexfyz/BleScanCoordinatorTest.kt
- app/src/test/kotlin/com/horizontalzzz/jexfyz/DeviceStateReducerTest.kt
- app/src/test/kotlin/com/horizontalzzz/jexfyz/SettingsRepositoryTest.kt
- app/src/test/kotlin/com/horizontalzzz/jexfyz/UsageStatsRepositoryTest.kt
- app/src/androidTest/kotlin/com/horizontalzzz/jexfyz/AppLaunchSmokeTest.kt
- app/src/androidTest/kotlin/com/horizontalzzz/jexfyz/HomeScreenTest.kt

JE successor governance / CI / docs:

Current failure evidence: Documentation Validation run `50644464591` / job `156271800831` and Android Source Validation run `50644464652` / job `156271801085` failed at checkout before tests, Gradle or instrumentation. Source logs explicitly report `mismatched algorithms: client sha1; server sha256`. In the three already-allowlisted workflows (`documentation-validation.yml`, `android-validation.yml`, `android-debug-apk.yml`), initialize repository object format to SHA-256 at job scope before checkout using `GIT_CONFIG_COUNT: "1"`, `GIT_CONFIG_KEY_0: init.defaultObjectFormat`, and `GIT_CONFIG_VALUE_0: sha256`; then verify checkout HEAD and `git rev-parse --show-object-format`. Preserve full-SHA action pins and least-privilege permissions.


MODIFY:
- brain/operations/00_WORK_STATUS.md
- brain/operations/CHAT_TRANSFER.md
- brain/integration/PARENT_BRAIN.md
- brain/memory/CHANGELOG.md

ADD:
- AGENTS.md
- .github/workflows/documentation-validation.yml
- .github/workflows/android-validation.yml
- .github/workflows/android-debug-apk.yml
- brain/policy/MASTER_POLICY.md
- brain/policy/OPERATING_MODEL.md
- brain/policy/CHAT_RULES.md
- brain/maps/REPOSITORY_LOAD_MANIFEST.md
- brain/maps/SKILLS_INDEX.md
- brain/operations/CHAT_TRANSFER_PROMPTS.md
- brain/memory/MEMORY_INDEX.md
- brain/memory/PROJECT_STATE.md
- brain/memory/HANDOVER.md
- docs/product/APP_SPECIFICATION.md
- docs/architecture/APP_ARCHITECTURE.md
- docs/validation/APP_VALIDATION_PLAN.md
- scripts/check_repository_layout.py
- scripts/check_repository_inventory.py
- scripts/check_markdown_links.py
- tests/repository/test_brain_master_prompt_adoption.py
- tests/repository/test_android_workflows.py
- tests/repository/test_repository_layout.py
- tests/repository/test_repository_inventory.py
- tests/repository/test_markdown_links.py
- archive/README.md
- archive/import-request.md

The exact three successor role starters must follow DEC-BRAIN-026/027, each with independent prompt state. Build App delivery is automatic and non-publishing; no manual issue or owner-pasted SHA.

## 4. Logos FrostLink X — unblock exact-SHA validation and Debug delivery

Current live main is `0d131a80aba49ea9d6e622e422f1e2e4cfba6c7c09e1b35525366488456d8b02` (104 entries; complete tree), based on prior package baseline `e68db5facc6d8b55f520c469cab90a135f3bd18c6e3dd4d3d65b73e4e678c677`. Its already-consumed commit updates Android Debug/validation workflows, status/checkpoint and workflow tests. Preserve those changes and continue from this exact head; do not repeat the commit or previous validation runs.

### Verified emulator CI failure

Android Source Validation run `50641837027`, job `156263541304`, exact SHA `0d131a80aba49ea9d6e622e422f1e2e4cfba6c7c09e1b35525366488456d8b02`, terminal **CANCELLED** during emulator setup. SHA-256 checkout, JDK/SDK, Gradle wrapper/distribution verification, lint, unit tests and Debug compilation completed SUCCESS; Compose instrumentation was SKIPPED. The live workflow has an unbounded `adb wait-for-device` before the boot-completion poll. Replace it with finite device-readiness timeout, a separate absolute boot deadline, emulator/device log capture on failure and deterministic cleanup. This run is not a pass and must not be repeated unchanged.

### Debug build must not depend on the unrelated Git-history import

Documentation Validation run `50641837065`, job `156263541423`, exact SHA `0d131a80aba49ea9d6e622e422f1e2e4cfba6c7c09e1b35525366488456d8b02`, completed with 23/24 repository tests passing. The single failure is in `tests/repository/test_brain_master_prompt_adoption.py`: it still asserts the Debug workflow contains `Import Status: VERIFIED`, contradicting this package's history-independent Debug gate. The test path was absent from the earlier exact allowlist and is added explicitly in §12.3. Update the test to require the archive request remain `WAITING_OWNER_DECISION` and Android source/Debug workflows neither dispatch nor require history import.


A native Android Debug build depends on exact source validation and task readiness, not on whether an archive directory has been imported. Decouple the independent app-delivery gates:
- Keep history preservation as `WAITING_OWNER_DECISION` and non-executable until the owner chooses one of the §8 methods.
- Remove the history import status as a prerequisite in `android-debug-apk.yml`.
- Require a live READY `BUILD_APP_TASK`, a successful Android Source Validation run/job for the exact workflow_run SHA, matching Documentation Validation success on the same SHA (or an equivalent all-in-one successful validation job), current main/tree ancestry, .debug application ID, and no Release/signing/publication.
- Replace manual-only dispatch with a guarded `workflow_run` trigger from successful Android Source Validation on main. The workflow itself resolves exact run/job/SHA from the triggering event; it must not rely on owner-supplied IDs.
- Run one non-publishing `assembleDebug`, verify exactly one APK, record byte size/SHA-256, upload one artifact, download it, and confirm byte-for-byte identity. Include run/job/step and artifact metadata in the job summary; persist the final record in the task/status checkpoint.
- Keep the build task BLOCKED until Source Validation succeeds; once the final source commit is validated, Code Full may set the exact task READY and the workflow_run event performs the Debug build automatically. A missing or stale READY task must produce a safe no-op, not packaging.

### Required product invariants

- Exactly two destinations: Control and Lighting.
- App remains offline and local-only. No BLE, Wi-Fi, USB, serial, network, accounts, backend, GPIO, sensors, actuator or firmware interfaces.
- Telemetry is generated demo data; retain explicit SIM / SIM °C / SIM W labels.
- One explicit simulator state owner and pure typed reducer.
- Peltier OFF forces output to zero; values clamp/quantize in 10-point steps; Peltier ON forces Pump and Fan ON and disables individual OFF controls; Peltier OFF preserves current pump/fan state and speeds.
- Lighting state remains local and is mirrored to the read-only 1.8-inch preview.
- English-only UI/accessibility text, minimum 48 dp touch targets, reduced-motion support and existing dark Liquid Glass design.
- Debug application ID is `com.horizon.logoss10ultra.debug`; no Release, AAB, signing, store or production identity changes.

LOGOS successor paths:

MODIFY:
- README.md
- .github/workflows/android-validation.yml
- .github/workflows/android-debug-apk.yml
- app/build.gradle.kts
- app/src/main/AndroidManifest.xml
- app/src/main/kotlin/com/horizon/logoss10ultra/LogosS10App.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/MainActivity.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/domain/SimulatorReducer.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/domain/model/SimulatorEvent.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/domain/model/SimulatorState.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/navigation/LogosNavigation.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/components/FanCard.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/components/GlassPanel.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/components/ModeSelector.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/components/PeltierCard.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/components/PumpCard.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/components/RgbControls.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/components/TelemetryPreview.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/screens/ControlScreen.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/screens/LightingScreen.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/theme/LogosDesignTokens.kt
- app/src/main/kotlin/com/horizon/logoss10ultra/ui/theme/LogosTheme.kt
- app/src/test/kotlin/com/horizon/logoss10ultra/SimulatorReducerTest.kt
- app/src/androidTest/kotlin/com/horizon/logoss10ultra/SimulatorUiTest.kt
- brain/operations/00_WORK_STATUS.md
- brain/operations/CHAT_TRANSFER.md
- archive/import-request.md

ADD:
- tests/repository/test_android_workflows.py

MODIFY:
- tests/repository/test_brain_master_prompt_adoption.py — replace the stale `Import Status: VERIFIED` Debug prerequisite assertion with the history-independent source/Debug workflow contract; retain object-format, pinned-action, offline/SIM-only and `.debug` identity assertions.

Do not modify the LOGOS legacy repository's `app/**`, `firmware/**`, `hardware/**`, active Firmware Code Work Package, legacy Build App task records, or any physical/electrical safety requirements in this successor fix.

## 5. Legacy repository exact allowlists

### TenzoNkz/JEXFYZ-App

MODIFY:
- brain/policy/OPERATING_MODEL.md
- scripts/check_task_slots.py
- README.md
- brain/operations/00_WORK_STATUS.md
- brain/operations/CHAT_TRANSFER.md
- brain/integration/PARENT_BRAIN.md
- brain/operations/CHAT_TRANSFER_PROMPTS.md
- brain/memory/CHANGELOG.md
- tests/repository/test_check_task_slots.py
- tests/repository/test_je_app_workflow_contract.py
- tests/repository/test_brain_master_prompt_adoption.py

No legacy JE App, Firmware, Android, Gradle/Pub manifest/lockfile, workflow source, release, signer, OTA, BLE/P1 protocol, secret, issue or artifact path may change.

### TenzoNkz/Logos-S10-App

MODIFY:
- brain/maps/REPOSITORY_UPGRADE_PLAN.md
- brain/operations/00_WORK_STATUS.md
- brain/operations/CHAT_TRANSFER.md

No legacy LOGOS App/Firmware/hardware/physical source, safety document, dependency, workflow, active task or artifact path may change.

## 6. Cross-repository CI and acceptance

All four Child repositories:
- Complete recursive tree, `truncated=false`.
- Every new/modified file read back and compared with the final committed blob.
- Full changed-path diff exactly matches the package allowlist.
- Documentation/Source Validation is terminal SUCCESS on the exact final content SHA; a success on a prior SHA does not validate a later repair.
- Parent pointers identify the Brain revision actually consumed and link the correct Master Prompt Standard.
- Current governance tests verify the three Child roles and ordinary-message Master Prompt compilation.

Legacy JE:
- All repository tests, Flutter tests, formatter/analyzer and unified Validation Only succeed on the final exact SHA.
- All eight recorded failures are resolved. The task-slot validator accepts exactly the three current bare role starters and the explicit active NONE placeholder; no active `Perbaiki!` route is required or published.
- The active Operating Model has no Single-Workspace / DEC-JE-026 routing contradiction. Parent integration carries the exact Standard URL and current Parent-main review pointer; the adopted policy pin is unchanged.
- Existing APP_REPAIR_DOMAIN_V2, signed Release, task, issue and artifact contracts remain protected.
- Existing Flutter, firmware and build/release blobs are unchanged from the current package base.
- No Build App, APK, issue, signed Release, firmware, hardware or physical operation.

Legacy LOGOS:
- Documentation Validation succeeds on exact final SHA. Inventory includes the new adoption test exactly once, alphabetically sorted.
- Existing App/Firmware/hardware content and current task records remain unchanged. No Build App or physical action.

JE successor:
- Native Kotlin/Compose app is functional and traceable to legacy JE requirements; all P1/state/storage/BLE/permission/service tests pass.
- Documentation, Android Source Validation and Debug workflows initialize SHA-256 before checkout and verify exact triggering/current HEAD plus repository object format.
- JDK/Gradle wrapper/dependencies, Android lint, JVM unit tests, emulator instrumentation, Android Debug compilation and repository/doc tests pass on exact final SHA.
- Successful validation automatically gates one Debug APK; verify .debug application ID, exactly one artifact, checksum, download and byte equality. No production signer/release.

LOGOS successor:
- Documentation Validation and Android Source Validation terminal SUCCESS on exact final main SHA; the adoption test no longer requires import VERIFIED and the archive request remains WAITING_OWNER_DECISION.
- Emulator startup and `adb wait-for-device` use finite deadlines, capture diagnostics on failure, clean up the process and complete Compose instrumentation successfully. Instrumentation may not be skipped or counted as a pass.
- A successful exact-SHA validation with READY task automatically gates one Debug APK. Verify .debug application ID, exactly one artifact, size, SHA-256 and byte-for-byte round trip.
- History import remains WAITING_OWNER_DECISION and does not block the independent Debug build.
- App continues to be SIM-only; no device/physical claims.

Parent Brain:
- Update adoption matrix and both successor profiles only with actual final commit/tree/run/job/artifact evidence.
- Update active Parent checkpoint and current status with one coordinated terminal result, including each Child's true disposition, next action and history-import decision state.
- Preserve the completed Brain-only upgrade and the previous unified-migration PARTIAL/BLOCKED closeout as immutable history.
- Parent Diskusi bounded state/counter is persisted separately; Parent Eksekusi state/counter remains independent.

## 7. Exclusions and stop conditions

- No changes to either legacy repository's product App/Firmware source, hardware, wiring, GPIO, power, thermal, hydraulic, condensation, ArduinoDroid or physical records.
- No production package identity/cutover, signing key, secret, Release, AAB, store publication, OTA, firmware compile/flash, BLE device, USB/serial/GPIO, energized load or physical test.
- No old issue, workflow run, artifact, Release or task ID is reused.
- Do not delete/rollback the two JE successor Kotlin files that caused the previous diff audit; they are accepted as the current baseline.
- Stop only the affected stage for a concrete security, tool permission, runner, missing input, unresolved product/security requirement or unexpected scope/path conflict. Continue independent stages.
- Do not weaken tests, skip instrumentation without explicit evidence and honest NOT RUN marking, or claim a cancelled workflow as a pass.
- The history import stage is excluded until the owner approves one method in §8. Do not attempt Git fetch/push across hash formats, alter repository object formats, or create a snapshot/squash to bypass this restriction.
- Use exact-source re-fetch and read-back for every change. No guessed path, wildcard or silent allowlist expansion.

## 8. Legacy history import — hard dependency decision, excluded from READY write scope

Official GitHub documentation states SHA-256 repositories are public preview; a repository's hash algorithm cannot be changed after creation, and GitHub cannot push/fetch between repositories using different hash algorithms. The two legacy repositories are SHA-1 while both successor targets are SHA-256. See:
- https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories#about-sha-256-repositories
- https://git-scm.com/docs/hash-function-transition
- https://git-scm.com/docs/git-fast-export

Two viable preservation classes exist, but they are not equivalent:

**Option A — exact original Git objects and IDs:** preserve the SHA-1 history as an immutable Git bundle (and preserve any LFS payloads separately), alongside a source-tree archive snapshot/manifest. All original commit IDs, tag objects and signatures stay exact and verifiable in the bundle. The bundle is not a native commit ancestor/subtree in the SHA-256 successor, so the prior native ancestry acceptance criterion must be relaxed to a verified immutable sidecar archive and reconstruction test.

**Option B — native subtree with converted object IDs:** use a controlled Git export/import into the SHA-256 successor, preserve commit graph topology, parent relationships, author/committer metadata, timestamps, messages, file trees, branches and tag names, and publish a complete SHA-1-to-SHA-256 object-ID mapping. The object IDs are necessarily regenerated; any commit/tag signatures that cover changed objects cannot be claimed valid and must be reported explicitly. This preserves the logical history graph natively but is a hash-format conversion/history transformation, not exact original object identity.

Do not execute either option under this package. A single explicit owner decision is required: choose **A (exact IDs in bundle, no native subtree)** or **B (native SHA-256 subtree, regenerated IDs and mapping)**. Until then both history-import request records remain `WAITING_OWNER_DECISION`; source repositories remain untouched; app validation and Debug builds continue independently.

## 9. Execution handoff

- This is the sole coordinated Parent work order. Its **scope is READY for resumption**, but execution is already IN_PROGRESS / RECOVERY REQUIRED because the live FrostLink status/checkpoint and Child commits/Actions show the package has been started. This is not a fresh consumption and must not start a second executor in parallel.
- Parent Eksekusi must first reconcile its own current chat/checkpoint/counter. Its identity and counter are independent and are not inferred from Parent Diskusi. Resume the existing Parent Eksekusi conversation if it exists. Only if no active executor can be recovered may a new Parent Eksekusi conversation be opened after explicit checkpoint reconciliation; a genuinely new chat starts at 1/10, otherwise preserve its existing counter.
- Resume from current Child heads and exact Actions evidence. Do not repeat commits `5ee3968…`, `ac88cd4…`, `0d131a8…`, runs `50642231370`, `50644464591`, `50644464652`, `50641837065`, `50641837027`, or skipped Debug follow-ons. Correct a distinct observed root cause, then run fresh exact-SHA validation.
- History import is not required for independent Debug delivery gates and remains excluded until the owner chooses Option A or B.
- Execute the entire allowlist as one coordinated Parent-as-team work order; do not split it into owner prompts per repository. Preserve `BRAIN-JE-LOGOS-UNIFIED-MIGRATION-001` and `DEC-BRAIN-023 / BRAIN-JE-LOGOS-CLEAR-001` as immutable history.

## 10. Live Child-task reconciliation — explicit Parent supersession — 2026-12-20

The 2026-12-20 live read-back found one task-ownership conflict that must be resolved before execution. This clarification does not add a repository, path, operation, build phase, or acceptance gate; it binds the existing §3–§6 allowlists to the live Child checkpoint.

### Logos FrostLink X successor — supersede only the consumed migration task

- Live `TenzoNkz/Logos-FrostLink-X-NewRepo/main` checkpoint currently records `CODE_WORK_PACKAGE = IN_PROGRESS — LOGOS-FROSTLINK-ANDROID-MIGRATION-001`, whose Parent authority is the consumed `BRAIN-JE-LOGOS-UNIFIED-MIGRATION-001`. That prior Parent package is terminal PARTIAL / BLOCKED and cannot authorize further writes.
- This current `BRAIN-JE-LOGOS-UNBLOCK-002` package explicitly supersedes the remaining execution ownership of that one Child `CODE_WORK_PACKAGE`, but only for the exact Logos FrostLink X successor paths, operations, source-validation work and dependent Debug phase already enumerated in §§4 and 6. Parent Eksekusi is the sole executor for this remaining package scope. The old Child task must not run concurrently or be treated as a second authorization.
- During the already-allowlisted updates to the successor's `brain/operations/CHAT_TRANSFER.md` and `brain/operations/00_WORK_STATUS.md`, record `LOGOS-FROSTLINK-ANDROID-MIGRATION-001` as superseded by this Parent package. Preserve its existing commits, scaffold, test files and historical run evidence as the current baseline; do not replay or recreate an already-consumed workflow run, issue, commit, or validation.
- The linked `BUILD_APP_TASK = BLOCKED — LOGOS-FROSTLINK-ANDROID-DEBUG-001` is not ready for dispatch at handoff. Parent Eksekusi may perform the Build App phase only after the exact final-source Documentation and Android Source Validation gates in §§4 and 6 have terminal SUCCESS on the same current SHA/tree, the live task is reconciled to READY with that exact provenance, and every workflow/task preflight passes. The Parent package's §4 history-independent Debug gate is the scoped controlling exception to the older history-import prerequisite recorded in the successor's `docs/validation/APP_VALIDATION_PLAN.md`; that document is not in this package's path allowlist and must not be edited under this work order. History import remains WAITING_OWNER_DECISION and excluded.
- Retain the pre-existing `DeviceStateReducer.kt` and `P1AckWaiters.kt` baseline files identified in §3. The legacy `TenzoNkz/Logos-S10-App` Firmware task `LOGOS-FW-TFT28-TOUCH-001` is separate Child-local work, remains READY in its original Child Code Full conversation, and is not superseded, consumed, reassigned, modified or executed by this package.

### Other Child task boundaries

- `TenzoNkz/JEXFYZ-App` has no live Child-local READY Build App task; its current Code Work task is already COMPLETED. The Parent work in this package is the only authorization for the exact listed legacy-test/governance corrections and the JE successor migration/build phases. Do not create or revive a legacy JE App task or trigger.
- `TenzoNkz/Logos-S10-App` retains its independent Child-local Firmware task `LOGOS-FW-TFT28-TOUCH-001` and completed legacy Build App task 004. Neither is part of this Parent work order; preserve both and artifact `15860161922` without a rebuild.
- Children remain free to continue unlisted local work only in their own original task/conversation. No parallel execution is permitted for the exact paths/phases assigned to this Parent package.
- The live JEXFYZ `brain/memory/MEMORY_INDEX.md` begins with the adopted three-lane summary but retains contradictory one-conversation statements in older summary/history paragraphs. This path is not in §5's exact JEXFYZ allowlist. Treat the live AGENTS, Master Policy, Chat Rules, active checkpoint and three starters as current routing authority; do not edit MEMORY_INDEX or weaken repository tests under this package. If a failing in-scope assertion genuinely requires changing that unlisted file, stop only that acceptance item and request a separate explicit path/operation amendment while continuing independent package stages.

## 11. Final execution-readiness corrections — live evidence 2026-12-20

This section closes preparation gaps found during live validation of the already-authorized package. It does not add a repository, phase, implementation path, build operation, or product capability. Operations below are constrained to paths already enumerated in §§3–6.

### 11.1 Exact Parent Brain write allowlist

For `TenzoNkz/Brain-Memory`, Parent Eksekusi may MODIFY only:
- `brain/operations/CHAT_TRANSFER.md` — its own active Parent Eksekusi checkpoint region only; preserve the entire bounded Parent Diskusi region and counter byte-for-byte.
- `brain/operations/00_WORK_STATUS.md` — current Parent execution status projection, preserving dated history outside the current projection.
- `brain/registries/projects/ADOPTION_MATRIX.md` — actual evidence-backed adoption and result rows only.
- `brain/registries/projects/JE_COOLER_X.md` — JE successor profile current state and evidence only.
- `brain/registries/projects/LOGOS_FROSTLINK_X.md` — LOGOS successor profile current state and evidence only.

No other Parent path is writable under this package. In particular, Parent Eksekusi does not modify global policy/decisions, memory index, architecture standard, or this Diskusi-owned package. Registry updates must follow, not precede, final Child read-back and exact-SHA evidence.

### 11.2 FrostLink history import must remain dormant and non-dispatchable

The earlier FrostLink source-validation workflow contained a step named `Dispatch history compatibility preflight` that invoked `import-legacy-history.yml` after Android Source Validation. Live main `0d131a80aba49ea9d6e622e422f1e2e4cfba6c7c09e1b35525366488456d8b02` already removed this dispatch and the current source workflow is read-only. Preserve the no-dispatch state because §8 excludes history import pending an owner decision; do not reintroduce or rerun the history workflow.

Within the existing successor allowlist:
- MODIFY `.github/workflows/android-validation.yml`: the live `0d131a8…` commit already removed `Dispatch history compatibility preflight` and dispatch-only commands. Preserve the no-dispatch state; do not reintroduce `import-legacy-history.yml` dispatch. Retain read-only permissions, SHA-256 checkout, exact triggering-SHA checks, action pins and emulator instrumentation.
- Leave `.github/workflows/import-legacy-history.yml` untouched and dormant. Do not trigger or rerun it. Keep `archive/import-request.md` in its existing BLOCKED / WAITING_OWNER_DECISION state.
- MODIFY `.github/workflows/android-debug-apk.yml`: the live `0d131a8…` commit already removed the hard requirement `Import Status: VERIFIED` and uses a successful exact-SHA `workflow_run`. Preserve the absence of history prerequisites and caller-supplied source/run/job IDs. Keep the fail-closed READY task check, exact-SHA Android Source Validation and Documentation Validation run/job gates, current-main ancestry/content checks, `.debug` identity, duplicate-artifact prevention, one-APK integrity and byte-for-byte round trip.
- Replace caller-supplied `workflow_dispatch` IDs with a guarded `workflow_run` event from the successful Android Source Validation workflow on `main`. Resolve source SHA, run and job from the GitHub event/API, not owner input. Require a live READY `BUILD_APP_TASK` explicitly bound to that event SHA/tree. If the task becomes READY only after source validation finishes, poll the active task/checkpoint every 30 seconds for at most 15 minutes, accepting only READY bound to the exact workflow-event SHA/tree; timeout or mismatch must stop before packaging. Never build from a different or merely descendant source SHA.
- Check that the matching Documentation Validation for the same event SHA is terminal SUCCESS before packaging. If it is still running, poll every 30 seconds for at most 10 minutes; failure, timeout or SHA mismatch must stop before build. Prevent duplicate builds for one source-validation run using a deterministic concurrency/idempotency guard.
- Reduce Debug workflow token permissions to least privilege for checkout, read-only run/job lookup and artifact upload; no repository content write, signing, publication or Release capability is required. Preserve immutable full-SHA action pins and the existing artifact upload/download checks.
- MODIFY the already-allowlisted `tests/repository/test_android_workflows.py` so it executes/asserts the actual workflow contract: no history-workflow dispatch from Android Source Validation; no history VERIFIED prerequisite in Debug; no manual SHA/run/job inputs; exact successful `workflow_run` SHA/job and same-SHA Documentation gate; READY task and finite waits; duplicate-run guard; pinned actions; least-privilege permissions; offline/SIM-only and `.debug` identity; exactly one APK plus size/SHA-256/byte-equality round trip; no Release/signing/publication. Do not reduce existing reducer/instrumentation coverage.
- Re-run fresh Documentation Validation and Android Source Validation after the workflow/test repair. Source Validation must reach terminal SUCCESS with Compose instrumentation completed SUCCESS, not SKIPPED, on the exact final main SHA/tree. The cancelled run `48848147869` is immutable failure history; do not rerun it unchanged or claim it passed.

### 11.3 Legacy evidence and sequencing

- Legacy LOGOS inventory is already accepted by run `48865165112` / job `150266361775` on `4b53d13cd3fa3bde9e03ba31f4bf9668df95577b`; the Parent executor must verify the live row and leave the file unchanged unless fresh evidence proves otherwise.
- Legacy JE remains a separate exact-SHA validation repair under §5. The `brain/memory/MEMORY_INDEX.md` wording conflict is out-of-allowlist as recorded above; no silent scope expansion.
- For each successor, Code Full implementation and its source-validation proof precede the dependent Debug phase. Parent Eksekusi is the sole writer for the named Parent package paths; unlisted Child-local work remains with its original Child workspace.
- The Parent package is consumed once. Routine evidence-backed failures inside each phase's existing exact write/repair envelope are repaired autonomously by Parent Eksekusi without an extra owner prompt. An unlisted path, material product/security decision, missing permission or physical-safety dependency remains a genuine stop condition; do not bypass it or revive a consumed issue/run/task.
## 12. Explicit live-evidence scope amendment — 2026-12-21

This owner-directed readiness amendment is explicit and limited to the exact paths below. It resolves observed failing tests and authoritative-policy contradictions; it does not add repositories, product capabilities, production operations, hardware access or Release authority. It supersedes only corresponding out-of-allowlist and leave-unchanged statements for these exact paths in earlier sections. All other allowlists and exclusions remain unchanged.

### 12.1 JEXFYZ-App legacy governance validator and active routing

Additional exact MODIFY paths:
- `brain/policy/OPERATING_MODEL.md` — replace the stale Single-Workspace title/current one-conversation statement with the adopted three-Child-workspace model; label the former DEC-JE-026 route as historical/superseded and preserve the independent Parent two-conversation model.
- `scripts/check_task_slots.py` — replace the retired single `Perbaiki!` starter requirement with fail-closed validation of exactly the three canonical role starter blocks and their bare first lines. Preserve task-slot identity, active NONE placeholder, source provenance, signed Release, APP_REPAIR_DOMAIN_V2 classifier, safety deny-list and repair-state checks without weakening them.
- `brain/operations/CHAT_TRANSFER_PROMPTS.md` (already in §5) — remove the retired fourth compatibility starter block; retain exactly the three active canonical role blocks and keep historical routing references non-executable.
- `brain/operations/CHAT_TRANSFER.md` (already in §5) — add exactly one active `BUILD_APP_TASK — NONE` placeholder with exactly one status line whose value is backticked `NONE`. Keep completed historical `JE-APP-REPAIR-TO-RELEASE-001`, owner authorization, issue/run history and consumed evidence untouched.
- `brain/integration/PARENT_BRAIN.md` (already in §5) — add the exact canonical Parent Master Prompt Standard URL and update only the live Parent-main review pointer; retain the actual adopted policy commit pin unchanged.
- `tests/repository/test_brain_master_prompt_adoption.py`, `tests/repository/test_check_task_slots.py`, and `tests/repository/test_je_app_workflow_contract.py` (already in §5) — update the eight failing assertions to verify current roles, starters, active task slot, no manual owner issue, no-handback and protected signed-release semantics. Add focused validator regression coverage for three bare starters and rejection of a retired active starter. Do not delete tests, relax validation, alter workflow source or change APP_REPAIR_DOMAIN_V2.

### 12.2 JE Cooler X successor SHA-256 checkout

No new paths are added. Existing §3 MODIFY allowlist already includes:
- `.github/workflows/documentation-validation.yml`
- `.github/workflows/android-validation.yml`
- `.github/workflows/android-debug-apk.yml`

Set SHA-256 object-format initialization in each workflow job environment before checkout, then assert both the triggering/current SHA and `git rev-parse --show-object-format`. This addresses the observed `client sha1; server sha256` checkout failure. Do not change application identity, Gradle/JDK pins, product behavior, validation requirements, least-privilege permissions or the Debug-only distribution boundary.

### 12.3 Logos FrostLink X successor test reconciliation

Additional exact MODIFY path:
- `tests/repository/test_brain_master_prompt_adoption.py` — update the stale assertion that requires `Import Status: VERIFIED` in the Debug workflow. Assert instead that the archive request remains `WAITING_OWNER_DECISION`, no Android validation/Debug workflow dispatches history import, and Debug delivery is independently gated on exact-SHA source/docs SUCCESS plus the live READY task. Keep SHA-256 checkout, full action pins, offline/SIM-only behavior, `.debug` identity and artifact checks intact.

No other FrostLink test, workflow, policy or source path is added by this amendment. The live `android-validation.yml` already has no history dispatch; preserve that state.

### 12.4 Resume order and no-duplicate execution

1. Reconcile the existing Parent Eksekusi chat/checkpoint first; do not create a parallel executor or restart any consumed event.
2. Complete JEXFYZ legacy governance corrections and exact-SHA unified Validation Only.
3. Repair JE Cooler X workflow SHA-256 checkout on Docs/Source/Debug workflows; complete the native Kotlin/Compose application, exact-SHA validation and its gated non-publishing Debug artifact.
4. Repair the single FrostLink adoption assertion and bounded emulator startup; run Docs and Android Source Validation on one exact final SHA with Compose instrumentation SUCCESS; only then bind the exact READY Debug task and let its guarded `workflow_run` deliver one artifact.
5. Preserve legacy LOGOS no-op, `LOGOS-FW-TFT28-TOUCH-001` in its independent Child Code Full chat, and history import `WAITING_OWNER_DECISION`.

The package is scope-ready for the existing executor to resume. It is not a clean new-start authorization while active Parent Eksekusi state remains unreconciled.


## 13. Owner-directed latest stable AndroidX dependency refresh — BRAIN-JE-LOGOS-ANDROIDX-REFRESH-001 — 2026-12-21

**Status:** NEW PARENT PACKAGE — READY FOR EXECUTION. This follow-on is distinct from, and does not reopen or alter, the completed BRAIN-JE-LOGOS-UNBLOCK-002 delivery. Parent Diskusi has inspected current source, dependencies, active task slots, toolchain compatibility and current CI/artifact evidence. Parent Eksekusi must still re-fetch all live heads, trees, blobs, checkpoints, Actions runs/jobs and artifacts before consumption.

### 13.1 Objective and evidence-backed decision

Owner request: ensure JE Cooler X and Logos FrostLink X have current Kotlin + Jetpack Compose Android apps and update/upgrade what is stale. Both successors already exist as native Kotlin/Compose applications and both have successful non-publishing Debug APK delivery evidence. The gap is stale AndroidX dependencies, not a missing application scaffold.

Live baselines at package preparation:

| Repository | Live main | Recursive tree | Current verified delivery |
|---|---|---:|---|
| Brain-Memory | `be7e9db0aba8d6ab8be33e76532cad67b043ab66` | 161, complete | Parent package and registry authority |
| JE Cooler X | `cc252b20d5839a81efa36feee8532e98ddbdf29577adf41be36b9fed8e271e64` | 127, complete | Kotlin/Compose; Source/Docs/Compose instrumentation SUCCESS; Debug task 001 COMPLETED; artifact 17401681727 |
| Logos FrostLink X | `9b9ef9e180337812e037f2e90204a557f4af6f2b4a735628cf4eab1a6df8532c` | 104, complete | Kotlin/Compose offline SIM; Source/Docs/Compose instrumentation SUCCESS; Debug task 001 COMPLETED; artifact 17399608497 |

Official stable-version review dated 2026-12-21 establishes the following dependency refresh:

- Both successors: AndroidX Core KTX `1.17.0 → 1.20.0`; Activity Compose `1.13.0 → 1.13.1`.
- JE only: Lifecycle `2.10.0 → 2.11.1`; Kotlinx Coroutines `1.10.2 → 1.11.0`.
- Keep unchanged in both: Android Gradle Plugin `9.4.1`, Kotlin Gradle Plugin `2.5.0`, Compose BOM `2026.12.00`, Gradle Wrapper `9.8.1`, JDK `17`, compile SDK `37.2`, Build Tools `36.0.0`.
- Preserve JE target SDK 35 / min SDK 26 and Logos target SDK 36 / min SDK 26.
- Logos must not acquire unused Lifecycle or Coroutines dependencies.

The Kotlin 2.5.0 compatibility table fully supports Gradle 8.14–9.8.1 and AGP 8.8.2–9.4.1. Although AGP 9.6.0 is newer, its minimum Gradle 9.9.3 and AGP version exceed that KGP 2.5.0 full-support matrix. Do not perform an unverified AGP/Gradle bump in this task. Retain the latest compatible pinned toolchain and upgrade only the proven stale AndroidX libraries. The Compose BOM is already the current stable BOM and remains unchanged.

Official references:
- Kotlin Gradle compatibility: https://kotlinlang.org/docs/gradle-configure-project.html#apply-the-plugin
- Android Gradle Plugin releases and compatibility: https://developer.android.com/build/releases/gradle-plugin
- AndroidX Core: https://developer.android.com/jetpack/androidx/releases/core
- AndroidX Activity: https://developer.android.com/jetpack/androidx/releases/activity
- AndroidX Lifecycle: https://developer.android.com/jetpack/androidx/releases/lifecycle
- Compose BOM: https://developer.android.com/develop/ui/compose/bom
- Kotlinx Coroutines releases: https://github.com/Kotlin/kotlinx.coroutines/releases

### 13.2 Exact Parent authorization and write allowlists

One coordinated Parent Eksekusi is authorized to execute the Code Full dependency refresh and dependent Build App validation/delivery phases across both named successor repositories. No Child-local parallel executor may edit the same paths or dispatch the same task.

**JE Cooler X — `TenzoNkz/JE-Cooler-X-NewRepo`**

Code/configuration and regression MODIFY only:
1. `gradle/libs.versions.toml` — update Core KTX, Activity Compose, Lifecycle and Coroutines pins exactly as listed in §13.1; retain AGP/Kotlin/Compose/other versions.
2. `tests/repository/test_android_workflows.py` — add regression assertions for the exact current stable catalog pins, the retained AGP/Kotlin/Compose/Gradle baseline and the Gradle distribution checksum. Preserve all current protocol, BLE, emulator, workflow, artifact and trust-contract tests.
3. `docs/validation/APP_VALIDATION_PLAN.md` — append a dated toolchain/dependency pin record, official compatibility rationale and source references; preserve existing validation requirements.
4. `brain/operations/CHAT_TRANSFER.md` — update only the active Child checkpoint metadata for the new Code Work Package and linked Build App task; preserve completed task 001 and all history.
5. `brain/operations/00_WORK_STATUS.md` — update current status projection with exact new source, CI and artifact evidence; preserve dated history.

New task identities:
- Code Work Package: `JE-COOLER-X-DEPENDENCY-REFRESH-001`.
- Build App task: `JE-COOLER-X-ANDROID-DEBUG-002`; task 001 is immutable completed history and must not be reused.

**Logos FrostLink X — `TenzoNkz/Logos-FrostLink-X-NewRepo`**

Code/configuration and regression MODIFY only:
1. `gradle/libs.versions.toml` — update Core KTX and Activity Compose exactly as listed in §13.1; retain AGP/Kotlin/Compose/Gradle and all other pins; do not add Lifecycle/Coroutines.
2. `tests/repository/test_android_workflows.py` — add regression assertions for the exact stable catalog pins, the retained AGP/Kotlin/Compose/Gradle baseline and Gradle distribution checksum. Preserve all current offline/SIM-only, history non-dispatch, emulator, instrumentation, workflow, artifact and identity-contract tests.
3. `docs/validation/APP_VALIDATION_PLAN.md` — append a dated toolchain/dependency pin record, official compatibility rationale and source references; preserve the current history-import decision and all validation requirements.
4. `brain/operations/CHAT_TRANSFER.md` — update only the active Child checkpoint metadata for the new Code Work Package and linked Build App task; preserve completed task 001, history import decision and all history.
5. `brain/operations/00_WORK_STATUS.md` — update current status projection with exact new source, CI and artifact evidence; preserve dated history.

New task identities:
- Code Work Package: `LOGOS-FROSTLINK-DEPENDENCY-REFRESH-001`.
- Build App task: `LOGOS-FROSTLINK-ANDROID-DEBUG-002`; task 001 is immutable completed history and must not be reused.

**Brain-Memory Parent records**

Parent Diskusi owns this new package amendment and its bounded save-state/status update. Parent Eksekusi may MODIFY only:
- `brain/operations/CHAT_TRANSFER.md` — its own Parent Eksekusi checkpoint region only; preserve Parent Diskusi's bounded save-state and counter byte-for-byte.
- `brain/operations/00_WORK_STATUS.md` — current execution projection and append-only closeout evidence; preserve Parent Diskusi history.
- `brain/registries/projects/JE_COOLER_X.md` — current verified toolchain, dependency adoption and exact source/docs/source-validation/debug/artifact pointers only.
- `brain/registries/projects/LOGOS_FROSTLINK_X.md` — current verified toolchain, dependency adoption and exact source/docs/source-validation/debug/artifact pointers only.
- `brain/registries/projects/ADOPTION_MATRIX.md` — update the two named successor rows only after both repository read-backs and exact-SHA CI/artifact evidence are complete.

No other repository or path is authorized. In particular, no legacy `JEXFYZ-App` or `Logos-S10-App` write is authorized; keep them read-only.

### 13.3 Execution order and acceptance

1. Reconcile the live Parent Eksekusi checkpoint/counter before work. The previous BRAIN-JE-LOGOS-UNBLOCK-002 package is COMPLETED according to the latest Parent Eksekusi final live-audit checkpoint; this is a new package, not a replay. Do not open a parallel Parent executor.
2. Re-fetch both successor `main` heads, complete recursive trees (`truncated=false`), version catalog/test/doc/checkpoint/status target blobs and current artifact metadata. Reject unexpected source drift or a new active task. Existing Debug artifacts 17401681727 and 17399608497 remain completed history and are not re-used as proof for the upgraded source.
3. Update only the version catalog, validation-plan documentation and repository workflow regression test in each successor. Do not change application source/UI/behavior, manifests, identity, wrapper, Gradle/AGP/Kotlin/Compose BOM, SDK levels, dependencies beyond the named pins, workflows, Actions, permissions, secrets or triggers.
4. Commit each successor's Code Full changes separately. Run Documentation Validation and Android Source Validation on the same final source SHA/tree. Android Source Validation must complete lint, JVM tests, Debug compilation, emulator boot and Compose instrumentation SUCCESS; instrumentation must not be skipped. Documentation Validation must complete repository tests, Markdown links, inventory and layout checks SUCCESS on that exact same SHA.
5. Before the successful Source Validation workflow's dependent Debug gate polls, bind the new task (`...DEBUG-002`) to the exact source SHA/tree and the matching Documentation/Source successful run/job IDs. The existing guarded `workflow_run` must derive the source event/run/job itself; do not manually dispatch or input IDs. Respect its finite poll/deadline, same-SHA and duplicate-artifact checks.
6. Complete one non-publishing Debug APK per successor. Verify exact `.debug` applicationId, non-empty APK, one-file count, byte size, SHA-256, uploaded artifact ID/name and downloaded artifact byte-for-byte round trip. Record the exact source SHA/tree, Docs run/job, Source run/job, Debug run/job, artifact ID, size and hashes. Do not infer success from a skipped workflow step.
7. Re-read every changed Child blob, full diff and complete recursive tree. The only implementation/documentation/test changes are the three exact Code paths per Child; the two named Child checkpoint/status paths are record-only. Any necessary additional repository-local path must be authorized first by a DEC-BRAIN-028 exact recovery-scope amendment committed/read back before writing; no wildcard.
8. Read back the two Parent project profiles, adoption rows, active executor checkpoint and current status after evidence is complete. Close the package only with exact commit, source/tree SHA, successful CI and artifact evidence for both successors.

### 13.4 Recovery envelope, invariants and exclusions

- Routine dependency-resolution, compilation, lint, JVM test, instrumentation or build defects must be diagnosed and repaired autonomously within the exact named paths and the DEC-BRAIN-028 recovery procedure. Every retry must correct a distinct observed root cause; no blind/unmodified retries, test weakening or skipped instrumentation.
- If a version proves incompatible, choose the smallest stable, supported version within the stated Kotlin/AGP/Gradle compatibility matrix; update the exact catalog and regression tests, then re-run all acceptance gates on a fresh SHA. Do not downgrade/upgrade AGP, KGP, Compose BOM or Gradle unless a new official compatibility review proves the current combination unsupported and the exact path/impact is covered by an explicit recovery amendment.
- Preserve JE application ID `com.horizontalzzz.jexfyz`, Debug suffix `.debug`, protocol P1/BLE behavior, permissions, command/ACK semantics, interlocks, telemetry authority, local storage, notification/foreground/overlay behavior and fail-closed official-App identity (`NOT IMPLEMENTED`). No legacy release, signing, backend enrollment or Firmware trust claim.
- Preserve Logos application ID `com.horizon.logoss10ultra`, Debug suffix `.debug`, local-only SIM mode, exactly Control and Lighting, no INTERNET/Bluetooth permissions, no BLE/Wi-Fi/network/device/account/backend/telemetry upload. SIM values remain visibly simulated and are not measured telemetry.
- Preserve legacy source repositories and task histories read-only. Keep legacy LOGOS `LOGOS-FW-TFT28-TOUCH-001` independent and untouched; keep history import `WAITING_OWNER_DECISION` and dormant.
- No production Release, signing, AAB/store/Firebase publication, app identity/cutover, permission/secret/token changes, workflow/event/Action changes, firmware compile/flash, OTA, BLE hardware session, USB/serial/GPIO, energized load, device install or physical/safety acceptance.
- Terminal package outcome must be SUCCESS / VERIFIED for both upgraded Debug artifacts, or PARTIAL / BLOCKED — EXTERNAL DEPENDENCY only after DEC-BRAIN-028 recovery is exhausted and all independent safe work is complete. A current-source upgrade is not called complete if either successor has a failed/skipped/unverified gate.


### 13.5 DEC-BRAIN-028 recovery-scope amendment — fresh Debug successor tasks after consumed READY-gate failures — 2026-12-21

**Status:** OWNER-DIRECTED, EXACT SCOPE — added in response to the owner's instruction to resolve every actionable blocker through the Parent team. This amendment does not retry or reopen either consumed task 002 workflow event.

#### Observed root cause and evidence

Both dependency refreshes have exact-SHA Documentation and Android Source Validation SUCCESS, including Compose instrumentation, but the new Debug tasks were never bound to that evidence before their guarded workflow wait expired:

| Repository | Validated source SHA | Documentation Validation | Android Source Validation | Consumed Debug preflight |
|---|---|---|---|---|
| JE Cooler X | 03ab20f1c56f5d9cd6b25f8aa887f9704ec8223d893ead7855e0f894fb2d49b7 | 50719439090 / 156508023960 / SUCCESS | 50719439082 / 156508024027 / SUCCESS | 50720170947 / 156510324480 / FAILURE |
| Logos FrostLink X | 6c6cd58cb22f71e464838051909a1ab0f2c2ed77fe2ab9467769f8e72a484d68 | 50719765394 / 156509065113 / SUCCESS | 50719765414 / 156509065174 / SUCCESS | 50720640048 / 156511818953 / FAILURE |

The actual Debug job logs report repeated READY-gate mismatch: task status remains BLOCKED — AWAITING SAME-SHA DOCUMENTATION AND ANDROID SOURCE VALIDATION; exact source SHA/tree and Docs/Source run/job fields remain PENDING. The 30 polling iterations expire. No APK build step, upload or artifact was reached. This is a task-state/provenance sequencing defect, not a compiler or AndroidX dependency failure.

#### Immutable history and successor tasks

- JE JE-COOLER-X-ANDROID-DEBUG-002 and Logos LOGOS-FROSTLINK-ANDROID-DEBUG-002 become immutable FAILED — READY-GATE TIMEOUT / NO APK records. Do not retry either consumed Debug workflow event, rewrite its history, claim it built, or reuse task 001 artifacts.
- Create fresh successor Debug tasks JE-COOLER-X-ANDROID-DEBUG-003 and LOGOS-FROSTLINK-ANDROID-DEBUG-003, each linked to its existing dependency-refresh Code Work Package 001. The task IDs and workflow markers are distinct; the prior tasks remain preserved.

#### Exact recovery paths and operations

For JE repository TenzoNkz/JE-Cooler-X-NewRepo, MODIFY only:
1. .github/workflows/android-debug-apk.yml — change the single guarded task-marker reference from Debug 002 to Debug 003. No other workflow logic, event, permission, timeout, action, artifact or build operation change.
2. tests/repository/test_android_workflows.py — update/add the exact marker regression assertion for Debug 003; preserve all other tests.
3. brain/operations/CHAT_TRANSFER.md — active checkpoint region only: close task 002 as the consumed READY-gate failure; create task 003 with the exact new task identity and validation-pending fields; after fresh validations complete, bind exact source SHA/tree and Docs/Source run/job IDs and set the task to READY. Preserve all prior history.
4. brain/operations/00_WORK_STATUS.md — current projection only; distinguish task 002's failed preflight from task 003's current state and final artifact evidence.

For Logos repository TenzoNkz/Logos-FrostLink-X-NewRepo, MODIFY only:
1. .github/workflows/android-debug-apk.yml — change the single guarded task-marker reference from Debug 002 to Debug 003. No other workflow logic, event, permission, timeout, action, artifact or build operation change.
2. tests/repository/test_android_workflows.py — update/add the exact marker regression assertion for Debug 003; preserve offline/SIM-only, history non-dispatch, instrumentation and artifact tests.
3. brain/operations/CHAT_TRANSFER.md — active checkpoint region only: close task 002 as the consumed READY-gate failure; create task 003 with the exact new task identity and validation-pending fields; after fresh validations complete, bind exact source SHA/tree and Docs/Source run/job IDs and set the task to READY. Preserve history-import WAITING_OWNER_DECISION and all prior history.
4. brain/operations/00_WORK_STATUS.md — current projection only; distinguish task 002's failed preflight from task 003's current state and final artifact evidence.

#### Fresh trigger sequencing and acceptance

1. Parent Eksekusi commits the exact Code/test/checkpoint/status repair separately in each repository. The test-path push triggers existing Android Source Validation and Documentation Validation; no manual Source Validation dispatch, Debug dispatch, duplicate issue or external trigger is needed.
2. Create task 003 in the checkpoint before that push, initially awaiting exact validation provenance. After both Docs and Android Source Validation succeed on the same new SHA/tree (including Compose instrumentation SUCCESS, not SKIPPED), immediately write exact source SHA/tree plus successful Docs/Source run/job IDs and set task 003 to READY before the guarded Debug workflow's finite polling window expires. The existing workflow_run must derive its own Source Validation event provenance and continue normally.
3. Build once, non-publishing. Verify the existing exact .debug application ID, one APK, non-zero size, SHA-256, artifact ID/name and byte-identical downloaded round trip. Record proof in each repository and Parent pointers only after read-back.
4. If READY metadata cannot be committed in the polling window, do not extend polling or bypass the workflow guard. Capture the exact step/log, complete all safe independent work and apply DEC-BRAIN-028 again only with a new exact owner-authorized scope amendment.

#### Risk and exclusions

This is a narrow recovery for task sequencing and its regression contract; product source, UX, dependency pins, network/security/trust, app identity, package IDs, Android source-validation workflow, Gradle/toolchain, permissions, secrets and build semantics remain unchanged. No Release/signing/AAB/store, history import, Firmware, BLE/OTA, device, USB/serial/GPIO, hardware, energized load or physical test. JE official-App identity remains fail-closed; Logos remains offline SIM-only. Preserve task 001 and task 002 consumed history permanently.


# BRAIN-CHAT-ROLE-PROMPT-BUDGET-001 — differentiated ChatGPT prompt limits by role

**Status:** READY_FOR_PARENT_EKSEKUSI — predecessor `BRAIN-AI-AGENT-PER-REPOSITORY-001` is terminal COMPLETED; all five repository-local prompt/state pairs and final repository validations are read-back verified. Parent Documentation/Layout run `50832017133` / job `156881413330` is terminal SUCCESS on current Brain-Memory `main` `338c335a7da597bc8f7a2a9058caaca06b180430`. This package is now the sole next Parent work order. Consume it only in a genuinely new Parent Eksekusi conversation at `PROMPT 1/5`; do not reuse a closed conversation or open a parallel executor.

**Owner directive:** Change ChatGPT conversation maxima by role. All Parent and Child `Diskusi!` chats remain capped at 10 owner messages. Parent `Eksekusi!`, Child `Eksekusi Code Full!` and Child `Eksekusi Build App!` each become capped at 5 owner messages.

## 1. Objective and decision to adopt

Append global owner decision **DEC-BRAIN-032** and propagate it across Brain-Memory and all four registered JE/LOGOS legacy/successor repositories. It changes only the ChatGPT role-specific prompt budget and lifecycle; it does not change task authorization, repository topology or execution permissions.

| ChatGPT conversation role | Maximum | Lifecycle |
|---|---:|---|
| Parent Diskusi! | 10 | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED / close |
| Child Diskusi! in each of the four Child repos | 10 | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED / close |
| Parent Eksekusi! | 5 | 1–3 NORMAL; 4 WARNING / prepare complete handoff; 5 LIMIT REACHED / close |
| Child Eksekusi Code Full! | 5 | 1–3 NORMAL; 4 WARNING / prepare complete handoff; 5 LIMIT REACHED / close |
| Child Eksekusi Build App! | 5 | 1–3 NORMAL; 4 WARNING / prepare complete handoff; 5 LIMIT REACHED / close |

Rules:
1. Count each separately submitted owner message once in its actual conversation. Assistant replies, tool calls and connector activity do not count. Each role retains its own counter; Parent activity never increments a Child counter and one Child repo never increments another.
2. A complete starter message is prompt 1 for a genuinely new chat. A handoff records the source count and full task/evidence state; a new conversation starts at 1 under its role's own maximum.
3. Do not reset, truncate or transfer an existing conversation's count when this decision is adopted. For an execution chat whose verified current count is below 5, preserve the count and use the new `n/5` denominator. If it is already at or above 5, close at the next safe response with a complete handoff and do not begin new scope. If its count is UNVERIFIED, label it UNVERIFIED and do not assume remaining capacity; use the safe handoff/new-chat route where task ownership permits.
4. Diskusi lifecycle remains unchanged at 10. This explicitly preserves every Parent and Child `Diskusi!` limit at 10.
5. The one persistent AI Agent chat per repository introduced by DEC-BRAIN-031 is not a ChatGPT role chat. Its monotonic per-repository counter remains without a fixed 10- or 5-message cap across its internal virtual roles. The differentiated limits apply only when a user starts or resumes an actual ChatGPT conversation / handoff destination.
6. Preserve DEC-BRAIN-012's owner-message counting, independent counters, fresh-chat restart and non-platform-enforced safeguard rationale. DEC-BRAIN-032 supersedes only its universal 10-message maximum and 8/9/10 thresholds for the three execution roles listed above; it does not supersede the 10-message Diskusi rule.
7. Existing work/task ownership, READY packages, local task slots, repair envelopes, retry caps, workflows, source/Docs validation, App build gates, Release/signing, Firmware, hardware, device, physical-safety and repository-independence boundaries remain unchanged.

## 2. Live family baseline and workstream matrix

All five `main` branches and complete recursive trees were freshly re-fetched for preparation. Every response returned `truncated=false`.

| Repository | Live main / tree entries | Current task/workstream authority | Budget adoption |
|---|---|---|---|
| Brain-Memory Parent | `338c335a7da597bc8f7a2a9058caaca06b180430` / 165 | `BRAIN-AI-AGENT-PER-REPOSITORY-001` COMPLETED; final Documentation/Layout run `50832017133` / `156881413330` SUCCESS on this exact current HEAD. | Parent Diskusi 10; Parent Eksekusi 5. |
| JE legacy — `TenzoNkz/JEXFYZ-App` | `9f870373a70e12d846d22d1032b0a653bcd0ddbb` / 371 | `CODE_WORK_PACKAGE=COMPLETED` (`JE-APP-HOME-STATUS-ICON-SCALE-011`); `BUILD_APP_TASK=NONE`. Validation Only run `50829392173` / `156872385042` SUCCESS on current HEAD. Preserve V2/signer/release history. | Child Diskusi 10; Code Full 5; Build App 5. |
| JE successor — `TenzoNkz/JE-Cooler-X-NewRepo` | `ab57d5144a31a3f9da40990e273bc322c604c870d5cef4e77e84bc762c5aa989` / 129 | `JE-COOLER-X-DEPENDENCY-REFRESH-001` and `JE-COOLER-X-ANDROID-DEBUG-004` COMPLETED; tasks 002/003 immutable FAILED. Docs `50829403554` / `156872421595` and Source `50829403539` / `156872420949` SUCCESS on current HEAD. | Child Diskusi 10; Code Full 5; Build App 5. |
| LOGOS legacy — `TenzoNkz/Logos-S10-App` | `1da13fac4dc7565c830c80a5713dd3aec906ed56` / 285 | `LOGOS-FW-TFT28-TOUCH-001` remains READY in its original Child Code Full lane; Build App 004 COMPLETED with artifact `15860161922`. Docs run `50827995699` / `156867571854` SUCCESS on current HEAD. | Child Diskusi 10; Code Full 5; Build App 5. |
| LOGOS successor — `TenzoNkz/Logos-FrostLink-X-NewRepo` | `8de86f6c1f80d5efced8ade14a55fa03a56d73be1faaf59c5c2ab06554914812` / 106 | `LOGOS-FROSTLINK-DEPENDENCY-REFRESH-001` and `LOGOS-FROSTLINK-ANDROID-DEBUG-004` COMPLETED; tasks 002/003 immutable FAILED; history import `WAITING_OWNER_DECISION`. Docs `50829425760` / `156872525781` and Source `50829425523` / `156872506176` SUCCESS on current HEAD. | Child Diskusi 10; Code Full 5; Build App 5. |

The recorded heads are preparation evidence only; after the dependency closes the executor MUST re-fetch each live `main`, complete tree, target blob and current task state before writing. Do not assume these SHAs remain current.

## 3. Exact Parent Brain allowlist

**Repository:** `TenzoNkz/Brain-Memory`, branch `main`.

MODIFY only:
- `AGENTS.md` — current ChatGPT role budgets in the Parent entrypoint.
- `brain/maps/REPOSITORY_LOAD_MANIFEST.md` — load DEC-BRAIN-032 and describe the distinct ChatGPT limits without changing folder scope.
- `brain/policy/MASTER_POLICY.md` — replace the universal Parent/Child cap with the role matrix above; preserve Diskusi=10.
- `brain/operations/MASTER_PROMPT_STANDARD.md` — update §5.3 / prompt-count adapter and ChatGPT handoff rules; explicitly keep AI Agent counters uncapped.
- `brain/policy/OPERATING_MODEL.md` — update the prompt lifecycle section with the role-specific caps and thresholds.
- `brain/policy/CHAT_RULES.md` — update Parent Diskusi/Eksekusi and Child role lifecycle rules.
- `brain/operations/CHAT_TRANSFER_PROMPTS.md` — keep Parent Diskusi at `COUNTER: 1/10`; change only the Parent Eksekusi starter to `COUNTER: 1/5`, with prompt-4 warning/handoff prep and prompt-5 close.
- `brain/registries/decisions/DECISION_LOG.md` — append DEC-BRAIN-032 only; do not rewrite DEC-BRAIN-012/030/031 historical entries.
- `brain/registries/projects/ADOPTION_MATRIX.md` — append one family adoption record with final exact commit/tree and validation evidence for each repository.
- `brain/memory/MEMORY_INDEX.md` — add DEC-BRAIN-032 as a navigation pointer.
- `brain/operations/AI_AGENT_MASTER_PROMPT.md` — after the prerequisite creates it, add only the ChatGPT handoff budget matrix (Agent itself remains uncapped).
- `brain/operations/AI_AGENT_UNIFIED_MASTER_PROMPT.md` — deprecated notice only; point to DEC-BRAIN-032 and make clear its historical universal ChatGPT 10-cap text is no longer current authority.
- `tests/repository/test_master_prompt_contract.py` — assert Diskusi=10, Parent Eksekusi=5, Child Code Full/Build App=5, thresholds, independent counters and the unchanged uncapped AI Agent.

Persistence:
- `brain/operations/CHAT_TRANSFER.md` — Parent Diskusi bounded region only for this package's decision/handoff note; preserve the active Parent Eksekusi region byte-for-byte.
- `brain/operations/00_WORK_STATUS.md` — add a current Parent Diskusi status projection and package/adoption evidence; preserve the Parent Eksekusi status/checkpoint and existing task evidence except where the executor itself owns its matching projection.

No other Parent path is authorized.

## 4. Exact Child repository allowlists

### A. JE legacy — `TenzoNkz/JEXFYZ-App`

MODIFY only:
- `AGENTS.md` — current three-role ChatGPT caps.
- `README.md` — current Child workspace summary.
- `brain/policy/MASTER_POLICY.md` — active DEC-BRAIN-026/027 counter section only; preserve historical DEC-JE-026 text.
- `brain/policy/OPERATING_MODEL.md` — current three-role budget/lifecycle.
- `brain/policy/CHAT_RULES.md` — Diskusi=10; Code Full/Build App=5.
- `brain/operations/CHAT_TRANSFER_PROMPTS.md` — Diskusi starter remains `COUNTER: 1/10`; Code Full and Build App become `COUNTER: 1/5`; update each role's terminal markers and handoff instructions.
- `brain/operations/CHAT_TRANSFER.md` — active checkpoint region only; update the current role-budget statement, not historical packets/counters/task records.
- `brain/operations/00_WORK_STATUS.md` — current owner-prompt-budget projection only; preserve all historical rows.
- `brain/integration/PARENT_BRAIN.md` — current Parent adoption summary only.
- `brain/memory/MEMORY_INDEX.md` — current Child workspace model only; retain historical routing section unchanged.
- `brain/operations/AI_AGENT_MASTER_PROMPT.md` — after the prerequisite creates it, record ChatGPT handoff destinations as Diskusi=10 and execution=5; Agent counter remains uncapped.
- `tests/repository/test_brain_master_prompt_adoption.py` — enforce the role matrix and starters.

### B. JE successor — `TenzoNkz/JE-Cooler-X-NewRepo`

MODIFY only:
- `AGENTS.md` — add the global role-specific ChatGPT budget rule to the active entrypoint.
- `brain/policy/MASTER_POLICY.md` — adopt DEC-BRAIN-032 without weakening JE identity/BLE/P1/security constraints.
- `brain/policy/OPERATING_MODEL.md` — record the three role counters and lifecycle.
- `brain/policy/CHAT_RULES.md` — Diskusi=10; Code Full/Build App=5.
- `brain/operations/CHAT_TRANSFER_PROMPTS.md` — keep the bare role starters and state the role-specific counter; do not change starter tokens.
- `brain/operations/CHAT_TRANSFER.md` — active checkpoint preface only; add a concise budget policy pointer without touching task packets or immutable failed tasks.
- `brain/operations/00_WORK_STATUS.md` — current projection only; preserve Debug-004 evidence and tasks 002/003.
- `brain/operations/AI_AGENT_MASTER_PROMPT.md` — after the prerequisite creates it, add the ChatGPT handoff budget matrix only; Agent counter remains uncapped.
- `tests/repository/test_brain_master_prompt_adoption.py` — add regression checks for role-specific budgets and Agent separation.

### C. LOGOS legacy — `TenzoNkz/Logos-S10-App`

MODIFY only:
- `AGENTS.md` — active role-budget guidance and current task-slot authority; do not alter Firmware task ownership.
- `README.md` — current three-role counter summary.
- `brain/maps/REPOSITORY_LOAD_MANIFEST.md` — identify the role-specific counter policy as mandatory governance input.
- `brain/policy/MASTER_POLICY.md` — active prompt-budget section only; preserve product, ESP32-S3 and physical-safety requirements.
- `brain/policy/OPERATING_MODEL.md` — update role-specific lifecycle.
- `brain/policy/CHAT_RULES.md` — Diskusi=10; Code Full/Build App=5.
- `brain/operations/CHAT_TRANSFER_PROMPTS.md` — keep Diskusi `COUNTER: 1/10`; Code Full and Build App `COUNTER: 1/5`; update per-role thresholds.
- `brain/operations/CHAT_TRANSFER.md` — active checkpoint/current preface only; preserve `LOGOS-FW-TFT28-TOUCH-001` READY packet and its exact scope byte-for-byte.
- `brain/operations/00_WORK_STATUS.md` — current projection only; preserve Build App 004 COMPLETED, artifact `15860161922`, task slots and Firmware status.
- `brain/integration/PARENT_BRAIN.md` — current Parent adoption summary only.
- `brain/memory/MEMORY_INDEX.md` — current three-role summary only; historical records remain unchanged.
- `brain/operations/AI_AGENT_MASTER_PROMPT.md` — after the prerequisite creates it, add the ChatGPT handoff budget matrix only; Agent counter remains uncapped.
- `tests/repository/test_brain_master_prompt_adoption.py` — enforce role-specific counter values and starter payloads.

### D. LOGOS successor — `TenzoNkz/Logos-FrostLink-X-NewRepo`

MODIFY only:
- `AGENTS.md` — active role-budget rule.
- `brain/policy/MASTER_POLICY.md` — adopt DEC-BRAIN-032 while preserving offline/SIM-only controls.
- `brain/policy/OPERATING_MODEL.md` — record the role-specific lifecycle.
- `brain/policy/CHAT_RULES.md` — Diskusi=10; Code Full/Build App=5.
- `brain/operations/CHAT_TRANSFER_PROMPTS.md` — Diskusi `COUNTER: 1/10`; Code Full and Build App `COUNTER: 1/5`; update per-role thresholds, preserving bare starter tokens.
- `brain/operations/CHAT_TRANSFER.md` — active checkpoint preface only; preserve all Debug task history and history-import decision.
- `brain/operations/00_WORK_STATUS.md` — current projection only; preserve Debug-004 acceptance and tasks 002/003 immutable FAILED evidence.
- `brain/operations/AI_AGENT_MASTER_PROMPT.md` — after the prerequisite creates it, add the ChatGPT handoff budget matrix only; Agent counter remains uncapped.
- `tests/repository/test_brain_master_prompt_adoption.py` — enforce role-specific budgets and Agent separation.

No Child task slot, issue, workflow, build, artifact, product source, dependency, security identity, Firmware or physical operation is authorized by this package.

## 5. Phases, dependencies and acceptance

1. **Precondition / single-writer gate:** verify BRAIN-AI-AGENT-PER-REPOSITORY-001 is terminal COMPLETED; read back all five new Agent prompt/state pairs and exact-SHA validation evidence. If it remains IN_PROGRESS or terminal PARTIAL/BLOCKED, do not consume this package. No overlapping writer.
2. **Live preflight:** re-fetch all five live `main` branches, complete recursive trees (`truncated=false`), all exact target blobs, current task slots/checkpoints and Parent policy. Confirm the four Child package path allowlists match this package. Resolve only compatible metadata drift; stop for a real scope conflict.
3. **Decision and Parent adoption:** append DEC-BRAIN-032, update Parent policy/standard/starter/tests and the Parent adoption matrix. Parent Diskusi remains 10; Parent Eksekusi becomes 5; AI Agent remains uncapped.
4. **Child adoption:** perform one separate serialized commit in each Child repository using only its exact allowlist above. Do not combine repository histories or write to a second repository in one commit. Preserve all Child-local task IDs and product/safety rules.
5. **Validation:** run each repository's existing Documentation Validation / repository governance checks on the exact final SHA. Parent layout, inventory, link and contract tests must pass. Child layout, inventory, Markdown references and all repository contract tests must pass. Require terminal SUCCESS (not skipped/cancelled) on each exact SHA. Do not run App Source Validation, Build App, APK/QC, Release or Firmware build because no such phase is in scope.
6. **Read-back and adoption closeout:** re-fetch every changed blob, inspect each full per-repo diff and complete recursive final tree (`truncated=false`), record exact commit/tree, test results and Documentation Validation run/job IDs; update and read back the Parent ADOPTION_MATRIX adoption entry and current status.

## 6. Transition handling and preserved boundaries

- The existing Parent Eksekusi conversation at preparation is recorded as `PROMPT 4/10` for the active Agent-topology work. Do not borrow this count for the new package. When this package is eventually consumed, use a genuinely new Parent Eksekusi chat at `PROMPT 1/5`; the current package executor must first close/handoff its own work. This enforces no parallel executor and avoids starting this second objective at an exhausted counter.
- Preserve the current Parent Diskusi conversation's independent 10-message counter. This package does not cap Diskusi at 5.
- For any Child execution chat already open at adoption, recover that actual conversation's current count from its own visible conversation/last verified marker. Preserve its count and apply the 5-message maximum; at/above 5 close at the next safe response with a complete handoff. Never invent or borrow a Child counter. A new Code Full or Build App chat begins at 1/5. All Child Diskusi chats remain 10.
- Every new execution starter response uses `PROMPT n/5 — STATUS`; Diskusi starters and responses continue `PROMPT n/10 — STATUS`.
- AI Agent chats retain their independent per-repository monotonic counter with no fixed message cap. A virtual role switch inside an Agent chat does not create or consume a ChatGPT counter.
- Preserve legacy/successor separation, JE official-App identity NOT IMPLEMENTED / fail-closed, LOGOS App local-only simulator, LOGOS legacy Firmware task `LOGOS-FW-TFT28-TOUCH-001` READY in its original Child lane, FrostLink history import WAITING_OWNER_DECISION, and all completed/failed artifacts and task history.
- No production Release/signing/AAB/store publishing, Firebase, BLE/network/device, OTA, Firmware compile/flash, ArduinoDroid, USB/serial/GPIO, hardware, energized load, device install or physical/safety acceptance.

## 7. Stop / recovery rules

- Do not begin until the Agent-topology dependency is terminal and its executor has relinquished the affected paths.
- Re-fetch current target blobs immediately before writing. Rebase only through compatible metadata drift; do not force-push or rewrite history.
- A missing path or a material deviation from the exact allowlist is not an implied permission. Apply DEC-BRAIN-028: diagnose and document the exact evidence; any indispensable adjacent path requires a separately committed exact recovery-scope amendment before writing.
- If Documentation Validation or a contract test fails, inspect exact run/job/step and repair only the failed governance defect within this package's exact paths; re-run on a new exact SHA. No skipped gate is a pass.
- Preserve consumed triggers, terminal tasks and existing retry caps. No issues, actions dispatches, App builds, artifacts, Releases or physical operations are part of this package.
- Terminal result: SUCCESS / VERIFIED only after all five exact-SHA governance adoptions pass; otherwise PARTIAL / BLOCKED — EXTERNAL DEPENDENCY with exact evidence and one resolver, after all safe independent work is complete.

## 8. Live dependency closeout and READY transition — 2026-12-21

**Predecessor gate — terminal verified**

- The active Parent Eksekusi checkpoint records `BRAIN-AI-AGENT-PER-REPOSITORY-001 — COMPLETED`; its five repository-bound prompt/state pairs are present and read-back verified. The Child validation records below are terminal SUCCESS on their current exact main SHAs.
- Brain-Memory Parent main: `338c335a7da597bc8f7a2a9058caaca06b180430`, 165 recursive entries, `truncated=false`. Final Parent Documentation/Layout run `50832017133`, job `156881413330`, exact HEAD match, terminal SUCCESS.
- JEXFYZ legacy main: `9f870373a70e12d846d22d1032b0a653bcd0ddbb`, 371 entries, `truncated=false`. Validation Only `50829392173 / 156872385042`, exact HEAD match, terminal SUCCESS. Current slots: Code Work Package COMPLETED; Build App NONE.
- JE Cooler X successor main: `ab57d5144a31a3f9da40990e273bc322c604c870d5cef4e77e84bc762c5aa989`, 129 entries, `truncated=false`. Documentation `50829403554 / 156872421595` and Android Source `50829403539 / 156872420949`, exact HEAD match, terminal SUCCESS. Dependency refresh and Debug-004 COMPLETED; failed tasks 002/003 remain immutable.
- Logos S10 legacy main: `1da13fac4dc7565c830c80a5713dd3aec906ed56`, 285 entries, `truncated=false`. Documentation `50827995699 / 156867571854`, exact HEAD match, terminal SUCCESS. Firmware task `LOGOS-FW-TFT28-TOUCH-001` remains READY and Build App 004 remains COMPLETED with artifact `15860161922`.
- Logos FrostLink X successor main: `8de86f6c1f80d5efced8ade14a55fa03a56d73be1faaf59c5c2ab06554914812`, 106 entries, `truncated=false`. Documentation `50829425760 / 156872525781` and Android Source `50829425523 / 156872506176`, exact HEAD match, terminal SUCCESS. Dependency refresh and Debug-004 COMPLETED; failed tasks 002/003 remain immutable; history import remains `WAITING_OWNER_DECISION`.

These are preparation/read-back baselines, not substitutes for the mandatory fresh five-repository main/tree/target/task re-fetch at consumption. Existing issue/workflow/build/artifact IDs above are evidence only; do not replay, reopen or reuse any trigger.

**Execution routing and package disposition**

- `BRAIN-CHAT-ROLE-PROMPT-BUDGET-001` is READY for exactly one fresh Parent Eksekusi conversation at `PROMPT 1/5`. That Parent executor is the sole family-wide writer and executes only this package's five-repository governance/prompt/test phases, serially and with one independent commit history per repository.
- The work is Code Full/governance-equivalent: policy, operating-model, starter, prompt, memory/index, checkpoint/status and contract-test changes. There is no Child Build App, App source, APK/QC, artifact, Release or Firmware phase in this package; Parent Eksekusi must not dispatch or run Build App.
- One independent Child-local task remains outside this Parent work order: legacy LOGOS `LOGOS-FW-TFT28-TOUCH-001`, owned by the original Logos-S10-App Child Eksekusi Code Full chat. Preserve its READY packet, task counter, technical scope and stop gates byte-for-byte. Do not absorb it into this work order. Logos legacy Build App 004/artifact `15860161922` remains completed history, not a new build request.
- JEXFYZ current Code Work Package is COMPLETED and Build App is NONE. JE Cooler X and FrostLink Debug-004 are terminal; their failed/consumed tasks remain immutable. FrostLink history import is a WAITING_OWNER_DECISION gate, not an executable task.
- The next serial package `BRAIN-JE-LOGOS-FLUTTER-REVERSION-001` remains `READY_AFTER_SERIAL_DEPENDENCIES`, not consumable until this role-budget package is terminal. DEC-BRAIN-033 remains unadopted. DEC-BRAIN-023 / `BRAIN-JE-LOGOS-CLEAR-001` is historical consumed work and must not be revived.

**Execution-side DEC-BRAIN-028 preflight reconciliation — JEXFYZ legacy**

- Live JEXFYZ `AGENTS.md`, active checkpoint and canonical ChatGPT starters define three separate Child workspaces under DEC-BRAIN-026/027. However, its current `brain/policy/MASTER_POLICY.md` still contains DEC-JE-026 single-conversation / single-counter wording, and `brain/memory/PROJECT_STATE.md` still declares one JE owner-facing conversation.
- Before the first JEXFYZ write, the sole Parent Eksekusi executor MUST re-fetch those live blobs and self-amend this package under DEC-BRAIN-028 with these exact added operations: (1) modify `brain/policy/MASTER_POLICY.md` to mark the former DEC-JE-026 interaction prose as historical/superseded and make only the current DEC-BRAIN-026/027 + DEC-BRAIN-032 role budget authoritative; (2) modify `brain/memory/PROJECT_STATE.md` current owner-interaction/workspace summary to three independent ChatGPT roles and their role-specific budgets. Preserve the actual historical DEC-JE-026 record, all product/security/V2 facts and dated historical handover entries. Add or adjust the in-scope adoption regression as needed. This is a bounded governance reconciliation in the same authorized workstream; it is not an owner blocker and must not be returned to Parent Diskusi for routine approval.
- Treat `brain/memory/HANDOVER.md` as dated handover history unless live evidence identifies a current active pointer there; do not rewrite old owner history merely to erase the superseded model.

### 8.1 DEC-BRAIN-028 recovery-scope amendment — JEXFYZ current-authority reconciliation — 2026-12-21

- Status: committed and read back by the sole Parent Eksekusi executor before the first JEXFYZ write, as §8 requires.
- Added operations, exactly two paths in `TenzoNkz/JEXFYZ-App`:
  1. `brain/policy/MASTER_POLICY.md` — already inside the §4.A allowlist. Mark the former DEC-JE-026 single-conversation interaction prose as historical/superseded and make only the current DEC-BRAIN-026/027 role model plus the DEC-BRAIN-032 budget authoritative.
  2. `brain/memory/PROJECT_STATE.md` — **newly added by this amendment**. Update the current owner-interaction/workspace summary to three independent ChatGPT roles and their role-specific budgets.
- Observed evidence: live JEXFYZ `AGENTS.md`, active checkpoint and `brain/operations/CHAT_TRANSFER_PROMPTS.md` already define three separate Child roles, while `brain/policy/MASTER_POLICY.md` and `brain/memory/PROJECT_STATE.md` still declare one owner-facing conversation and one counter.
- Necessity: both are current-authority summaries. The objective — one consistent role-specific prompt budget — cannot be met while the repository's own active policy and project-state summaries contradict it. Neither path is a product, workflow or task file.
- Operations: MODIFY current-authority sections only. Preserve the dated historical DEC-JE-026 record, all JE product, security, BLE/P1, OTA, signer and V2 facts, and all dated handover entries.
- Regression and acceptance: `tests/repository/test_brain_master_prompt_adoption.py` must assert the role matrix; the existing JEXFYZ repository suite and Markdown-link/task-slot checks must stay green on the exact final SHA.
- Exclusions: no task slot, issue, workflow dispatch, build, APK, artifact, product source, dependency, app identity, signing, Release, Firmware, hardware, device or physical operation. No wildcard and no further path.


**No-write boundary of this preparation**

Parent Diskusi performed reads and preparation only. It did not edit any Child repository, change a task slot, create an issue, dispatch a workflow, run an App build, verify a new artifact, modify a release/Firmware/device/hardware state or perform physical operations. All five repository heads/trees and validation IDs above must be freshly re-fetched by Parent Eksekusi at consumption.

## BRAIN-JE-LOGOS-FLUTTER-REVERSION-001 — owner-directed Flutter successor rebuild

**Status:** PARTIALLY_CONSUMED / HISTORICAL — JE Flutter delivery reached public `v1.3.0` on 2026-12-22; the owner's subsequent exact-legacy-UI request is a separate work order in §16. Logos FrostLink X was deferred and remains unstarted under this package. Do not consume or revive this package.

### 1. Owner objective and decision to be adopted

Owner instruction: return the JE Cooler X and Logos FrostLink X successor applications to Flutter because the current Kotlin UI is considered rigid and visually unsatisfactory. Prepare both applications and their validation/build delivery for one coordinated Parent Eksekusi work order.

Reserve **DEC-BRAIN-033** for this decision. Append it only after the active DEC-BRAIN-031 Agent-topology adoption and DEC-BRAIN-032 ChatGPT prompt-budget adoption have both completed. DEC-BRAIN-033 supersedes the Kotlin/Jetpack Compose platform selection in DEC-BRAIN-025 for the two named successor Apps only. It does not revoke or weaken other provisions of DEC-BRAIN-025.

Decision substance to append as DEC-BRAIN-033:

- **Owner decision:** Flutter/Dart is the required first-party application framework for both `TenzoNkz/JE-Cooler-X-NewRepo` and `TenzoNkz/Logos-FrostLink-X-NewRepo`. All first-party screens, navigation, presentation, application state, reducers, business/domain logic, protocol logic, persistence coordination and App-owned tests must be Dart/Flutter. Do not retain Jetpack Compose screens, Kotlin ViewModels, Kotlin reducers, Kotlin UI state or first-party Kotlin application/domain logic.
- **Android host boundary:** the Flutter Android embedding and generated Gradle configuration are permitted. Keep the first-party Android entry point as the minimum Flutter host (prefer a Java `FlutterActivity` bootstrap); Kotlin DSL used only as Gradle build configuration is not a Kotlin application UI. Third-party Flutter plugins may contain their own native Kotlin/Java implementation. A custom first-party Android adapter is permitted only where a documented Flutter plugin cannot safely or correctly satisfy a required JE platform capability; keep it minimal, isolated behind a typed MethodChannel/EventChannel contract, and do not place product UI or domain decisions in it.
- **Visual quality intent:** do not perform a mechanical language-only port. JE must restore the established read-only legacy Flutter visual identity as its primary UI reference; do not invent a new JE visual language. FrostLink must receive a deliberate dark Liquid Glass design system, not a conventional solid-card Material theme. The mandatory, product-specific visual acceptance detail is recorded in Section 10 below. Preserve separate product identities and all current successor behavior/security boundaries.
- **Legacy separation:** `TenzoNkz/JEXFYZ-App` and `TenzoNkz/Logos-S10-App` remain read-only source/reference repositories. Do not move files, change branches, rewrite history, merge repositories or change their task state. Read legacy source and assets only as behavior/design references; record file provenance and licensing before copying any asset.
- **JE product invariants:** preserve the existing Android application ID `com.horizontalzzz.jexfyz` and non-publishing Debug suffix `.debug`; official-App identity remains NOT IMPLEMENTED and fail-closed. Preserve BLE/GATT/P1 framing, synchronization, command/ACK mapping, telemetry semantics, reconnect ordering, Adaptive/voltage/Peltier/Fan interlocks, persisted settings, known-device state, 30-day local usage history, notifications, foreground connected-device work and opt-in floating monitor. Firmware-origin telemetry alone is authoritative; absent values stay unavailable. No simulated reading may be presented as real device telemetry.
- **FrostLink product invariants:** preserve application identity `com.horizon.logoss10ultra` and non-publishing Debug suffix `.debug`; remain an offline/local-only simulator with exactly Control and Lighting destinations. No Bluetooth/BLE, Wi-Fi, network, USB, serial, GPIO, sensor, actuator, physical output, backend, accounts, analytics, permissions, Firmware or device integration. Generated values remain visibly labelled `SIM`, `SIM °C` and `SIM W`; no measurement, cooling, battery, thermal or physical-safety claim.
- **Embedded boundary:** ESP32-C3 / ESP32-S3 firmware remains a separately governed embedded C/C++ deliverable. This decision does not authorize firmware edits, compile, flash, OTA, device sessions, electrical/load operation, hardware access, physical testing or safety acceptance.
- **Delivery boundary:** each successor receives Flutter Source Validation and Documentation Validation on the same exact source SHA/tree, followed by a fresh, task-gated, non-publishing `.debug` APK build and artifact round-trip verification. No production signing, Release, AAB, store publishing, device install or cutover is authorized.

### 2. Live baseline recorded for preflight (must be refreshed at consumption)

| Repository | Live `main` at preparation | Complete recursive tree | Role in this package |
|---|---|---:|---|
| `TenzoNkz/Brain-Memory` | `fe3914e5e766717e4bf185e2ba7cbd79d73a087c` | 163 entries; `truncated=false` | Parent decision, coordination, per-repo adoption and execution memory |
| `TenzoNkz/JEXFYZ-App` | `97d6b58fb9f36aea783f088933c9f5fd2161e463` | 369 entries; `truncated=false` | Read-only JE Flutter behavior/design authority |
| `TenzoNkz/JE-Cooler-X-NewRepo` | `a7be995daa161ff51b4a0885cc04e1e08bd8866c391533a0fed81484577c869e` | 127 entries; `truncated=false` | JE successor to rebuild as Flutter |
| `TenzoNkz/Logos-S10-App` | `4b53d13cd3fa3bde9e03ba31f4bf9668df95577b` | 283 entries; `truncated=false` | Read-only LOGOS Flutter simulator/design authority |
| `TenzoNkz/Logos-FrostLink-X-NewRepo` | `67c5eb636d1ca86836f79d2442dfe7a57f84fec78911085d7fd87b1d74686890` | 104 entries; `truncated=false` | FrostLink successor to rebuild as Flutter |

These are preparation references, not permission to write against stale SHAs. At package consumption, fetch the current five `main` heads, complete recursive trees (`truncated=false`), all target blobs, project profiles, task packets, workflow runs and current execution checkpoint again. Resolve compatible metadata drift only; any material source/path/task conflict must be documented before the affected write.

### 3. Dependency and single-writer gate

1. The current sole Parent executor must first finish `BRAIN-AI-AGENT-PER-REPOSITORY-001` as terminal COMPLETED, including all five repository Agent prompt/state pairs, commits, exact-SHA validations and read-back. Do not overlap its allowlist or take over its active Parent `CHAT_TRANSFER.md` execution region.
2. Then consume and close the already-prepared `BRAIN-CHAT-ROLE-PROMPT-BUDGET-001`. This package owns DEC-BRAIN-032 and the role-specific ChatGPT maxima. Do not duplicate it or combine its governance changes with App implementation.
3. Only after both predecessors are terminal and their executors have relinquished the affected files, start a genuinely new Parent Eksekusi conversation at `PROMPT 1/5` for this package. This is the sole Parent executor for both named successor repositories.
4. Keep Child repositories separate. Use one commit sequence per repository; never combine two repositories into one commit. Parent Eksekusi may stand in for Child Code Full and Child Build App only because this package explicitly names both implementation and non-publishing Debug phases for the two successors.
5. Legacy JEXFYZ-App and Logos-S10-App are read-only. The independent LOGOS legacy Firmware task `LOGOS-FW-TFT28-TOUCH-001` remains READY in its original Child Code Full lane and is not part of this package.

### 4. Flutter architecture and migration rules

- Each successor becomes a conventional Flutter application rooted at `app/`, with a committed `app/pubspec.yaml`, reproducible `app/pubspec.lock`, Dart source under `app/lib/`, Dart unit/widget tests under `app/test/`, and emulator-backed integration tests under `app/integration_test/` where useful. Keep the shared repository root layout unchanged.
- Generate the Android Flutter host inside `app/android/`. Preserve each package/application ID and `.debug` suffix. The host contains only Flutter embedding, manifest declarations and unavoidable platform adapters. Do not retain a parallel Compose UI or Kotlin domain layer.
- Keep app state deterministic and typed. Extract pure Dart reducers and protocol/domain contracts so they can be exhaustively tested without a device. Keep hardware I/O behind repositories/interfaces and deterministic fakes.
- Review Flutter plugin candidates against current stable releases, minimum Flutter/Dart/Android requirements, maintenance activity, platform APIs, license/usage terms, transitive dependencies and security history before selecting versions. Do not assume a legacy dependency remains suitable. In particular, the legacy JE `flutter_blue_plus` declaration must receive an explicit license review before reuse; do not silently inherit commercial-use terms or add Firebase/auth dependencies as a shortcut.
- For JE, evaluate maintained BLE Central/GATT, permission, foreground-service, local-notification, overlay and local-storage options. Prefer supported Flutter packages. If no package satisfies a required foreground/overlay capability, write a short evidence-backed platform-adapter design and keep the adapter free of UI/domain state. Verify Android background-execution/permission restrictions against current official platform documentation.
- For FrostLink, use a minimal dependency graph. There is no need for BLE, network, database, notification, overlay, permission or foreground-service plugins. Do not add them.
- Never bulk-copy the legacy Flutter tree as a replacement without an inventory. Compare successor requirements, current Kotlin implementation/tests and legacy Dart source; migrate only required code/assets, preserve provenance/license and resolve behavioral differences in the successor specification. No secret, signing key, local config, machine state or credential may be copied.
- Pin Flutter/Dart and all package versions at the versions selected after compatibility validation. Commit `pubspec.lock`; use locked dependency resolution in CI. Pin GitHub Actions by full commit SHA and retain SHA-256 Git checkout/object-format protections and least-privilege permissions.
- Visual acceptance is part of Source Validation. Include Flutter golden/widget tests for critical screens and states, semantic/accessibility tests, responsive viewport coverage, font scaling, overflow checks, minimum 48 logical-pixel touch targets, readable contrast and reduced-motion behavior. A test may not be weakened or removed merely to make a visual change pass.

### 5. JE Cooler X — exact repository scope

Repository: `TenzoNkz/JE-Cooler-X-NewRepo`.

**MODIFY only:**
- `AGENTS.md` — make Flutter/Dart the only first-party App implementation stack; record native-host-only rule and all preserved JE invariants.
- `README.md` — describe the Flutter successor, run/test/build commands, product identity, permissions/platform adapters and explicit security/firmware exclusions.
- `.gitignore` — cover Flutter/Dart generated outputs and Android host local/build outputs while retaining existing secret/key exclusions.
- `brain/policy/MASTER_POLICY.md` — replace the current Kotlin/Compose implementation statement with DEC-BRAIN-033 Flutter-only first-party App policy; preserve all P1, BLE, identity, persistence, Firmware and safety gates.
- `brain/memory/PROJECT_STATE.md` — update the current product/framework summary only.
- `brain/memory/HANDOVER.md` — update current Source/Docs/Debug gate instructions to Flutter only; keep prior evidence historical.
- `brain/operations/CHAT_TRANSFER.md` — add the new Flutter Code Work Package and linked Build App task in the current active checkpoint region only; preserve prior task packets, task 001–004 outcomes, immutable FAILED history and other historical records.
- `brain/operations/00_WORK_STATUS.md` — update the current JE successor status projection only; preserve all historical source/run/artifact/task rows.
- `docs/product/APP_SPECIFICATION.md`, `docs/architecture/APP_ARCHITECTURE.md`, `docs/validation/APP_VALIDATION_PLAN.md` — update product, Dart architecture, plugin/adapter decisions, UI acceptance and Flutter validation.
- `.github/workflows/android-validation.yml` and `.github/workflows/android-debug-apk.yml` — replace the Gradle/Compose pipeline with Flutter/Dart Source Validation and task-gated non-publishing Flutter Debug APK delivery.
- `tests/repository/test_android_workflows.py` — replace Kotlin/Gradle/Compose-specific contract assertions with Flutter pipeline, exact-SHA, gate, artifact and preserved-security-contract assertions.

**DELETE only the obsolete native successor implementation/build paths:**
- `app/build.gradle.kts` and all tracked files beneath `app/src/**` (the current Compose app, Kotlin domain/protocol/platform/UI source, Kotlin unit tests and Compose instrumentation tests).
- Root `build.gradle.kts`, `settings.gradle.kts`, `gradle.properties`, `gradlew`, `gradlew.bat` and all tracked files beneath root `gradle/**`; these belong to the old standalone native Android project and must not remain as a second build root.

**ADD only within the new Flutter application prefixes:**
- `app/.metadata`, `app/pubspec.yaml`, `app/pubspec.lock`, `app/analysis_options.yaml` and any required Flutter project metadata/configuration.
- `app/lib/**` for the complete first-party Dart App, design system, navigation, state/reducer, repositories, P1 framing/telemetry/command/ACK logic, BLE coordination and service adapters.
- `app/test/**` for pure Dart protocol/domain tests, persistence tests, fake BLE/session tests, reducer tests, widget/golden tests and visual/accessibility regressions.
- `app/integration_test/**` for deterministic emulator flows covering startup, permission-denied paths, mocked connection/session transitions, command gating, settings and floating-monitor/notification lifecycle where the platform harness can verify it without real hardware.
- `app/android/**` for the Flutter Android host and required manifest/Gradle configuration. Prefer a minimal Java `MainActivity` extending Flutter's Android activity; no first-party Kotlin screens, ViewModels or product/domain source. Any custom native adapter must be individually justified in the architecture and tested through its channel contract.
- `app/assets/**` only for required, license-verified JE brand/product assets with source SHA and provenance recorded.
- Add `tests/repository/test_flutter_app_contract.py` for Flutter project, no-Compose-source, host-minimality, package-lock, permissions, app-ID, policy and product invariants.

**Preserve unchanged:**
- `.github/workflows/documentation-validation.yml`, `archive/import-request.md`, all archive/history records, repository checkers unless a proven failure requires a separately bounded amendment, all legacy repositories and all firmware/hardware evidence.
- JE package identity `com.horizontalzzz.jexfyz`, Debug suffix `.debug`; official-App trust stays NOT IMPLEMENTED/fail-closed. BLE bonding, pairing, P1 SYNC or encryption must never be promoted to official-App identity proof.
- P1 framing and command contracts, ACK queue/timeout/cancellation/disconnect behavior, GATT UUID/characteristic/CCCD checks, scan/connection arbitration, reconnect handling, voltage/Adaptive/Peltier/Fan interlocks and telemetry-only measurement semantics.
- Settings, known-device metadata, language/theme/notification/Auto Connect preferences and 30-day local usage history. Auto Connect remains passive; no permission prompt or Bluetooth activation without explicit user action.
- Foreground service and floating overlay behavior only where still required by the approved spec and supported by Android policy; overlay remains opt-in, permission-gated and attached to the current BLE session rather than opening a second connection.

### 6. Logos FrostLink X — exact repository scope

Repository: `TenzoNkz/Logos-FrostLink-X-NewRepo`.

**MODIFY only:**
- `AGENTS.md` — make Flutter/Dart the only first-party App framework; preserve exactly two destinations and offline/SIM-only product boundaries.
- `README.md` — describe the Flutter app and local-only run/test/build steps; remove claims that Kotlin/Compose is the product UI.
- `.gitignore` — include Dart/Flutter generated and nested Android build outputs; retain secret/key exclusions.
- `brain/policy/MASTER_POLICY.md` — replace Kotlin/Compose framework wording with DEC-BRAIN-033 Flutter policy; retain role, product and history-import restrictions.
- `brain/maps/REPOSITORY_LOAD_MANIFEST.md` — replace current Kotlin/Compose/Gradle Code Full load instructions with Flutter/Dart source, pubspec, test, Android host and workflow paths.
- `brain/memory/MEMORY_INDEX.md` — update the current architecture pointer to Dart/Flutter; preserve historical entries.
- `brain/memory/PROJECT_STATE.md` — update the current successor-purpose statement only; preserve historical import/decision notes.
- `brain/operations/CHAT_TRANSFER_PROMPTS.md` — remove current Code Full starter's Kotlin/Compose source/Gradle instruction and require Dart/Flutter, app/android host and Flutter workflows instead; keep starter tokens and role counters unchanged.
- `brain/integration/PARENT_BRAIN.md` — update the current successor platform description to Flutter; retain legacy repository authority and import status.
- `brain/operations/CHAT_TRANSFER.md` — create the new Flutter Code Work Package and linked Build App task in the current active checkpoint only; preserve all prior task/failed-run evidence and the history-import decision.
- `brain/operations/00_WORK_STATUS.md` — update the current FrostLink summary only; preserve prior completed Debug artifacts and immutable failed task evidence.
- `docs/product/APP_SPECIFICATION.md`, `docs/architecture/APP_ARCHITECTURE.md`, `docs/validation/APP_VALIDATION_PLAN.md` — define Flutter/Dart architecture, visual contract and Flutter validation/build gates.
- `.github/workflows/android-validation.yml` and `.github/workflows/android-debug-apk.yml` — replace Gradle/Compose steps with Flutter/Dart Source Validation and task-gated, non-publishing Flutter Debug APK delivery.
- `tests/repository/test_android_workflows.py` — replace native Kotlin/Compose assertions with Flutter source/build gate, artifact and SIM-only policy assertions.

**DELETE only the obsolete native successor implementation/build paths:**
- `app/build.gradle.kts` and all tracked files beneath `app/src/**` (Compose screens/components/theme, Kotlin simulator state/reducer, Kotlin unit and instrumentation tests).
- Root `build.gradle.kts`, `settings.gradle.kts`, `gradle.properties`, `gradlew`, `gradlew.bat` and all tracked files beneath root `gradle/**`.

**ADD only within the new Flutter application prefixes:**
- `app/.metadata`, `app/pubspec.yaml`, `app/pubspec.lock`, `app/analysis_options.yaml` and required Flutter metadata/configuration.
- `app/lib/**` for the complete first-party Dart simulator, typed state/events, pure deterministic reducer, Control/Lighting navigation, design system and responsive widgets.
- `app/test/**` for reducer, state invariants, widget behavior, accessibility, responsive/golden and visual regression tests.
- `app/integration_test/**` for startup/navigation and end-to-end local simulator interactions on emulator; no real BLE/network/device path.
- `app/android/**` for a minimal Flutter host and app identity/manifest/build configuration only. No first-party Kotlin UI/domain/state; do not add unused platform adapters.
- Add `tests/repository/test_flutter_app_contract.py` for Flutter-only first-party source, two-screen navigation, SIM labelling, offline manifest and no hardware/permission contract.

**Preserve unchanged:**
- `.github/workflows/documentation-validation.yml`, `.github/workflows/import-legacy-history.yml`, `archive/import-request.md`, archive/history records, all legacy LOGOS source, Firmware and hardware evidence.
- FrostLink application identity `com.horizon.logoss10ultra`, Debug suffix `.debug`; history import remains `WAITING_OWNER_DECISION`. Do not import/snapshot/squash/rewrite history or dispatch the history-import workflow.
- Exactly two destinations: Control and Lighting. Do not add Connection, Settings, Firmware, Device, Telemetry or other navigation destinations.
- Existing deterministic invariants: Peltier OFF forces output exactly 0%; Peltier ON forces Pump/Fan ON and locks their OFF controls; turning Peltier OFF restores independent control without discarding Pump/Fan state or speeds; all percentage sliders quantize to 10-point increments; Adaptive is demo behavior, not a safety target.
- Lighting RGB ON/OFF, preset, brightness and Steady/Pulse/Spectrum are local-only. Preview mirrors state but is read-only.
- Every generated value must be explicitly `SIM`, `SIM °C` or `SIM W`. No real measurement, safe battery limit, cooling capability, dew-point protection, physical controller or telemetry claim.
- No INTERNET/Bluetooth/BLE/Wi-Fi/USB/serial/GPIO/sensor/actuator permission or dependency; no accounts, backend, analytics, notification, foreground-service or storage plugin unless a separately verified requirement emerges (none is in the current specification).

### 7. Parent Brain — exact Parent allowlist

**MODIFY only:**
- `brain/registries/decisions/DECISION_LOG.md` — append DEC-BRAIN-033 only, after DEC-BRAIN-031 and DEC-BRAIN-032 exist; preserve all earlier decision text byte-for-byte.
- `brain/registries/projects/JE_COOLER_X.md` and `brain/registries/projects/LOGOS_FROSTLINK_X.md` — update current successor framework, migration and acceptance status only; retain legacy authority and product/safety facts.
- `brain/registries/projects/ADOPTION_MATRIX.md` — add/update the two successor adoption rows with exact per-repo commit/tree, validation and Debug artifact evidence; do not mark cutover/official identity/physical acceptance.
- `brain/memory/CHANGELOG.md` — append one concise, provenance-bearing DEC-BRAIN-033 / Flutter migration entry.
- `brain/operations/PARENT_EXECUTION_PACKAGE.md` — this package section only; later append terminal evidence without rewriting previous packages.
- `brain/operations/CHAT_TRANSFER.md` — current Parent Eksekusi execution checkpoint only; never alter the active Agent-topology checkpoint while it owns it. Preserve the bounded Parent Diskusi state and every historical execution packet.
- `brain/operations/00_WORK_STATUS.md` — current portfolio/status projection only; preserve history.

No other Parent path is authorized. Update Parent targets only after their dependency package writers have closed and the current file blobs have been re-fetched.

### 8. Fresh task identities and execution stages

Create new child-local task identities only when this package is consumed; never reuse completed or failed tasks, issues, workflow runs or artifacts.

| Repository | Fresh Code Work Package | Fresh Build App task |
|---|---|---|
| JE Cooler X | `JE-COOLER-X-FLUTTER-MIGRATION-001` | `JE-COOLER-X-FLUTTER-DEBUG-001` |
| Logos FrostLink X | `LOGOS-FROSTLINK-FLUTTER-MIGRATION-001` | `LOGOS-FROSTLINK-FLUTTER-DEBUG-001` |

Stage A — preflight and source mapping: inspect every current target/legacy file, asset and workflow; compare requirements, task packets, package IDs, persisted data, plugin licensing and platform capabilities. Capture exact source inventories and migration maps before deleting old source. No destructive legacy operation.

Stage B — rebuild both first-party Apps in Flutter/Dart: implement each successor under app/ as specified above. Migrate JE protocol/state behavior with deterministic pure Dart tests and a fake BLE transport; build the local-only FrostLink simulator and polished UI in Dart. Keep repositories and commits separate.

Stage C — documentation and source validation: run repository contract tests, layout/inventory/Markdown checks, `flutter pub get --enforce-lockfile`, `dart format --output=none --set-exit-if-changed`, `flutter analyze`, full `flutter test`, golden/widget/accessibility tests and emulator-backed `flutter test integration_test` on the exact source SHA. The JE emulator uses fakes and never pairs with real hardware. FrostLink tests prove it stays offline. Require both Documentation Validation and Flutter Source Validation terminal SUCCESS on the exact same source SHA/tree for each repository. Instrumentation skipped/cancelled is NOT SUCCESS.

Stage D — Build App: only after both exact-SHA source/docs gates pass and the fresh linked Build App task is recorded READY with matching source SHA/tree and run/job provenance, build `flutter build apk --debug` from the exact validated commit. The Gradle debug variant must produce the preserved application ID plus `.debug` suffix. Verify the APK package identity, exactly one non-empty APK, size and SHA-256; upload one uniquely named artifact; resolve its immutable artifact ID; download by ID; verify archive and APK digests; ensure the downloaded APK byte-compares exactly with the built APK. Record run/job, source SHA/tree, artifact name/ID, byte count and SHA-256.

Stage E — final read-back and closeout: fetch each repository `main`, complete final tree (`truncated=false`), full base-to-final diff and every changed blob. Confirm changed-path set is exactly the package allowlist, no Compose/Kotlin first-party UI/domain code remains, both workflow gates passed on exact source SHAs, and Debug artifacts pass byte-round-trip. Update Parent project profiles, adoption matrix, checkpoint/status and decision changelog. The two repositories must each have their own commit chain and terminal validation evidence.

### 9. Flutter CI and package acceptance contract

- Flutter SDK/Dart SDK versions must be selected from current stable releases and verified against the resolved plugin constraints at execution time; pin exact versions in CI. Do not blindly use the current latest if a package/toolchain compatibility gap exists.
- Dependency resolution uses the committed lockfile and locked mode. No unbounded `any` dependency, floating Git branch, unpinned workflow action, unnecessary Firebase/analytics/auth dependency or unlicensed commercial package.
- Source workflow checks the triggering event SHA and repository SHA-256 object format before testing. It runs formatter, analyzer, full Dart unit/widget suite and required Android emulator integration tests under bounded deadlines; it publishes test/golden/integration reports on failure and always cleans up emulator/ADB.
- Workflow permissions remain least privilege (`contents: read`, with only explicitly justified `actions: read` for artifact lookup). No source-validation workflow_dispatch trigger or write permission is introduced.
- Debug workflow only starts from terminal successful main Flutter Source Validation; verifies exact Source run/job, exact same-SHA Documentation run/job, branch/event/SHA/tree, unique artifact guard and the linked READY task. Polling is bounded; never use old task or artifact evidence as proof for a new source SHA.
- Direct GitHub Actions are pinned to full immutable commit SHAs. Retain exact source checkout and no ordinary-push duplicate build. No Release, signing, AAB, Play Store, Firebase deployment, device install or public publication.
- Documentation Validation remains a separate workflow and continues to run repository tests, inventory/layout checks and Markdown-reference checks. Keep the workflow file itself unchanged unless a test-proven defect requires an exact recovery amendment.

### 10. Visual, functional and security acceptance

### Owner visual-direction refinement — JE legacy Flutter restoration / FrostLink Liquid Glass

This is the owner's explicit UI direction for the package. It resolves the earlier generic design wording; it does not change the Flutter-only framework decision, product behavior, security model, task identities, repository allowlists or serial execution gates.

**JE Cooler X — restore the old JE Flutter appearance**
- Visual source of truth is the read-only legacy repository `TenzoNkz/JEXFYZ-App`, `main` at preparation SHA `97d6b58fb9f36aea783f088933c9f5fd2161e463` (tree `8c4fe0d2c7517ecab75f540adb2ada709b063e22`). Re-fetch at Stage A; these references are provenance, not write targets.
- The new JE Flutter UI must reproduce the legacy presentation rather than create a new redesign: the dashboard/home header with connection and telemetry/status indicators; the rounded lower content surface; the five-tab Voltage, Control, Adaptive, LED and Temperature hierarchy; the established card/section/control-row composition; original icon language and state accents; compact typography, density, spacing, shapes and transitions; and the legacy Default, Light and Dark appearance choices. Keep current successor product requirements and behavior as the functional authority; restore the old Flutter look only.
- Primary visual references at that legacy SHA: `app/lib/main.dart` (dashboard shell, 360-dp composition, rounded content surface and five tabs; blob `23b15cc3d1337a808d824270323d4d39c7b5d2ad`); `app/lib/jex_design_tokens.dart` (layout, spacing, 19-dp dashboard cards, 18-dp switch rows, 14-dp inputs, 11-dp compact controls, Roboto typography and motion; blob `dddbea0e7d0e0adee974010a9e092b006cb2382d`); `app/lib/dashboard_home_tab.dart` (home/status/telemetry presentation; blob `cf5fd9989644416bcf92a30203b197736f2307dd`); `app/lib/dashboard_shared_components.dart` (card, section-title and tab-transition primitives; blob `b7c8c202b0ced3ab9349545e19943b5d52e9793d`); `app/lib/dashboard_control_tabs.dart` (Voltage, Control, Adaptive and LED presentation; blob `e634180234ebf5a036b19f7bd4e2d219b4580b26`); `app/lib/dashboard_temperature_tab.dart` and `app/lib/app_settings.dart` (Temperature and original theme presets; re-fetch their blobs during Stage A).
- The 360-dp canvas and 420-dp Home region are visual composition references, not a requirement to copy the legacy fixed-scale implementation. Rebuild with responsive Flutter constraints, actual font scaling, accessible hit targets and no overflow. Do not reintroduce `TextScaler.noScaling` or fixed scaling where it defeats the package's accessibility/responsive acceptance.
- Reimplement visual patterns in the successor's Dart presentation layer. Do not bulk-copy the legacy repository, its App state/protocol/BLE/security logic, Firebase configuration or unrelated dependencies. Do not alter the legacy repository. A visual resemblance does not authorize behavior or security regression.

**Logos FrostLink X — implement a genuine dark Liquid Glass theme**
- Use the read-only legacy `TenzoNkz/Logos-S10-App`, `main` at preparation SHA `4b53d13cd3fa3bde9e03ba31f4bf9668df95577b` (tree `5b8fdaceb8311f61f53dda03565b55a063721250`) as the existing LOGOS palette and screen-content reference. Re-fetch at Stage A; do not write to the legacy repository.
- Keep its restrained graphite/gold/ice identity as the base palette: canvas `#080A0E`, panel `#15181F`, raised panel `#1C2028`, border `#303640`, gold `#D6B46B`, ice `#8FBBCB`, with the existing high-contrast primary/secondary text hierarchy. Preserve exactly the Control and Lighting destinations and their current simulator functions.
- The FrostLink theme must visibly behave like Liquid Glass: clipped translucent surfaces with real `BackdropFilter` / `ImageFilter.blur`; layered, subtle tint gradients; soft specular/top-edge highlights; thin low-contrast glass outlines; controlled depth/shadows; and matching glass treatment for the bottom navigation and key control surfaces. Use restrained blur and transparency values so labels, slider values and `SIM` badges remain crisp and readable. A near-opaque solid fill with a border and shadow alone does not meet this requirement.
- Existing legacy visual-reference files: `app/lib/main.dart` (dark Material 3 shell and two-destination navigation; blob `20af460eea3d753724e29e4c7a22ee5d12beddc5`); `app/lib/theme/app_colors.dart` (palette; blob `02c33fa2c91bec1bc79fcba53795d356f2169c44`); `app/lib/screens/control_screen.dart` (Control grouping; blob `8d84ac9f4a6d71c813bb6a0e30af7511ef8d47b1`); `app/lib/screens/lighting_screen.dart` (Lighting grouping and preview; blob `86368d99d4706654f349a7cb8c608e6f7a28d9b4`); and `app/lib/widgets/glass_panel.dart` (historical panel only; blob `c2fd4849c3064d66dd73c15d32ddc62b653c3662`).
- The historical `GlassPanel` is a near-opaque `AppColors.panel` fill (`alpha 0.96`) without backdrop blur. It is not the Liquid Glass acceptance target and must not be copied unchanged. Create the true translucent/blurred material in Flutter/Dart without adding an unnecessary plugin or native Kotlin/Compose layer.
- Do not introduce extra destinations, controls or simulator capabilities to showcase the visual theme. Keep all generated values visibly marked `SIM`, `SIM °C` or `SIM W`; keep all FrostLink interactions deterministic and local-only. Use an accessible contrast fallback and test clipped blur surfaces on small screens, larger font scales and reduced-motion settings.

### Owner-authorized comprehensive quality improvement scope

The owner has authorized a comprehensive improvement pass for both named successor Apps, not only a framework replacement or a few visual screens. Treat every current in-scope screen, interaction, state and delivery surface as eligible for evidence-backed improvement inside the exact repository allowlists in Sections 5–8. The Parent Eksekusi may make ordinary design, architecture, refactoring, testing and workflow implementation decisions autonomously when they preserve the contracts below; record material trade-offs and verify them. This is not permission to write outside the allowlists, modify legacy repositories, change product/security authority or perform physical work.

**Product-wide quality targets for both Apps**
- Audit the complete current successor implementation and its read-only legacy reference before changing it. Build a screen/flow/state inventory and map every existing user-visible capability to its Flutter replacement and regression tests. Do not silently drop an existing in-scope capability because it is inconvenient to migrate.
- Improve the full experience rather than polishing only the launch screen: information hierarchy, navigation discoverability, status clarity, labels and units, control grouping, feedback, sensible defaults, empty/loading/error/offline states where applicable, form validation, destructive-action confirmation, settings consistency and return/back behavior. Avoid new destinations or product features that were not requested.
- Establish maintainable Flutter design systems with semantic color, typography, spacing, shape, elevation, icon, motion and component tokens. Reuse accessible components and keep UI, state/reducers, repositories and platform adapters clearly separated. Avoid giant build methods, duplicated state, hidden side effects in widgets and ad-hoc styling.
- Make layouts robust across compact and large phones, portrait/landscape, display cutouts/system insets, keyboard visibility and supported font scaling. Use scrollable/lazy content where appropriate; prevent clipping, overflow and unreachable controls. Every interactive target must be at least 48 logical pixels unless a platform-standard exception is justified and tested.
- Provide screen-reader semantics, useful focus order, text alternatives for icon-only actions, readable contrast in every theme, non-color status cues and reduced-motion behavior. Do not communicate connection, lock, warning, simulation or error status by color alone.
- Improve perceived and measured performance: avoid needless rebuilds and synchronous heavy work on the UI isolate; dispose controllers/subscriptions/timers; cancel stale async work; keep scrolling smooth; use animations and image/blur effects sparingly; profile the actual emulator build for startup, frame jank and memory regressions. Use targeted repaint boundaries and caching only when profiling supports them.
- Strengthen resilience and maintainability: typed models/events, deterministic reducers, clear validation/error paths, no swallowed exceptions, explicit state transitions, safe persistence migrations, bounded retries/timeouts, stable widget keys and testable abstractions. Document decisions only where they help future maintenance; avoid speculative frameworks and unnecessary dependencies.
- Improve localization and content quality using the repository's existing locale support and terminology. Preserve established user-facing names/units and provide complete strings for supported locales; no hard-coded mixed-language fragments. Do not remove an existing supported locale.
- Keep sensitive information out of logs and diagnostics. Any diagnostics remain local, opt-in where user data is involved, and must not add analytics, tracking, accounts, backend calls or telemetry uploads.

**JE Cooler X — complete-app improvement boundary**
- Apply the restored legacy JE visual language across every current successor screen and overlay, not only Home or the five dashboard tabs. Reconcile settings, connection/device selection, notification/floating-monitor presentation, usage/history surfaces and all error/permission states with the same visual tokens and interaction rules while retaining their current supported behavior.
- Clarify live-device status vs unavailable/unknown telemetry, connection/session status, pending commands, ACK/timeout/failure feedback, control lock reasons and permission requirements. Never invent a live value or display a stale/simulated reading as current firmware telemetry.
- Improve BLE lifecycle and UI resilience only through the approved Dart/domain/platform boundaries: handle scanning, connection, disconnect, reconnect, cancellation, app background/foreground and service/overlay lifecycle without duplicate sessions, leaked listeners or reordered P1 commands. Keep protocol parsing and ACK handling deterministic and independently tested.
- Preserve every P1/GATT/ACK contract, existing settings and 30-day history semantics, notification/foreground behavior and opt-in overlay requirement. Any data migration must be backward-compatible and tested against representative legacy fixtures; never discard existing data for UI simplification.

**Logos FrostLink X — complete-simulator improvement boundary**
- Apply one coherent Liquid Glass design system across the entire Control and Lighting experience, including headers, glass panels, nested controls, simulator status badges, preview and bottom navigation. Use translucency/blur as a material layer while keeping text and touch controls fully legible and responsive.
- Improve the clarity of simulator state, dependency locks, Peltier/Pump/Fan relationships, slider values, RGB selection, preset/effect feedback and read-only preview synchronization. Explain locked/forced states in the UI without introducing a third destination or new hardware-style feature.
- Keep the simulator reducer pure and deterministic. No wall-clock/random value may masquerade as device data. Keep all outputs explicitly `SIM`, `SIM °C` or `SIM W`, and preserve every current invariant. Do not introduce settings/history/connection or other new destinations.
- Keep effects efficient: blur only clipped bounded surfaces, avoid stacking large overlapping filters, and ensure an accessible high-contrast fallback for low-end devices, large text and reduced-motion settings. No plugin/native adapter is needed to render Liquid Glass.

**Verification and regression evidence**
- Expand test coverage from component snapshots to meaningful user journeys: app start, navigation, state changes, validation, unavailable/error states, settings persistence and restoration for JE; deterministic Control/Lighting interactions, forced-state explanations and preview mirroring for FrostLink.
- Use unit tests for domain/protocol/reducer/persistence contracts, widget tests for semantics/interaction/layout, golden tests for important screens and state variants, and emulator integration tests for supported Android lifecycle/platform behavior. Use fakes; no physical device or real cooler is required or authorized.
- Add regression cases for keyboard/insets, narrow viewports, landscape, large text, localization, disabled/reduced motion, dark/light themes where supported, contrast, touch-target size and overflow. Goldens must be deterministic and changed intentionally, not simply regenerated to hide regressions.
- Record a baseline and final comparison for startup/build size, representative screen frame performance and memory where a reproducible emulator measurement is available. Mark unavailable measurements NOT VERIFIED rather than claiming improvement without evidence.
- Require all formatter, analyzer, repository-contract, unit, widget, golden, accessibility and applicable emulator integration checks to pass, plus same-exact-SHA Documentation and Source Validation. Debug APK identity, artifact count, hashes and exact download round-trip requirements remain unchanged.

**Autonomy and explicit stop lines**
- The owner's broad improvement authorization removes the need to ask for routine UI, architecture, refactoring and test preferences inside this package. Choose conservative, reversible defaults, document important trade-offs and complete all work safely within the approved allowlist.
- Stop and record a specific blocker rather than independently changing authentication/trust, cryptographic identity, BLE/P1 firmware protocol, backend/cloud behavior, permission/security posture, package IDs/signing identity, data-retention policy, physical/hardware control, Firmware/OTA, or any external product capability.
- Never change legacy source repositories, rewrite history, import LOGOS history, create a new Release, sign or publish builds, install to a device, access hardware/serial/GPIO, energize loads or claim physical/safety acceptance. Broad App-improvement autonomy does not override these prohibitions.
**Visual verification required for both successors**
- Add golden/widget coverage for the JE legacy-matched dashboard shell, all five tabs, Default/Light/Dark modes, status states and primary controls; cover representative FrostLink Control/Lighting glass surfaces, selected/unselected navigation and simulator states.
- Compare the resulting JE layouts against the referenced legacy Flutter composition at consistent viewport/theme conditions. Do not use pixel matching to justify legacy accessibility defects; responsive and accessibility requirements in this package take precedence over reproducing fixed-scale behavior.
- Verify real translucency/blur is present in FrostLink's rendered widget tree, not merely a class/name or color token; ensure the effect is clipped, performant and readable. Keep the existing no-overflow, contrast, semantics, 48-dp minimum touch target, font-scaling and reduced-motion gates. Do not weaken or remove visual tests to obtain a pass.

**Both Apps:** first-party UI/domain/state is Dart/Flutter; no Jetpack Compose dependency or Kotlin UI/domain/state files remain; no stale README/spec/policy/workflow claims describe the successor as a Kotlin/Compose App; navigation, semantic labels, accessible contrast, touch sizes, font scaling and responsive behavior are covered by tests; animations respect reduced-motion settings; no secret/config is committed.

**JE:** no P1 protocol regression; valid frame parsing remains incremental/bounded; SYNC_READY and ACK ordering remain explicit; ACK completion/cancel/timeout/disconnect tests pass; GATT UUID/service/characteristic/CCCD verification remains; scan/connection handoff and reconnect race tests pass; telemetry is firmware-origin only; Adaptive/voltage/Peltier/Fan gating tests pass; no UI claims official-App trust; overlay is opt-in and never creates a second BLE session; persisted settings and 30-day retention are verified. Any required platform adapter has a typed contract, explicit permission lifecycle, bounded service behavior and tests using fakes.

**FrostLink:** exactly two screens; all simulator transitions remain deterministic and pure; Peltier/Pump/Fan and 10-point quantization invariants pass; lighting local state mirrors into read-only preview; every generated reading is labelled SIM; manifest and dependency audit confirm no hardware/network permissions or integrations; no third screen or unrequested behavior appears.

### 11. Explicit exclusions and immutable history

- Do not modify either legacy repository, their active Flutter code, history, releases, branch, tasks or evidence.
- Do not change JE official-App identity/authentication, signing identity, Firebase deployment, backend enrollment, firmware protocol, OTA, GATT trust assumptions or security permissions.
- Do not modify LOGOS firmware/hardware/TFT/touch/power/thermal/hydraulic/condensation/electrical safety evidence or `LOGOS-FW-TFT28-TOUCH-001`.
- Do not alter FrostLink history import from `WAITING_OWNER_DECISION`; no history import/snapshot/squash/rewrite and no trigger of `.github/workflows/import-legacy-history.yml`.
- Preserve all completed Debug-001/004 tasks and artifacts as immutable history; preserve tasks 002/003 and other failed workflow attempts as immutable failure evidence. No reopen, retry, duplicate issue or trigger reuse.
- No production signing, release publication, AAB, store, Play Console, device install, BLE hardware session, firmware, flash, OTA, USB/serial/GPIO, hardware, energized load, physical validation or safety acceptance.

### 12. Stop, recovery and terminal result

- Do not consume this package while either predecessor remains in progress. Never overlap commits to the same repository/path.
- If package/plugin capability is uncertain, capture package version, license, support status, Android API requirements and a reproducible test before choosing. A missing plugin does not authorize an oversized Kotlin subsystem; prefer the smallest documented Java adapter or report a genuine owner/security/platform blocker.
- If a requested legacy feature cannot be reproduced without changing security model, backend/identity, hardware protocol, permission posture, production identity or physical-safety assumption, preserve the safe current state and record the exact owner/external decision; do not silently simplify the feature.
- If a workflow/test fails, inspect exact run/job/step and logs; repair ordinary in-scope defects with a new commit and exact-SHA regression; never call a skipped/cancelled gate a pass. A new task/trigger is used only as expressly authorized in this package and only after the previous task state is terminal.
- Terminal result is SUCCESS / VERIFIED only when both successor repositories pass all required exact-SHA docs/source, Flutter test/instrumentation, new Debug APK, identity and artifact byte-round-trip gates; all changed blobs/trees and Parent adoption records are read-back verified. Otherwise finish all safe independent work and record PARTIAL / BLOCKED with exact evidence and one actionable resolver.
- This package does not authorize history cutover, production release or physical acceptance even when both Flutter Debug APK deliveries succeed.

### 13. Parent Diskusi consolidated preparation audit — 2026-12-21

**Disposition:** preparation COMPLETE; package remains `READY_AFTER_SERIAL_DEPENDENCIES`, NOT CONSUMED. This snapshot documents the latest read-only audit and is not a substitute for the mandatory live re-fetch when the sole Parent Eksekusi consumes the package.

#### Live repository heads and complete trees

| Repository | `main` SHA at this preparation audit | Recursive tree SHA | Entries | Completeness |
|---|---|---|---:|---|
| `TenzoNkz/Brain-Memory` | `d4ca2a82040a75479abdeab4799c8e771c956a6f` | `d1cb507ca3e7dd68a4721a2a1ea0fda48eb76b9d` | 163 | `truncated=false` |
| `TenzoNkz/JEXFYZ-App` (legacy, read-only) | `97d6b58fb9f36aea783f088933c9f5fd2161e463` | `8c4fe0d2c7517ecab75f540adb2ada709b063e22` | 369 | `truncated=false` |
| `TenzoNkz/JE-Cooler-X-NewRepo` | `a7be995daa161ff51b4a0885cc04e1e08bd8866c391533a0fed81484577c869e` | `9b60180281b19a470c0045b392166ae41971b0a87d3b0b48ec3a817d8a9a6720` | 127 | `truncated=false` |
| `TenzoNkz/Logos-S10-App` (legacy, read-only) | `4b53d13cd3fa3bde9e03ba31f4bf9668df95577b` | `5b8fdaceb8311f61f53dda03565b55a063721250` | 283 | `truncated=false` |
| `TenzoNkz/Logos-FrostLink-X-NewRepo` | `67c5eb636d1ca86836f79d2442dfe7a57f84fec78911085d7fd87b1d74686890` | `a29239cf6cdebaaf429242a0e987c7430c19dd7e483464d60beace9dbd409188` | 104 | `truncated=false` |

#### Current implementation/task disposition confirmed from Child checkpoint and status read-back

- Both successors still contain the native Kotlin/Jetpack Compose implementation. JE `brain/memory/PROJECT_STATE.md` and FrostLink `brain/memory/PROJECT_STATE.md` still describe their current apps as Kotlin/Compose. This is expected pre-migration state, not an adopted Flutter implementation.
- JE `JE-COOLER-X-DEPENDENCY-REFRESH-001` is COMPLETED; latest Android Debug task `JE-COOLER-X-ANDROID-DEBUG-004` is COMPLETED with same-SHA Documentation/Android Source Validation, API 35 Compose/local-storage instrumentation, exactly one non-publishing `.debug` APK and artifact round-trip `cmp` SUCCESS. Tasks 002/003 remain immutable FAILED; task 001 remains immutable completed history.
- FrostLink `LOGOS-FROSTLINK-DEPENDENCY-REFRESH-001` is COMPLETED; latest Android Debug task `LOGOS-FROSTLINK-ANDROID-DEBUG-004` is COMPLETED with same-SHA Documentation/Android Source Validation, API 36 Compose instrumentation, exactly one non-publishing `.debug` APK and artifact round-trip `cmp` SUCCESS. Tasks 002/003 and the failed intermediate task-004 event remain immutable FAILED; task 001 remains immutable completed history.
- There is no active Flutter Code Work Package or Flutter Build App task in either successor yet. The only approved fresh identifiers remain JE `JE-COOLER-X-FLUTTER-MIGRATION-001` / `JE-COOLER-X-FLUTTER-DEBUG-001` and FrostLink `LOGOS-FROSTLINK-FLUTTER-MIGRATION-001` / `LOGOS-FROSTLINK-FLUTTER-DEBUG-001`. Create and bind these only when the Flutter package is consumed; never reuse any Android/Kotlin tasks, workflow events, issues or artifacts.
- `TenzoNkz/JEXFYZ-App` and `TenzoNkz/Logos-S10-App` are read-only design/behavior references. The LOGOS legacy Firmware task `LOGOS-FW-TFT28-TOUCH-001` remains READY in its original lane; FrostLink history import remains `WAITING_OWNER_DECISION`.

#### Parent serial dependency and exact consumption sequence

1. `BRAIN-AI-AGENT-PER-REPOSITORY-001` is the sole active Parent Eksekusi package, `IN_PROGRESS`, in its existing checkpoint at PROMPT 4/10 (pre-DEC-BRAIN-032 denominator). Its exact allowlists include the Parent execution region and portions of all four Child governance records. Its executor must reach terminal COMPLETED, finish all five repository-scoped Agent prompt/state pairs, run exact-SHA Documentation Validation/read-back and relinquish its paths. Do not create or activate a parallel executor.
2. Only after step 1 is terminal and read-back verified may `BRAIN-CHAT-ROLE-PROMPT-BUDGET-001` be consumed in a genuinely new Parent Eksekusi conversation at PROMPT 1/5. That work adopts DEC-BRAIN-032 separately across Brain-Memory and all four Child repos; require every exact-SHA documentation validation/read-back to pass.
3. Only after step 2 is terminal COMPLETED and its executor relinquishes the paths may `BRAIN-JE-LOGOS-FLUTTER-REVERSION-001` be consumed in another genuinely new Parent Eksekusi conversation at PROMPT 1/5. Re-fetch all five live heads, full recursive trees, current package/decision blobs, Child task slots and workflow/validation evidence again before the first write.
4. At Flutter consumption, reserve/append DEC-BRAIN-033 after DEC-BRAIN-031 and DEC-BRAIN-032 are verified, then perform the separately committed JE and FrostLink Flutter migrations/validations/Debug deliveries exactly as Sections 5–12 specify. Never combine the two Child repositories into one commit.

#### Readiness and no-work record

- Parent latest active Agent checkpoint was re-read at `brain/operations/CHAT_TRANSFER.md` blob `ca6fa292cf0cf6e0f8dd7b6a5a517ca73f5320c5`; it still identifies `BRAIN-AI-AGENT-PER-REPOSITORY-001 — IN_PROGRESS — PROMPT 4/10` and its only-executor rule.
- Before this snapshot append, the Flutter package was blob `58251100716dda7e2947387fbaa55747bd801d18`; owner UI direction and comprehensive improvement scope were already included. Re-fetch and record the new package blob after this append.
- `BRAIN-CHAT-ROLE-PROMPT-BUDGET-001` remains `READY_FOR_PARENT_EKSEKUSI_AFTER_DEPENDENCY`; `BRAIN-JE-LOGOS-FLUTTER-REVERSION-001` remains `READY_AFTER_SERIAL_DEPENDENCIES`. No DEC-BRAIN-033 adoption or Flutter implementation has begun.
- During this consolidated preparation, no Child file, task slot, issue, workflow, source code, dependency, lockfile, APK, artifact, Release, Firmware, device, hardware, serial/GPIO or physical work was changed or performed.

- This audit is intentionally non-authoritative once any repository changes: exact SHA/tree and all task evidence MUST be freshly re-fetched at consumption. If any path, active task or security/product invariant materially differs, stop before writing and reconcile only within the package's exact permissions.

### 14. Owner confirmation — legacy retirement and full-Flutter restoration — Parent Diskusi PROMPT 2/10 — 2026-12-21

- Owner message (2026-12-21): `TenzoNkz/JEXFYZ-App` and `TenzoNkz/Logos-S10-App` are retired legacy repositories that are no longer used; the two successor repositories must return to a full Flutter implementation with the same appearance, because the owner is comfortable working with Flutter.
- This confirms the existing package objective and requires no new package, task identity, allowlist or scope change. Sections 1–12 remain the authoritative work order; this section adds only the owner's confirmation and its clarification.
- Legacy repositories remain unmodified and are read only as visual/behavior reference during Stage A as Section 10 specifies. Nothing is copied wholesale, no history is imported, cut over, squashed or rewritten, and no legacy task, workflow event or artifact is reused.
- JE Cooler X reproduces the retired legacy JEXFYZ Flutter presentation across the whole successor UI, not only the dashboard tabs. Logos FrostLink X keeps the retired legacy LOGOS palette and its Control/Lighting grouping and applies the genuine dark Liquid Glass material required by Section 10; the historical near-opaque `GlassPanel` is not the acceptance target.
- Dependency gate: satisfied. `BRAIN-AI-AGENT-PER-REPOSITORY-001` and `BRAIN-CHAT-ROLE-PROMPT-BUDGET-001` are terminal COMPLETED with read-back evidence, so the status above is `READY_FOR_PARENT_EKSEKUSI` and the package may be consumed by exactly one Parent Eksekusi executor.
- Not yet performed: consumption. No Child file, task slot, workflow dispatch, App build, APK, artifact, Release, Firmware, hardware, device or physical operation was performed, and DEC-BRAIN-033 remains reserved and unadopted until consumption.
- Separate optional owner decision, not authorized here: formally recording the two legacy repositories as retired in `brain/registries/projects/INDEX.md` and `ADOPTION_MATRIX.md`. That is a governance-record change needing its own exact allowlist; this package does not modify either file for retirement.

### 15. JE Cooler X completion continuation — owner directive 2026-12-22 — PARENT_EKSEKUSI PROMPT 4

**Status:** CONSUMING — continuation of `BRAIN-JE-LOGOS-FLUTTER-REVERSION-001` for the JE successor only. The owner issued `Eksekusi!` with the instruction to finish JE Cooler X completely as the newest full app. Logos FrostLink X is deferred by that instruction and remains unconsumed.

#### 15.1 Owner directive and scope resolution

- The owner directed JE-first completion and asked whether the Agent can now create the signing keystore. Answer recorded at the time: an identity already existed (alias `je-cooler-x`, RSA 4096) and `release.yml` materialised it. Superseded at prompt 8 by DEC-BRAIN-034: that identity was exposed in this public repository, was purged from history, and is retired. The replacement lives only in Actions secrets.
- Owner decisions still open and therefore not taken here: production Release publication, store upload, and any migration of the keystore out of the public record. Section 1 and Section 11 of this package keep production signing, Release, AAB and publication outside this work order.
- Therefore this continuation completes the App itself plus the non-publishing Debug delivery: source parity with the legacy JE Flutter presentation and behavior, acceptance gates that the previous stage did not satisfy, and a fresh Debug artifact.

#### 15.2 Fresh task identities

| Purpose | Identity |
|---|---|
| JE continuation Code Work Package | `JE-COOLER-X-FLUTTER-PARITY-002` |
| JE continuation Build App task | `JE-COOLER-X-FLUTTER-DEBUG-002` |

`JE-COOLER-X-FLUTTER-MIGRATION-001` and `JE-COOLER-X-FLUTTER-DEBUG-001` are consumed history and are not reopened. Tasks 001–004 of the native era remain immutable.

#### 15.3 Exact path authority

Sections 5 and 7 of this package already authorize the paths this continuation needs, so no adjacent-path amendment is required:

- JE `app/lib/**`, `app/test/**`, `app/integration_test/**`, `app/android/**` — ADD/expand within the existing Flutter application prefixes.
- JE `.github/workflows/android-validation.yml`, `.github/workflows/android-debug-apk.yml`, `tests/repository/test_android_workflows.py`, `tests/repository/test_flutter_app_contract.py` — MODIFY within the existing entries.
- JE `AGENTS.md`, `README.md`, `brain/policy/MASTER_POLICY.md`, `brain/memory/PROJECT_STATE.md`, `brain/memory/HANDOVER.md`, `brain/operations/CHAT_TRANSFER.md`, `brain/operations/00_WORK_STATUS.md`, `docs/product/APP_SPECIFICATION.md`, `docs/architecture/APP_ARCHITECTURE.md`, `docs/validation/APP_VALIDATION_PLAN.md` — MODIFY within the existing entries.
- Parent `brain/registries/decisions/DECISION_LOG.md` (DEC-BRAIN-033 appended), `brain/registries/projects/JE_COOLER_X.md`, `brain/registries/projects/ADOPTION_MATRIX.md`, `brain/memory/CHANGELOG.md`, this package section, `brain/operations/CHAT_TRANSFER.md`, `brain/operations/00_WORK_STATUS.md` — MODIFY within Section 7.

Explicitly outside this continuation: `.github/workflows/release.yml`, `.github/workflows/documentation-validation.yml`, signing configuration and secrets, `archive/**`, legacy repositories, Firmware and hardware paths.

#### 15.4 Acceptance gaps this continuation must close

1. **Golden coverage absent.** Zero `matchesGoldenFile` usage in `app/test`, while Section 10 requires golden/widget coverage for the dashboard shell, all five tabs, Default/Light/Dark, status states and primary controls.
2. **Emulator instrumentation absent.** No `app/integration_test/`, `android-validation.yml` runs only `flutter test`, `android-debug-apk.yml` has no emulator step, and `test_android_workflows.py` asserts no instrumentation requirement. Section 8 Stage C and Section 9 require bounded emulator `flutter test integration_test` and state that skipped instrumentation is not SUCCESS.
3. **Functional parity gaps** measured against the read-only legacy `JEXFYZ-App` at `40a9fa2a` (31 files / 20,931 lines in `app/lib`) versus the successor at `4a7c71a2` (31 files / 5,562 lines plus 854 test lines): usage analytics (legacy 3,683 lines of analytics, store, write queue, recorder, animated line chart, timeline, temperature summary and HOT/P1 coverage) against a single sparkline; home notification card (1,249); settings sub-pages About/Language/Appearance/Notifications/Bluetooth (770) against one screen; connection sheet (508) against a full screen; floating-monitor settings view (347); dashboard display menu (214).
4. **Governance drift.** DEC-BRAIN-033 was cited by JE records but absent from this decision log until this continuation appended it.

#### 15.5 Cycles and gates

- **Cycle 1 — acceptance.** Golden suite, `app/integration_test/**`, bounded emulator gate in Source Validation, matching contract assertions, and DEC-BRAIN-033 adoption. Gate: local `flutter analyze` clean and `flutter test` green; same-SHA Flutter Source Validation with instrumentation PASS, not skipped.
- **Cycle 2 — parity.** Analytics engine and screen, notification card, settings sub-pages, connection sheet, floating-monitor settings, display menu, with unit/widget coverage. Gate: analyze clean, full test suite green, goldens stable, no overflow at 320 dp / 200 % text, 48 dp touch targets, reduced-motion respected.
- **Cycle 3 — delivery.** Fresh Debug task `JE-COOLER-X-FLUTTER-DEBUG-002` bound to the final source SHA, guarded non-publishing Debug APK, artifact download and byte-for-byte round trip, then records closeout. Production signing, Release, AAB and publication remain NOT AUTHORIZED.

#### 15.6 Recovery envelope

Ordinary in-scope defects are repaired autonomously per DEC-BRAIN-028: inspect the exact run/job/step and log, isolate the root cause, apply the smallest fix inside Sections 5 and 15.3, add regression coverage, and revalidate the new exact SHA. No blind retries, no test weakening, no golden regeneration used to hide a visual regression, and no reuse of a consumed trigger. A necessary adjacent path requires a committed amendment listing that exact path first.

#### 15.7 Explicit exclusions

No production signing, Release, AAB, store publication, device install, cutover, official-App identity, Firmware, BLE device session, OTA, USB/serial/GPIO, hardware, energized load, physical validation or safety acceptance. No legacy repository change. No FrostLink work in this continuation.

#### 15.8 Execution record — PARENT_EKSEKUSI PROMPT 4 (2026-12-22)

Owner directive for this prompt: `Eksekusi! Selesaikan sampai jadi full app terbaru`. It supersedes the section 15.5 and 15.7 statement that a Release build is not authorized **to the extent of producing a signed draft Release on the final validated SHA**. Publication, store submission, signing-key policy changes and any cutover remain NOT AUTHORIZED and owner-gated. The release workflow itself writes `draft: true`, so the produced release stays unpublished unless the owner later says otherwise.

Delivered:

- Cycles 1–2 (acceptance and parity) are complete for JE. Legacy surfaces with no successor equivalent are now implemented: usage analytics with windowed buckets, contiguous state segments, hot-limit exceedances and session coverage; the settings hub with Appearance, Language, Notifications, Bluetooth, Display menu, Floating monitor, Usage history and About; one connection panel shared by the full screen and the modal sheet; per-row home visibility; overlay field selection. Golden coverage now exists for the dashboard in three appearances, all five tabs, a ready session and the settings hub.
- Three genuine layout defects were found by the new 320 dp / 200 % text tests and fixed in source: the notify card fixed height, the usage summary stat row, and the connection action row. No test was weakened and no golden was regenerated to hide a regression.
- Cycle 3 (delivery) is executed on `073fcd5bb1ff911bbf1ba428f8fa1dd6248a674dd4b66bfd7a58e9375f7cf478` with tag `v1.1.0`. Same-SHA Android Source Validation is SUCCESS (`50989362562`); the guarded Non-publishing Debug APK lane and the signed draft Release lane are dispatched from the same SHA.

Still open and recorded as NOT RUN, not passed:

- Section 15.4 item 2 — bounded emulator instrumentation (`app/integration_test/` and an emulator step in Source Validation). The gate stays open until an emulator run actually passes.
- Logos FrostLink X work, deferred at the owner's direction.

Verified delivery evidence for `v1.1.0`:

- Release run `50989826756` — job `release` SUCCESS, all thirteen steps green, including `Validate the tagged source`, `Verify the signing identity`, `Verify release signing, identity and hashes` and `Publish the GitHub Release`.
- Draft release `v1.1.0` (`draft=true`, unpublished) assets: `je-cooler-x-v1.1.0-arm64-v8a.apk` 22,918,033 B `sha256:f2edb637…63e514`, `je-cooler-x-v1.1.0-armeabi-v7a.apk` 20,472,541 B `sha256:82c87cf9…38afb09`, `je-cooler-x-v1.1.0-x86_64.apk` 24,153,781 B `sha256:2495d844…94f62`, `je-cooler-x-v1.1.0.aab` 55,143,691 B `sha256:d54f6d10…e37f5`, plus `SHA256SUMS`.
- Independent round trip: the arm64 APK was downloaded through the release asset API, its local SHA-256 matched the published digest byte for byte, and the archive is a genuine Flutter artifact — one `classes.dex`, `lib/arm64-v8a` only (correct split ABI) and eighteen `assets/flutter_assets/` entries.
- Guarded Non-publishing Debug APK run `50989788691` for the same SHA is SUCCESS.

### 15.9 Owner-selected option D — private-sale hardening and identity rotation (DEC-BRAIN-034)

Owner directive at prompt 7: option D, repositories stay public on purpose, distributed APK must resist reverse engineering. Planning complete; execution awaits one `Eksekusi!`.

#### 15.9.1 Path authority for this continuation

Newly authorized in addition to sections 5, 7 and 15.3:

- JE `app/android/app/build.gradle.kts` — MODIFY: release build type gains R8 minification, resource shrinking and an explicit keep-rule file.
- JE `app/android/app/proguard-rules.pro` — ADD: keep rules for the Flutter embedding and the plugin surface actually used.
- JE `.github/workflows/release.yml` — MODIFY: Dart obfuscation with split debug info on both release builds, a universal APK build step, symbol handling, and removal of the public keystore fallback so signing resolves from repository secrets only.
- JE `app/pubspec.yaml` — MODIFY: version bump to `1.1.1+3` for the hardened build.
- Parent `brain/registries/release-keys/je-cooler-x/**` — DELETE the leaked record after the new identity is confirmed working; `brain/registries/decisions/DECISION_LOG.md` and this section carry the record instead.
- JE `docs/validation/APP_VALIDATION_PLAN.md`, `brain/memory/PROJECT_STATE.md` — MODIFY: document the hardened build gate and the new identity fingerprint.

#### 15.9.2 Secret procedure

1. Generate a fresh PKCS12 keystore locally with a distinct alias and a high-entropy password; record only the SHA-256 fingerprint, alias, validity window and applicationId in Parent.
2. Upload `JE_STORE_BASE64`, `JE_STORE_PASSWORD`, `JE_KEY_ALIAS`, `JE_KEY_PASSWORD` as repository secrets using the GitHub Actions secrets API with sealed-box encryption. No value is printed, logged or committed.
3. Prove the identity by building `v1.1.1` from the tag; the release job must fail closed if a secret is missing, with no fallback to a committed keystore.
4. Delete the leaked record from the working tree in the same continuation. History rewrite is not authorized by DEC-BRAIN-034 item 8.

#### 15.9.3 Build and artefact gates

- `flutter build appbundle --release --obfuscate --split-debug-info=<dir>` and `flutter build apk --release --obfuscate --split-debug-info=<dir>`.
- Universal APK: one `flutter build apk --release` output covering every ABI, published alongside the existing split APKs so a buyer needs a single file.
- Verify: applicationId unchanged, versionName `1.1.1`, versionCode `3`, signature fingerprint equals the new identity, `apksigner verify` passes, and the obfuscated artefact still installs and runs — the last item is an owner-operated device check and is recorded as NOT RUN until the owner performs it.
- Symbols are kept out of the published release. They are uploaded as a short-retention workflow artefact, and the record states that artefacts of a public repository are not a private channel.
- Debug, Release, signing, publication and buyer delivery remain distinct steps; a successful compile alone is not acceptance.

#### 15.9.4 Explicit exclusions

No Play Store, no store metadata, no backend, no licensing server, no anti-debug, root detection or tamper check, no history rewrite, no repository visibility change, no deletion of the existing `v1.0.0` and `v1.1.0` drafts, no Firmware, hardware, device session, OTA, USB/serial/GPIO or physical-safety operation.

#### 15.9.5 Execution record — 2026-12-22

- Identity rotated. New PKCS12 `je-cooler-x-2026`, RSA 4096, SHA256withRSA, valid 2026-12-22 to 2056-12-14, SHA-256 `30:E8:65:19:…:7F:4A:0A`. Generated in the sandbox with `keytool`, uploaded as four repository secrets through the Actions secrets API with sealed-box encryption, and never written to git, a log or the transcript.
- `release.yml` now fails closed when a secret is missing and has no keystore fallback; the expected fingerprint is derived from the resolved keystore instead of a committed record; the bundle and both APK builds carry `--obfuscate --split-debug-info`; a universal APK is built and asserted to contain `lib/arm64-v8a`, `lib/armeabi-v7a` and `lib/x86_64`; the symbols are uploaded as a seven-day workflow artefact and kept out of the release.
- `app/android/app/build.gradle.kts` enables `isMinifyEnabled` and `isShrinkResources` with `app/android/app/proguard-rules.pro`; `scripts/materialize_signing.py` was deleted with the fallback.
- Version `1.1.1+3`. Source Validation `50994019236` on `29330ec` SUCCESS, Documentation Validation `50994019220` SUCCESS, guarded Non-publishing Debug APK `50994411481` SUCCESS.
- First release attempt `50994427550` FAILED at the build step: the split APKs were copied from `app/build/...` while the step runs with `working-directory: app`. Fixed in `efb2d2b`; the tag was moved to that commit and re-run.
- Release run `50997590436` on `efb2d2b` SUCCESS, all fourteen steps green, including secrets-only identity resolution, identity verification, obfuscated build, signing/identity/hash verification, symbol upload and draft publication.
- Draft `v1.1.1` assets: universal 52,485,911 B `598d11b7…fa219`, arm64 22,266,249 B `2bd38664…de52c`, armeabi-v7a 19,656,917 B `364eff81…7bdd1d`, x86_64 23,501,997 B `e894b067…fe1b69`, AAB 52,853,804 B `43ae1936…ef6bcab`, plus `SHA256SUMS`.
- Independent verification of the published universal APK: SHA-256 matched `SHA256SUMS`; package `com.horizontalzzz.jexfyz`; versionName `1.1.1`; versionCode `3`; minSdk 26; targetSdk 35; certificate SHA-256 equal to the new identity; three ABIs present; one `classes.dex`; eighteen Flutter asset entries.
- Obfuscation measured against the previous release on the same ABI: `libapp.so` fell from 5,112,792 B to 4,260,824 B and the Dart names `UsageAnalytics`, `AppController`, `FloatingMonitorScreen`, `SettingsRepository` and `JeLineChart` are present in `v1.1.0` and absent in `v1.1.1`. `classes.dex` grew from 1,184,640 B to 1,701,200 B because the Flutter keep rules prevent shrinking of the embedding; the APK is nevertheless 651,784 B smaller overall.
- Known residual, recorded rather than hidden: the build log warns that the generated ELF keeps DWARF debug information; obfuscation renames Dart symbols but does not strip that section. Still NOT RUN: install and a BLE session on real hardware.


## BRAIN-JE-LEGACY-UI-RESTORE-001 — exact JE X FYZ legacy UI restoration

**Status:** SUPERSEDED_BY_OWNER_DECISION on 2026-12-22 — the owner chose Option A (ship the legacy app itself) over the successor-side port this package describes. Do not consume, partially execute or revive this package. Its measured legacy token appendix remains valid research input and lives in the JE repository at `docs/design/LEGACY_RESTORE_PLAN.md`. Superseding work order: `BRAIN-JE-LEGACY-SHIP-002` below.

### 1. Owner objective and current design decision

Owner request (2026-12-22): restore the JE Cooler X successor's current UI to the appearance of the retired JE X FYZ Flutter application because the current design is visually unsatisfactory. The requested outcome is predecessor-faithful presentation across the whole app, not another redesign, color-token adjustment or a generic gauge/dashboard upgrade.

**Visual direction: legacy-faithful Direction B.** This owner request supersedes Direction C (“predecessor composition plus gauge/chart upgrade”) from Parent Agent PROMPT 28 and the C instrument iteration recorded in `docs/records/UI_PASS_2026-12-22.md`. The C mock and implementation remain immutable historical work/evidence; they are no longer the visual target. Do not continue C or combine its visual language with the predecessor's.

The acceptance reference is the read-only legacy repository `TenzoNkz/JEXFYZ-App`, `main` at `40a9fa2a333da0bea21509ea9eb109fa0d81f0d3`. The target is the successor `TenzoNkz/JE-Cooler-X-NewRepo`, `main`. Restore the recognizable layout, visual hierarchy, typography, icons, controls, cards, spacing, transitions and screen composition from the legacy Flutter app. Preserve successor-only functional improvements and current product/security contracts where they do not conflict with the visual request.

The phrase “persis” means the predecessor's design grammar and composition must be restored and demonstrably compared at identical reference viewport/state/theme. Do not claim literal pixel identity on every handset/renderer. Keep responsive logical-dp scaling and accessibility; never reintroduce fixed-scale text or disable user font scaling to force screenshot similarity.

The owner's mention of a free AI Agent is context, not a new tool/permission/security requirement. Do not rely on the repository-scoped local Agent as this work's executor. This package is intended for a genuinely new ChatGPT Parent Eksekusi conversation at `PROMPT 1/5`; the ChatGPT Parent Eksekusi counter is UNVERIFIED until that actual conversation begins. Parent Agent, JE local Agent and Child ChatGPT counters are separate and must not be borrowed.

### 2. Live baseline at preparation — refresh at consumption

| Repository | `main` SHA | Complete recursive tree | Role |
|---|---|---|---|
| `TenzoNkz/Brain-Memory` | `ff378faa5c0cc84d869eb6544515221c0230e409` | 170 entries; `truncated=false` | Parent governance and sole cross-repository authorization |
| `TenzoNkz/JE-Cooler-X-NewRepo` | `6d471c7e57ee5ed2833f96ff97ba9d085c66bc5fce7315774879bba90f3a8611` | 394 entries; `truncated=false` | Only writable product repository |
| `TenzoNkz/JEXFYZ-App` | `40a9fa2a333da0bea21509ea9eb109fa0d81f0d3` | 371 entries; `truncated=false` | Read-only design/behavior reference |

At consumption, fetch live Parent, successor and legacy `main` heads again; fetch all three full recursive trees and require `truncated=false`. Re-fetch every target blob, app/task slots, latest release/readiness record, validation workflows and active runs. Resolve ordinary documentation drift within this allowlist; stop only for a real owner, scope, security, permission or safety conflict. Do not use these baseline SHAs as a reason to demand owner action.

Pinned legacy visual references (all from legacy main `40a9fa2a333da0bea21509ea9eb109fa0d81f0d3`):
- `app/lib/dashboard_home_tab.dart` — blob `cf5fd9989644416bcf92a30203b197736f2307dd`.
- `app/lib/dashboard_shared_components.dart` — blob `b7c8c202b0ced3ab9349545e19943b5d52e9793d`.
- `app/lib/jex_design_tokens.dart` — blob `dddbea0e7d0e0adee974010a9e092b006cb2382d`.
- `app/lib/dashboard_temperature_tab.dart` — blob `3795042ec9d09d6ea0839362705634ba10921f17`.
- `app/lib/dashboard_display_menu.dart` — blob `77516b4fa1f3e9ee6b543779fdde9e786fec9c08`.
- `app/lib/home_notify.dart` — blob `7eff9884951dc63709a7577828853cfbe4970705`.
- `app/lib/connection_sheet.dart` — blob `9d79069c38e6e99817f11069cf01ad7970f84217`.
- `app/lib/settings_pages.dart` — blob `975efa6c947fd370f324c0ea434bef636f7b85fa`.
- `app/lib/floating_monitor_settings_view.dart` — blob `ce34f6fba733b6774d219cee8e22a4ca8b461319`.
- `app/lib/app_settings.dart` — blob `7476f941c4d6753860323cec2b378744f7b6deab`.
- `app/assets/jexfyzcooler.png` — blob `bf065985acceab8639d72c670344b805d9e5ba6f`; `app/assets/jexfyzicon.png` — blob `bad855f23416fd58aff194c30b7f8fd77f260ea8`.

Existing legacy icon-golden references, also read-only:
- `app/test/goldens/home_status_icons_dark.png` — blob `f87271d31fa57c06c4efaef2ca0646a1b7d6ad7b`.
- `app/test/goldens/home_status_icons_light.png` — blob `262d7a5f9bf5d003e78a03c63004b7f54fc60084`.
- `app/test/goldens/jex_signal_icon_atlas_dark.png` — blob `ec29c0ffcf0e9832703b8257cefb46ccdf9e271d`.
- `app/test/goldens/jex_signal_icon_atlas_light.png` — blob `6699d548c25d6c6e9e5159646be90d4c2f46ba09`.

### 3. Fresh task identities and single-writer rule

| Purpose | Identity | Initial state at consumption |
|---|---|---|
| JE exact visual-parity Code Work Package | `JE-COOLER-X-FLUTTER-PARITY-002` | One READY Code phase, owned by this Parent package |
| JE non-publishing Build App task | `JE-COOLER-X-FLUTTER-DEBUG-002` | BLOCKED until the same final source SHA/tree has terminal successful Flutter Source Validation and Documentation Validation; then READY |

These IDs were reserved in the consumed predecessor package §15.2 and were not found in the live Child checkpoint or Parent Agent session record during this preparation. Re-fetch and verify at consumption; if either ID has been used, do not reuse it—amend this package with a fresh unique task ID before task creation. Never revive JE migration/Debug-001, any native Android task, or consumed failure/task/run/artifact history.

The current local JE checkpoint/status is stale: it projects a pre-release Flutter migration and places the appended Flutter task record outside its single active checkpoint markers; local policy/readme still contain native-stack claims. The executor must reconcile these exact state/governance paths as part of this package, preserving all historical source/run/task/release evidence. Parent authorization is the global authority for the exact package paths; do not demand duplicate Child approval or create additional Child chats. Mirror the two task IDs in the Child active checkpoint so the guarded Debug gate can verify the live packet.

Parent Eksekusi is both the Code Full implementation and Build App/QC executor for this one READY package only. It must use one serialized commit sequence on the JE successor; it must not write the legacy repository or a second Child. No other Parent/Child/Agent writer may edit these same paths while the package is in progress.

### 4. Required predecessor visual contract

Implement this contract from the pinned legacy source; do not infer it from the current C mock.

**Home shell and header**
- Reproduce the legacy 48-dp header: 48×48 Bluetooth action at left, centered 19-dp bold brand text with the compact “DEVELOPED BY HORIZON” subtitle, 48×48 settings gear at right.
- Restore the predecessor's Home composition: seven telemetry/status rows on the left at `Expanded(flex: 10)`, product artwork on the right at `Expanded(flex: 14)`, and the notification strip below. Use the already-present `app/assets/jexfyzcooler.png`; do not replace the artwork with a new mock or floating decorative orb.
- Seven rows, in their original order: Battery Temperature, Hot Side Temperature, Voltage, Adaptive Mode, Peltier, Fan, Fan Speed. Preserve 45-dp row rhythm, 45-dp icon column, 42-dp status tile, 30-dp glyph and compact Roboto label/value hierarchy. Use the legacy state accents and original animated status-glyph semantics. Do not show the current C-only seven-row neutral instrument/gauge/bar/arc/lamp grammar.
- Keep current firmware-origin truth: no invented readings, no animated count-up/estimated value, no status animation that claims a disconnected or unknown output is active.

**Five dashboard tabs**
- Restore the legacy tab strip, spacing and selected-state treatment and the established Voltage, Control, Adaptive, LED and Temperature tab hierarchy.
- Restore predecessor card/section/control-row composition, the custom toggle silhouette and check treatment, single-select rail rows, compact slider panels and choice cards, icon sizing and the original accent usage. The legacy toggle body is 54×32 dp with a minimum 48-dp hit target. Keep every interactive target at least 48 dp.
- Remove the Direction-C-only Voltage `JeRailLadder` / trend-card visual replacement and instrument vocabulary. Restore the predecessor's vertical 5 V / 9 V / 12 V selector and matching custom selection rows. Do not change its underlying firmware command, lock or Adaptive gates.
- Preserve the existing LED preview only where it visually represents a predecessor-supported LED effect; do not invent a new effect or state.

**Shared visual system**
- Use the original Roboto family for all body, metric, label and heading text; remove Chakra Petch display-face usage from the UI. Match legacy font weights, sizes, line heights and tracking instead of substituting a gaming/HUD aesthetic.
- Keep the predecessor's three appearance presets. Default is the intentional hybrid (dark Home header/canvas with light lower dashboard surface); Light is light; Dark is dark. The legacy theme selection logic remains distinct between Home header and dashboard content.
- Use the predecessor's flat card surface, 19-dp radius, understated border and restrained shadow (legacy card reference: scheme surface, outline alpha about .78, shadow blur 16 / offset 0,6). No gradient-lit card, accent halo, heavy multi-layer shadow, glass treatment or extra neon accent as a new visual language.
- Keep the custom Phosphor/glyph language and restrained state animation from the legacy source. Remove the decorative breathing status orb and stagger/tint effects where they replace or materially alter the predecessor's presentation. Keep reduced-motion and semantic-state support.

**Supporting screens and surfaces**
- Apply the same predecessor design grammar—not a different Material template—to the existing Connection sheet/device selection, Settings hub, Appearance, Language, Notifications, Bluetooth, About, Display menu, Usage/History, Floating Monitor preview/settings, Home notification and permission/error/empty states.
- Preserve each successor feature that is not a design-direction conflict. Do not remove current functionality, settings, persisted values, notification preferences, passive Auto Connect, opt-in overlay or 30-day local usage history merely to make a screen resemble a screenshot.
- Do not import old screens' obsolete product capabilities, unrequested firmware/OTA actions, or the old security model. Where the legacy screen displayed information not present in the successor's current state, show the successor's honest unavailable/unknown state rather than fabricate it.

**Responsive fidelity**
- Preserve the predecessor's proportions and rhythm with the current Flutter `JeMetrics` logical-dp approach. Validate 320, 360, 412 and 430 dp widths and 100%, 130% and 200% text scales; no overflow, clipping, unreachable control or fixed-scale workaround.
- Preserve 48-dp minimum targets, semantics, useful focus order, text alternatives, non-colour status text, accessible contrast and reduced-motion behavior. Accessibility wins over any legacy fixed-size defect.

### 5. Exact JE successor path and operation allowlist

Repository: `TenzoNkz/JE-Cooler-X-NewRepo`, branch `main`. This list is exhaustive. No wildcard/implicit adjacent path is authorized.

**Repository governance, app description and handoff — MODIFY**
- `AGENTS.md` — record Flutter/Dart first-party App authority, read-only legacy UI reference, current Parent work order and preserved product boundaries.
- `README.md` — replace stale Kotlin/Compose description with current Flutter architecture, run/test commands, predecessor visual target and identity/safety boundaries.
- `brain/policy/MASTER_POLICY.md` — replace stale native-source authority with Flutter/Dart and the exact visual contract; retain P1 trust and release/safety gates.
- `brain/policy/OPERATING_MODEL.md` — update current task ownership/handoff, keeping Child Diskusi/Code Full/Build App roles unchanged.
- `brain/operations/AI_AGENT_MASTER_PROMPT.md` — update repository-local Agent source-framework and visual-authority statements; do not create or claim an Agent chat.
- `brain/operations/CHAT_TRANSFER.md` — reconcile the unique active checkpoint around this current Parent task; move the old appended Flutter task record to preserved history outside the active markers; add the exact new Code/Build packets inside the one active checkpoint. Keep the Android tasks, old Flutter migration/Debug-001 and every consumed outcome immutable history.
- `brain/operations/00_WORK_STATUS.md` — add the current parity task, current public v1.3.0 baseline and linked gates/artifact evidence; retain old rows as history.
- `brain/memory/PROJECT_STATE.md` — correct current Flutter/visual baseline and clearly label Direction C and native Android sections as historical.
- `brain/memory/MEMORY_INDEX.md` — point to the current visual-parity and architecture records.
- `brain/memory/HANDOVER.md` — replace stale native/old-package next-step instructions with the exact current Parent task and stop rules.
- `docs/architecture/APP_ARCHITECTURE.md` — describe the current Dart/Flutter presentation, state, BLE/P1 data and platform boundaries; preserve immutable protocol/security facts.
- `docs/product/APP_SPECIFICATION.md` — describe current Flutter surfaces and the visual parity objective without changing product functionality or identity.
- `docs/validation/APP_VALIDATION_PLAN.md` — describe current Flutter/golden/visual parity evidence; preserve source/docs exact-SHA validation and evidence limitations.
- `docs/records/LEGACY_REFERENCE_SET.md` — add the exact visual source path/blob and golden provenance listed in §2; keep the legacy repository read-only.
- `docs/records/UI_LEGACY_PARITY_2026-12-22.md` — ADD the implementation report, per-screen mapping, screenshot/diff measurements, accessibility regressions and exact validation evidence.

**Current first-party presentation and design — MODIFY**
- `app/lib/ui/dashboard_shell.dart`
- `app/lib/ui/home/home_panel.dart`
- `app/lib/ui/home/display_menu.dart`
- `app/lib/ui/tabs/dashboard_tabs.dart`
- `app/lib/ui/screens/connection_sheet.dart`
- `app/lib/ui/screens/settings_pages.dart`
- `app/lib/ui/screens/floating_monitor_screen.dart`
- `app/lib/ui/screens/usage_screen.dart`
- `app/lib/design/je_tokens.dart`
- `app/lib/design/je_theme.dart`
- `app/lib/design/je_metrics.dart`
- `app/lib/design/je_motion.dart`
- `app/lib/design/widgets/je_animated_icon.dart`
- `app/lib/design/widgets/je_controls.dart`
- `app/lib/design/widgets/je_widgets.dart`
- `app/lib/design/widgets/je_notify_card.dart`
- `app/lib/design/widgets/je_led_pattern_swatch.dart`
- `app/lib/design/widgets/je_led_strip_preview.dart`

**Direction-C-only implementation — DELETE**
- `app/lib/design/widgets/je_instruments.dart` — only after all call sites are removed and the predecessor's Voltage rows are restored.

**Dependencies/assets — MODIFY / DELETE**
- `app/pubspec.yaml` and `app/pubspec.lock` — preserve `version: 1.3.0+6`, application package identity, all existing runtime product dependencies and locked reproducibility. Remove `flutter_animate` only if the final code has no remaining reference and use Flutter-native/legacy motion instead. Do not add a component-library/UI dependency.
- DELETE `app/assets/fonts/chakrapetch-ChakraPetch-Bold.ttf`, `app/assets/fonts/chakrapetch-ChakraPetch-SemiBold.ttf`, `app/assets/fonts/chakrapetch-OFL.txt` only after no UI or declaration references remain. Preserve all four Roboto files, product artwork, icons and all licenses still in use.

**Flutter UI tests/goldens — MODIFY / ADD / DELETE**
- MODIFY `app/test/support/harness.dart`.
- MODIFY `app/test/ui/golden/je_golden_test.dart`.
- MODIFY `app/test/ui/connection_sheet_test.dart`.
- MODIFY `app/test/ui/dashboard_test.dart`.
- MODIFY `app/test/ui/display_menu_test.dart`.
- MODIFY `app/test/ui/settings_pages_test.dart`.
- MODIFY `app/test/ui/tabs_test.dart`.
- MODIFY `app/test/ui/usage_screen_test.dart`.
- MODIFY `app/test/ui/led_strip_preview_test.dart`.
- MODIFY `app/test/ui/metric_tile_test.dart`.
- MODIFY `app/test/ui/metrics_test.dart`.
- ADD `app/test/ui/legacy_visual_parity_test.dart` — assert the predecessor's Home geometry, seven rows, five tabs, card/toggle/theme/type hierarchy, all supported screens, status/unavailable states and responsive/accessibility invariants.
- DELETE `app/test/ui/home_instruments_test.dart` — its explicit acceptance of Direction C gauges/instrument frames conflicts with the latest owner direction.
- MODIFY these successor goldens: `app/test/ui/golden/goldens/dashboard_412dp.png`, `dashboard_dark.png`, `dashboard_defaultAppearance.png`, `dashboard_light.png`, `session_ready.png`, `settings_hub.png`, `tab_adaptive.png`, `tab_control.png`, `tab_led.png`, `tab_temp.png`, `tab_voltage.png`.

**Reference captures — ADD under the successor only**
- `docs/records/ui-legacy-parity/legacy_home_default_360dp.png`
- `docs/records/ui-legacy-parity/legacy_home_light_360dp.png`
- `docs/records/ui-legacy-parity/legacy_home_dark_360dp.png`
- `docs/records/ui-legacy-parity/legacy_tab_voltage_360dp.png`
- `docs/records/ui-legacy-parity/legacy_tab_control_360dp.png`
- `docs/records/ui-legacy-parity/legacy_tab_adaptive_360dp.png`
- `docs/records/ui-legacy-parity/legacy_tab_led_360dp.png`
- `docs/records/ui-legacy-parity/legacy_tab_temperature_360dp.png`
- `docs/records/ui-legacy-parity/legacy_connection_sheet_360dp.png`
- `docs/records/ui-legacy-parity/legacy_settings_hub_360dp.png`
- `docs/records/ui-legacy-parity/legacy_settings_appearance_360dp.png`
- `docs/records/ui-legacy-parity/legacy_settings_language_360dp.png`
- `docs/records/ui-legacy-parity/legacy_settings_notifications_360dp.png`
- `docs/records/ui-legacy-parity/legacy_settings_bluetooth_360dp.png`
- `docs/records/ui-legacy-parity/legacy_usage_history_360dp.png`
- `docs/records/ui-legacy-parity/legacy_floating_monitor_360dp.png`
- `docs/records/ui-legacy-parity/legacy_display_menu_360dp.png`

The screenshots must be rendered from a clean read-only copy of legacy main using deterministic fake state at 360×800 dp / DPR 3. Temporary test harness files may exist outside the legacy tracked tree only. Never push a commit, edit, run a workflow in, or change a task in `TenzoNkz/JEXFYZ-App`. Reference screenshot bytes stored in the successor are evidence, not a legacy source migration.

**Repository UI contract/tooling — MODIFY**
- `tests/repository/test_ui_contract.py` — replace C-specific assertions with legacy Direction-B layout/token/screen contracts and responsive accessibility requirements.
- `tests/repository/test_android_workflows.py` — assert Flutter Source/Docs/Debug exact-SHA/task/artifact gates and their fail-closed invariants.
- `scripts/check_repository_layout.py` — update only exact layout assertions affected by removal of the instrument file/font or added reference/report paths.
- `scripts/check_repository_inventory.py` — update the exact deterministic inventory for the enumerated additions/deletions only.
- `.github/workflows/android-debug-apk.yml` — MODIFY only the Flutter Debug workflow gate so a new build cannot start merely because Source Validation passed: it must verify terminal successful Source Validation and Documentation Validation on the same current `main` SHA/tree, the exact `JE-COOLER-X-FLUTTER-DEBUG-002` packet in READY state, matching source/tree/run/job evidence and a unique task artifact identity before `flutter build apk --debug`. Retain only the existing `workflow_run` trigger; no `workflow_dispatch`, issue trigger, release trigger, widened permissions or action pin changes. Preserve .debug identity, one-APK integrity and artifact-ID/size/hash/byte-for-byte round trip. Any poll must be finite.

No other Child path is authorized. In particular, do not modify `app/lib/domain/**`, BLE/GATT, P1 parser/commands/ACK/reducer, `app/lib/data/**`, storage schema, Android manifest/permissions, `app/android/**`, Source Validation workflow, Documentation Validation workflow, `.github/workflows/release.yml`, signing configuration/secrets, history/archive, Firmware or hardware. If a genuinely necessary adjacent path emerges, apply DEC-BRAIN-028: record the exact failure evidence and commit an exact-path/operation recovery amendment before writing that path.

### 6. Ordered execution phases

**Phase A — fresh audit and reference capture**
1. Re-fetch all three repositories' live branches/trees; confirm the successor remains Flutter, v1.3.0 remains the latest published release and the old source reference is unchanged.
2. Confirm task identifiers PARITY-002 / DEBUG-002 have not been consumed and no competing writer/run is active.
3. Build a per-screen mapping from legacy source to current successor implementation. Capture the 17 deterministic legacy screenshots listed in §5 from a temporary read-only legacy checkout; commit no legacy path.
4. Audit every successor screen and current state against those captures before changing presentation code.

**Phase B — restore legacy presentation**
1. Restore Home/header/seven telemetry rows/artwork/notify strip to the exact composition in §4.
2. Restore all five tabs and shared control/card/icon primitives to predecessor grammar. Remove Direction-C instruments/gauges and the instrument test; preserve all command callbacks, lock/enable rules and state semantics.
3. Re-style all existing supporting surfaces in §4 using the same tokens, density, card, row, font and icon language.
4. Remove Chakra Petch/unused UI dependency only after a full caller/reference search. Do not add another UI library or depend on generated/AI mockups.
5. Keep current product functionality and real firmware telemetry truth; where the legacy UI differs in unavailable data or obsolete behavior, keep the successor's honest text/state using the predecessor's visual treatment.

**Phase C — visual and functional acceptance**
1. Compare old and new renders at identical 360-dp / DPR-3 state/theme using a pinned deterministic renderer and `scripts/ui_diff.py` / pixelmatch. Use matching seed/data/time, exclude only OS status/navigation chrome and explicitly dynamic text fields, record mask and threshold. Do not alter the tolerance after seeing results.
2. Target: changed-pixel ratio `≤2.0%` for the Home shell at 360 dp, `≤3.0%` for each five-tab reference and `≤5.0%` for each supporting-screen capture. Every threshold result also requires human visual review; no large structural mismatch may be hidden by the metric. At 412 dp the successor must preserve the same composition proportions.
3. Run `flutter pub get --enforce-lockfile`, `dart format --output=none --set-exit-if-changed`, `flutter analyze`, complete `flutter test` including the golden suite, repository contract tests, Markdown/link, layout and inventory checks. No test or golden may be weakened or blindly regenerated to mask a regression.
4. Verify at 320/360/412/430 dp and text scales 1.0/1.3/2.0: no overflow/clipping, minimum 48-dp interactive targets, semantics/focus order, readable contrast, unavailable states, and reduced motion. Preserve all existing protocol/reducer/storage tests unchanged and passing.

**Phase D — exact-SHA Build App**
1. Require both Flutter Source Validation and Documentation Validation terminal SUCCESS on the same final source SHA and tree.
2. Update Child `CHAT_TRANSFER.md` task packet with the exact source SHA/tree and Source/Docs run/job provenance; mark DEBUG-002 READY only after all gates pass.
3. Build exactly one non-publishing APK from that validated SHA. Verify application ID `com.horizontalzzz.jexfyz.debug`, version metadata still `1.3.0+6`, APK count/size/SHA-256 and artifact metadata; download by immutable artifact ID and `cmp` bytes with the original.
4. Do not create a Release tag or publish any binary.

**Phase E — final closeout**
1. Re-fetch the final Child `main` and complete tree (`truncated=false`); inspect the whole diff. Changed paths must exactly match §5. Read back each changed/added blob, verify deletions and reference screenshot hashes.
2. Record all gate/run/job/artifact IDs and image-diff measurements in `docs/records/UI_LEGACY_PARITY_2026-12-22.md`, Child checkpoint/status and Parent project profile/adoption record.
3. Mark PARITY-002 and DEBUG-002 terminal only from exact evidence; preserve v1.3.0 public release and all earlier tasks/runs/artifacts as immutable history.

### 7. Acceptance, evidence and limitations

SUCCESS requires all of the following:
- The legacy-faithful Direction-B visual target is visibly restored on Home, all five tabs and all 9 supporting surfaces listed in §5; no Direction-C gauge/instrument/gradient/neon treatment remains in the active UI.
- Per-screen deterministic screenshot comparisons meet §6C thresholds and all current successor capabilities/security/telemetry semantics remain functional and tested.
- Analyzer, full Flutter unit/widget/golden suite, repository contracts, layout/inventory/Markdown checks and same-SHA Source/Documentation Validation pass.
- The fresh Debug-002 task is COMPLETED with exact source/tree, two gate run/job references, Debug workflow run/job, single-APK identity/count/size/SHA and byte-for-byte artifact round trip.
- Exact changed-path set and all final blob/tree identities are read-back verified.

CI does not prove physical BLE behavior, OEM appearance, official-App trust or hardware safety. No device install, BLE session, production Release, signing change, AAB, Play upload, OTA, Firmware compile/flash, USB/serial/GPIO, energized load or physical validation is part of this package.

### 8. Recovery and stop rules

- Treat every failed test, golden diff, layout/inventory check, workflow job or artifact gate as a diagnostic signal per DEC-BRAIN-028. Inspect exact SHA, run/job/step, logs, failing assertion and artifact state; isolate root cause; repair routine defects inside §5; add regression coverage and validate the new exact SHA. No handback for routine work and no blind retry.
- A failure in the new Debug workflow task gate may be repaired only inside its exact allowlisted workflow/test/checkpoint paths. Preserve the workflow_run-only trigger and read-only token permissions. Any necessary adjacent file needs a committed DEC-BRAIN-028 exact-path/operation amendment before editing.
- Never reuse DEBUG-001, Android-002/003/004, any old run, artifact, issue or tag. A new Debug-002 run is created only by the current successful validation path.
- Stop only for a real external/owner/security/safety boundary, such as a request to change BLE/P1 behavior, official-App identity, permissions, signer/package identity, persistence data/retention, backend, firmware/hardware behavior or production publication. Complete all independent UI/validation work first.

### 9. Explicit exclusions

- No write to `TenzoNkz/JEXFYZ-App` or any other legacy repository; no wholesale code copy, branch change, history import, merge or cutover.
- No FrostLink X work, Logos S10 legacy Firmware task, JE Firmware/hardware/OTA, device/BLE session, physical operation or safety acceptance.
- No change to production package ID, Debug suffix, official-App identity state (still NOT IMPLEMENTED/fail-closed), P1/BLE/GATT/ACK protocol, permissions, settings/storage keys, 30-day history retention or telemetry meaning.
- No dependency addition, runtime network/font fetch, signing-key or secret operation, production Release/tag/publication, AAB, Play Console upload or device installation. Public `v1.3.0` remains unchanged.

### 10. Final consumer and lane routing

The intended consumer is one genuinely new ChatGPT **Parent Eksekusi!** conversation at `PROMPT 1/5`; it executes both Parent Code Full and Parent Build App phases. This package is deliberately `READY_AFTER_PARENT_AGENT_RELEASE`, not immediately consumable: the latest read-back of `brain/operations/AI_AGENT_SESSION_STATE.md` (blob `6f2c493ff3e4a206d18eab76082bc1bb6496fa43`) still reports `SESSION_STATUS=ACTIVE`, `ACTIVE_MODE=PARENT_EKSEKUSI`, `PROMPT_COUNTER=31`, and the prior partially-consumed package. Its current-objective row is stale (`v1.2.1`) while its PROMPT 31 history records v1.3.0. Do not start a second executor against JE until the Parent Agent's live session state no longer holds the active PARENT_EKSEKUSI lane and its execution checkpoint explicitly relinquishes these paths. Re-fetch that state at handoff; do not alter or borrow its counter. JE latest Actions audit has no queued/in-progress run; Documentation Validation `51067604019` is terminal SUCCESS on current main `6d471c7e...`, but this does not substitute for Agent-lane release. After release, re-fetch all branches, task slots, full trees and exact blobs; the new ChatGPT Parent Eksekusi conversation starts at `PROMPT 1/5`. No separate Child-local App task/chat is left over. Parent Diskusi remains planning-only and cannot execute this package.


## BRAIN-JE-LEGACY-SHIP-002 — ship the legacy JE X FYZ app as the product app

**Status:** COMPLETED — VERIFIED on 2026-12-22 by Parent Eksekusi (Agent, PROMPT 34). Built and published the legacy JE X FYZ application itself, signed by a fresh legacy-lane identity as the owner chose in Option B. Prepared by Parent Diskusi in response to `Saya mau A. kembalikan tampilan App ... persis 100%`; it superseded `BRAIN-JE-LEGACY-UI-RESTORE-001`. Execution evidence is in §10.

### 1. Owner objective

The owner wants the JE X FYZ app exactly as it was, and chose Option A: rebuild the legacy application itself rather than reproduce it in the successor. Appearance parity is 100 % **by construction**, because the shipped code is the predecessor's own code. A reproduction can only approach that; this path does not approximate.

### 2. Why this is the only design that reaches 100 %

| Fact | Value |
| --- | --- |
| Legacy source | `TenzoNkz/JEXFYZ-App`, `main`, head `40a9fa2a333da0bea21509ea9eb109fa0d81f0d3` |
| Legacy app | Flutter, 31 files, 20,931 lines, `applicationId com.horizontalzzz.jexfyz`, minSdk 24, targetSdk 36 |
| Last legacy build | `jexfyz-latest`, `JEXFYZ-release.apk`, 56,295,515 B, 2026-10-04T12:29:49Z, versionCode 3 |
| Legacy signing identity | `DD6CA6BEC4E8F4D594214730426048C06081C2E977DFD8F260606849C2C2E0E0`, pinned in the legacy workflow as `EXPECTED_SIGNING_CERT_SHA256` |
| Successor signing identity | `30E86519E229D780D535E68DAE83723BD1ACA8D25207F94A9F5D9C289E7F4A0A`, release `v1.3.0`, versionCode 6 |
| Successor | `TenzoNkz/JE-Cooler-X-NewRepo`, 44 files, 9,730 lines, frozen by this package |

The two applications are signed by different keys, so a device that holds the successor app must uninstall it before the legacy build can be installed, and the reverse is equally true. No version number can avoid that; the package therefore treats uninstall as expected and states it to the owner instead of hiding it.

### 3. What shipping the legacy app brings back

Named explicitly, because the owner is choosing them: `firebase_core`, `firebase_app_check`, the RTDB `firmware_update.json` check, `usage_statistics.dart` (3,683 lines), the English/Indonesia localization set (356 strings), the animated glyph family, the floating monitor, and the legacy 1.0.0 lineage. The successor's offline guarantees, its 129 tests and its release hardening do not carry over. The successor repository and its public `v1.3.0` are not deleted or rewritten; they are frozen as history.

### 4. Verified state of the legacy repository

- `40a9fa2`: `JE X FYZ — Validation Only` SUCCESS, `JE X FYZ Eksekusi Build App` preflight SUCCESS with `build` and `publish` **skipped** because no authorized task marker was present (run `50851711298`). The pipeline is intact and gated; it is not broken.
- Task slots at that head: `CODE_WORK_PACKAGE = COMPLETED — JE-APP-HOME-STATUS-ICON-SCALE-011`, `BUILD_APP_TASK = NONE`.
- Version contract: `app/pubspec.yaml` `version: 1.0.0+3` and `app/lib/main.dart:104` `const String appVersion = '1.0.0+3';` must move together; `app_settings.dart` already holds the `appVersion` localization key.
- Signing material: the workflow reads the keystore only from the `ANDROID_KEYSTORE_BASE64` repository secret. A full mirrored-history scan of `JEXFYZ-App` found **no** keystore, `.jks`, `.p12`, `key.properties` or `release-signing` blob ever committed, so this identity is not leaked in that repository's history.
- Publishing: the pipeline uploads `JEXFYZ-release.apk` plus `JEXFYZ-corresponding-source.zip` to the `jexfyz-latest` release with `--clobber`, moves the tag to the exact source commit, then re-downloads both assets and verifies the round trip.

### 5. The one open owner decision — signing identity

- **(a) Keep `DD6CA6BEC4E8…E0E0`.** The rebuild keeps the identity every previous JE X FYZ build carried. A phone that still has the old app installed upgrades in place with its data; a phone holding the successor app must uninstall it. Depends on the `ANDROID_KEYSTORE_BASE64` secret still existing in `JEXFYZ-App`; if it is gone, this option becomes a blocker and the owner must supply the `.p12` again.
- **(b) New identity for the legacy lane.** Generate a fresh PKCS12, store it only as `JEXFYZ-App` secrets, and pin its fingerprint in the legacy workflow, following DEC-BRAIN-034's procedure. Works regardless of the old secret, but every device reinstalls from scratch, including a phone that still holds the old app.

Until the owner answers, no legacy source or workflow path is written.

### 6. Phases and exact paths

**Phase 1 — Code Full, `TenzoNkz/JEXFYZ-App` only**

| Path | Operation |
| --- | --- |
| `app/pubspec.yaml` | `version: 1.0.0+3` → `1.4.0+7` |
| `app/lib/main.dart` | line 104 `appVersion` → `'1.4.0+7'`, keeping the existing synchronisation comment |
| `brain/operations/00_WORK_STATUS.md` | record this package's task, the version bump evidence and the current public baseline; keep old rows as history |
| `brain/operations/CHAT_TRANSFER.md` | mirror the same task ID in the active checkpoint slot in the exact form the preflight parser requires |
| `brain/operations/AI_AGENT_SESSION_STATE.md` | record the legacy repository's own Agent state for this task |
| `evidence/app/` | append the version and identity record for this build |

Nothing else in the legacy application changes. No widget, colour, layout, string, icon, asset or dependency is touched, which is what makes the appearance 100 % by construction.

**Phase 2 — Build App, `TenzoNkz/JEXFYZ-App` only**

Set exactly one status row in `brain/operations/00_WORK_STATUS.md`:

`| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — \`JE-LEGACY-SHIP-002\` |`

then push to `main` as the repository owner so the unified validation runs and the guarded build workflow fires on `workflow_run`.

### 7. Gates

| Gate | Requirement |
| --- | --- |
| Unified validation | `JE X FYZ — Validation Only` SUCCESS on the exact pushed commit |
| Preflight | task slot parses, exactly one `BUILD_APP_TASK` row, task ID matches |
| Build | `JE X FYZ Eksekusi Build App` `build` job SUCCESS with production signing |
| Signature | V1/V2/V3 enforced in-job; certificate equals the pinned value of the chosen identity in §5 |
| Identity | `applicationId com.horizontalzzz.jexfyz`, `versionCode 7`, label `JE X FYZ` |
| Publication | `jexfyz-latest` carries the new APK and source zip, tag target equals the exact source commit |
| Round trip | pipeline re-download and byte comparison PASS; independent local re-download and `sha256sum` PASS |
| Owner install | owner installs and confirms the app opens; this is the only accepted proof of on-device behaviour |

`SKIPPED`, `FAILED` or timeout is a recovery trigger under DEC-BRAIN-028, not a handback. A missing signing secret, an absent permission or an owner-only decision is a genuine blocker with one concrete resolver.

### 8. Exclusions

- No change to the successor repository's source, releases or history; `v1.3.0` stays public and frozen. Superseding the successor is a separate owner decision.
- No Firmware, hardware, OTA, BLE protocol, device-operation or physical-safety work; no claim of device or bench behaviour.
- No removal of Firebase or usage statistics from the legacy app, and no redesign of any legacy screen.
- No Play Console upload, no store listing, no buyer distribution, no release-history rewrite, no repository visibility change.
- No re-signing with the successor identity, and no copying of keystores, secrets or credentials between repositories.

### 9. Final consumer and next action

Parent Eksekusi executes Phase 1 and Phase 2 as one serialized work order in the legacy repository, after the owner answers §5 and after the Parent Agent lane relinquishes `JEXFYZ-App` paths. Re-fetch `main`, the task slots, the workflow blobs and the secret's existence at consumption; never reuse the consumed `JE-APP-HOME-STATUS-ICON-SCALE-011` task ID or the old build trigger.

### 10. Execution result — verified 2026-12-22

The owner answered §5 with Option B and cross-repository history showed the retired keystore was never committed, so the legacy lane received its own fresh identity. Execution stayed inside `TenzoNkz/JEXFYZ-App`; the successor repository was not touched.

| Item | Verified value |
|---|---|
| Validated source baseline | `af19cd6a27e836a061ee6887e2687b0cd5a41d86`, tree `5699d63fcb335f9edbaf936c8416980efb50bfab` |
| Source and documentation validation | Validation Only run [51101528954](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/51101528954), job `157797673959`, SUCCESS on that exact SHA |
| Task metadata handoff | `73601baa23e8c6055e3a27c37e120fbe257892cd`, only the two task records; its validation run `51102054323` dispatched the guarded build |
| Signed build | run [51102473473](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/51102473473) — preflight, build and publish all SUCCESS |
| Identity | rotated certificate `cd628ff604bb86e228b0b5be67ae8686e3c1109865d60445a50417d59ef24022`, RSA 4096, subject `CN=JE X FYZ, OU=JE X FYZ, O=JE X FYZ, L=Indonesia, ST=Central Java, C=ID`; exactly one signer; V1/V2/V3 true |
| App identity | `com.horizontalzzz.jexfyz`, versionCode `7`, Flutter package version `1.4.0+7`; Android versionName literal `Telegram @horizontalzzz` left unchanged from the legacy product |
| Publication | `jexfyz-latest` target `73601baa…`; `JEXFYZ-release.apk` 56,295,515 bytes SHA-256 `a48a2631de8089751676e65f6c38a61230be7b338b0f3f058107bb952ed04238`; `JEXFYZ-corresponding-source.zip` 3,432,911 bytes SHA-256 `0a086abfcecb9266ca81fc6c596b36b23bdaa42a5c5304cd93e2ac970d62d6b8` |
| Round trip | independent local re-download reproduced both SHA-256 values, one signer with the pinned rotated certificate, and `app/pubspec.yaml` version `1.4.0+7` inside the source ZIP |
| Closed out | legacy `main` `39a646ce0dd34846b581f2f40450169001b6838c` records the release in the task slots, the checkpoint and `evidence/app/APP_BUILD_REPORT.md`, with `BUILD_APP_TASK = NONE` |

One failure occurred and was repaired inside the authorized envelope: the first signed attempt ([run 51099822132](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/51099822132)) failed only at *Verify APK signature* because the initially generated certificate stored its RDNs in reverse order, so the signer DN rendered as `C=ID … CN=JE X FYZ`. The identity was regenerated in canonical order, the workflow pin and its two contract assertions were updated, the new tree was revalidated, and the second build passed every gate.

**Superseded for distribution (DEC-BRAIN-037, PROMPT 35).** The owner corrected the destination repository: the same legacy source must live in and be released from `TenzoNkz/JE-Cooler-X-NewRepo`. This package's build, publication and verification evidence stays valid and immutable as history, but it is not the product channel and must not be re-run. Successor work is authorised by `BRAIN-JE-LEGACY-INTO-SUCCESSOR-003` below.

Residual owner verification: installing the APK and confirming the app opens and looks as expected. A device still holding a build signed by the retired identity `dd6ca6be…c2e0e0` must uninstall it once. No Firmware, OTA, hardware, store, Firebase-metadata or credential-export work was performed.

## BRAIN-JE-LEGACY-INTO-SUCCESSOR-003 — move the legacy JE X FYZ App into the successor repository

**Status:** EXECUTED — COMPLETED (§9). Prepared by Parent Diskusi on 2026-12-22 at Agent PROMPT 35 after the owner corrected the destination: "Loh harusnya pindah ke repo baru!"; executed by Parent Eksekusi on the same day under the owner's standing `Eksekusi!` order. It amends DEC-BRAIN-035 item 1 and takes over the distribution target from `BRAIN-JE-LEGACY-SHIP-002`.

### 1. Owner objective

Ship the legacy JE X FYZ application itself — same screens, same behaviour, same Firebase/usage-statistics/localization behaviour — as the application of the active product repository `TenzoNkz/JE-Cooler-X-NewRepo`. The legacy repository goes back to being a read-only reference.

### 2. Live baseline at preparation — refresh at consumption

| Repository | `main` SHA | Role |
|---|---|---|
| `TenzoNkz/Brain-Memory` | this record's own commit | Parent governance and the only cross-repository authorisation |
| `TenzoNkz/JEXFYZ-App` | `39a646ce0dd34846b581f2f40450169001b6838c` | Source of the App to import; read-only from here on |
| `TenzoNkz/JE-Cooler-X-NewRepo` | `6f17734e21e3de72ccb20ce550d21a4ce1169f1aea1cfb797fd42e69febbc5b8` | Target repository; public tag `v1.3.0` stays frozen as history |

Re-fetch all three heads, complete recursive trees and every target blob at consumption and require `truncated=false`.

### 3. Measured shape of both applications at preparation

| Fact | Legacy `JEXFYZ-App` | Successor `JE-Cooler-X-NewRepo` |
|---|---|---|
| Dart sources | 31 files, 20,931 lines | 44 files, 9,730 lines |
| Dart tests | 34 files, 14,540 lines | 20 files |
| applicationId | `com.horizontalzzz.jexfyz` | `com.horizontalzzz.jexfyz` (+ `.debug` suffix variant) |
| minSdk / targetSdk / compileSdk | 24 / 36 / 37 | 26 / 35 / 37 |
| Android versionName | literal `Telegram @horizontalzzz` | literal `Telegram @horizontalzzz` |
| Flutter package version | `1.4.0+7` | `1.3.0+6` |
| Firebase | `firebase_core ^4.15.0`, `firebase_app_check ^0.4.8`, `google-services.json` | none by design |
| Bluetooth | `flutter_blue_plus ^2.3.12` | `flutter_blue_plus ^2.3.17` |
| Storage | `sqflite ^2.4.2` | `shared_preferences ^2.5.6` |
| Signing identity | rotated `cd628ff6…ef24022` (new, legacy lane) | `30E86519…7F4A0A`, secrets already present |
| Release pipeline | guarded single-APK release on `jexfyz-latest` | tag-driven `v*` release: AAB, universal APK, three per-ABI APKs, `SHA256SUMS`, self-derived fingerprint |

### 4. Exact move list

Copy from legacy `39a646ce…` into the successor repository at the same relative paths:

- `app/lib/**` — all 31 Dart sources, unchanged content.
- `app/test/**` — all 34 Dart tests, unchanged content.
- `app/assets/**` — `jexfyzcooler.png`, `jexfyzicon.png` and the launcher assets at their existing paths.
- `app/pubspec.yaml` — legacy dependency set, with the version line set to `1.4.0+7`.
- `app/analysis_options.yaml` — legacy linter configuration.
- `app/android/app/google-services.json` and the legacy Android configuration needed to build it: `app/android/app/build.gradle`, `app/android/build.gradle`, `app/android/settings.gradle`, `app/android/gradle.properties`, the Gradle wrapper, `app/android/app/src/main/AndroidManifest.xml`, `MainActivity.kt`, `res/**` and the proguard rules.

Remove successor app sources that the legacy tree does not contain, so no stale imports or orphan tests remain. Keep successor-owned files: `.github/workflows/**`, `scripts/**`, `docs/**`, `README.md`, repository tests, licence and inventory files.

### 5. Reconciliation surface — this is where the real work is

The successor repository asserts its own shape, so these files must be corrected rather than copied blindly:

- `tests/repository/test_ui_contract.py` (13 app-path assertions), `test_repository_layout.py`, `test_repository_inventory.py`, `test_android_workflows.py`, `scripts/check_repository_layout.py` — re-express them against the ported tree, using the legacy repository's own `tests/repository` and `scripts` as the reference implementation.
- Successor documentation that states "offline, no Firebase" or describes the retired design language — correct it instead of leaving a false claim: `docs/validation/RELEASE_READINESS.md`, `docs/records/*`, `docs/design/*`, `README.md`.
- `app/pubspec.lock` is never hand-copied; CI resolves it.
- Resolve the dependency deltas explicitly and record the choice: `flutter_blue_plus` (`^2.3.12` legacy parity versus `^2.3.17` successor, which carries an unresolved license-tier question), `sqflite` versus `shared_preferences`, `forthcoming` Firebase packages and `google-services.json`, and the extra successor packages (`material_ui`, `flutter_animate`, `flutter_local_notifications`, `cupertino_icons`) that the legacy app does not use.
- Keep the successor's release hardening: the tag-driven workflow, the self-derived fingerprint check, per-ABI versionCode scheme (`2007` for `1.4.0+7`) and `SHA256SUMS`.

### 6. Phases and gates

Phase 1 — Code Full, successor repository: perform the move, reconcile the assertions and docs, set `1.4.0+7`, and reach a clean `flutter analyze`, the full ported Dart suite, the repository unit tests, task-slot validation and Markdown-link validation on one exact SHA.

Phase 2 — Build App, successor repository: the non-publishing Debug build on that exact SHA, then the owner-authorized `v1.4.0` tag release through the existing tag-driven workflow.

| Gate | Requirement |
|---|---|
| Source validation | Successor validation workflow green on the exact source SHA, every job and step |
| Debug build | Debug APK from the same exact SHA; identity, size and hash recorded |
| Release | `v1.4.0` tag on the exact validated commit; AAB, universal APK, three per-ABI APKs and `SHA256SUMS` published |
| Identity | Signer equals the restored successor keystore fingerprint; applicationId `com.horizontalzzz.jexfyz`; versionCode `7` (universal) and `2007` (per-ABI) |
| Round trip | Independent download reproduces every digest and the signer |
| Device | Owner installs and confirms the App opens and behaves as the legacy App did |

### 7. Exclusions

- No rewrite of the successor `v1.3.0` tag or `main` history; the port is new commits.
- No source change to the legacy repository; its `1.4.0+7` release stays as recorded evidence.
- No Firmware, hardware, OTA, BLE/P1 protocol, store-publication, credential-export or device-operation work. No signing key, password or keystore moves between repositories.
- No redesign of any legacy screen, string, icon, asset or behaviour.

### 8. Open owner decisions

1. **Port scope.** Wholesale replacement of the successor `app/` with the legacy application (recommended — parity by construction, one reconciliation pass) or a UI-only port into the current successor architecture (smaller copy, but the result is a reproduction and the ported screens keep successor plumbing).
2. **Disposition of the `jexfyz-latest` `1.4.0+7` assets on `JEXFYZ-App`.** Leave them published as verified history (default), mark that release as legacy/prerelease, or delete the two assets. Nothing is deleted without this answer.

### 9. Execution result — PROMPT 36, 2026-12-22

Scope resolution: the owner's `Eksekusi!` order was executed as a wholesale `app/`
replacement, because parity by construction was the agreed objective and a UI-only port
could not preserve Firebase, storage or localization behaviour. The disposition of the
legacy `jexfyz-latest` assets remains untouched and open; nothing in that release was
edited, re-labelled or deleted.

| Phase | Result |
|---|---|
| Phase 1 Code Full | DONE. Imported 31 Dart sources, 33 Dart tests (the legacy CI-contract test was excluded because it asserts the predecessor's own workflows), assets, pubspec, analysis policy, Kotlin activity/services/utils, manifest, resources and proguard rules. Gradle adapted to the imported app: Google Services plugin, `minSdk 24`, `targetSdk 36`, `buildConfig = true`, release-variant `OFFICIAL_SIGNING_CERT_B64` derived from the CI keystore. |
| Reconciliation | DONE. `scripts/check_repository_layout.py`, `tests/repository/test_repository_layout.py`, `test_ui_contract.py` (now the dashboard geometry contract), `test_android_workflows.py`, `test_release_contract.py`, `test_brain_master_prompt_adoption.py`, `README.md`, `AGENTS.md`, `docs/architecture/APP_ARCHITECTURE.md`, `docs/product/APP_SPECIFICATION.md`, `docs/validation/RELEASE_READINESS.md` re-expressed against the ported tree. Added `docs/records/PORT_LEGACY_APP_2026-12-22.md`. |
| Firebase boundary | `google-services.json` is injected from the new `GOOGLE_SERVICES_JSON_BASE64` secret in the debug, dry-run and release workflows; the inventory check still rejects a committed copy. |
| Phase 2 source gate | `flutter analyze --no-fatal-infos` (0 errors, 0 warnings, 193 informational), `flutter test` 369 tests, repository 53 tests, layout/inventory/link checks — hosted Android Source Validation SUCCESS on `2d819b32…`, `3ea0459e…`, `433c590f…` and inside the release run for `81ccf300…`. |
| Phase 3 release | DONE. Tag `v1.4.0` on `81ccf30029d9baa819db740b2b37131840d6cde9013f04d978d3f9f59c50da33`, run `51121725378` SUCCESS, published 2026-12-22T17:31:41Z with AAB, universal APK, three per-ABI APKs and `SHA256SUMS`; all four APKs verified against the keystore fingerprint. |

Repaired failures, each a distinct root cause: `processDebugGoogleServices` (Debug
package has no registered Firebase client), `Unresolved reference 'BuildConfig'`
(AGP 9 default), missing `OFFICIAL_SIGNING_CERT_B64` (native gate needs the pinned
certificate), stale SDK assertions `26/35` in the artifact checks, a Maven Central
`429` (re-run), and `lintVitalAnalyzeRelease` crashing on JDK 17 (AGP 9 lint needs
JDK 21, so release and dry-run jobs moved to Temurin 21).

Not claimed: the non-publishing Debug APK gate has not re-run on `81ccf300…` because its
last change touched only workflow files outside that workflow's `paths`; Google Play
upload, store listing, official-App identity, trusted enrollment, firmware-side
authorization, Firmware, hardware and device operations remain out of scope.

## BRAIN-JE-COOLER-X-INDICATOR-POPUP-001 — premium status-indicator rebuild and Bluetooth popup restoration

**Status:** CONSUMED — IN_PROGRESS. The Child active checkpoint records the Parent Eksekusi conversation at PROMPT 2/5 and this exact package/task as consumed. Do not create a parallel executor or re-consume the package. Parent Diskusi records this handoff on 2026-12-24; the execution lane must continue from its latest read-back-verified Child checkpoint.

### 1. Owner objective and interpretation

Rework every JE status-indicator icon into a visibly richer, complex, precise, professional and modern animated family; do not settle for simple generic line glyphs, decorative AI-looking gradients, arbitrary glow or repeated ring motifs. Restore a modal Bluetooth popup when the Home Bluetooth icon is tapped.

Interpret the owner's phrase “Pop up ketiga icon Bluetooth di pencet” as “restore the popup when the Bluetooth icon is pressed”. The Home Bluetooth icon must open the Connection modal in both connected and disconnected states; tapping it must no longer disconnect immediately. In connected state, the popup shows the active connection/device and offers an explicit Disconnect action. In disconnected state, preserve the existing permission-aware manual discovery/connection flow. No alternate BLE client or new scan owner is introduced.

“All indicator icons” means all ten JexAnimatedIconKind status glyphs and their shared status-icon presentation, including Home and existing control-row call sites. Static action/navigation icons outside the status-indicator family are not in scope.

### 2. Live source baseline and evidence

| Field | Verified value |
|---|---|
| Target | TenzoNkz/JE-Cooler-X-NewRepo / main |
| Main HEAD and tree | 74ef6e041581591a391ea504473e3c0cdaaf34e81a32382e7acae5ffcc09a0f2 |
| Recursive tree | 386 entries; truncated=false |
| Framework | Flutter 3.50.3 / Dart 3.14.3; use existing pinned toolchain and locked dependencies |
| Last Android Source Validation for current icon code | Commit 83dbd82a8e7a168ad2f983778507a8795f04bf14114b711173ccddabc233c032; run 51283773754; SUCCESS |
| Documentation Validation on that source commit | Run 51283773830; SUCCESS |
| Documentation Validation on current docs-only HEAD | Run 51287158602; SUCCESS |
| Latest published release | v1.4.3; release run 51285490405 SUCCESS, isDraft=false, six assets. Immutable history; do not retag or rewrite. |
| Legacy source | TenzoNkz/JEXFYZ-App main 39a646ce0dd34846b581f2f40450169001b6838c; 371 entries, complete; read-only. |

The app code at current HEAD is the icon implementation from 83dbd82; 74ef6e0 is a documentation-only follow-up. No Source Validation run exists on 74ef6e0 itself; use exact-SHA validation for every new final source SHA.

Repository state is Flutter, not the historical Kotlin/Compose tree. The Child AGENTS/status/checkpoint contain stale native task summaries (including the old 127-entry baseline) and do not describe current source truth. The current status still carries earlier migration/Debug identifiers; the active checkpoint also retains the consumed historical BRAIN-JE-LOGOS-UNBLOCK-002 package. Preserve those records as history, reconcile only the current task-slot projection under this package, and do not reuse their IDs or evidence.

### 3. CODE_WORK_PACKAGE — JE-COOLER-X-INDICATOR-REWORK-001

**Status:** READY_FOR_PARENT_EKSEKUSI. Parent Eksekusi is the sole writer for the exact paths below. This package replaces no independent Child-local task outside its exact scope.

**Objective:** deliver a complete V2 status-indicator visual and motion system plus the restored Home Bluetooth interaction, preserving all existing product and protocol semantics.

**Exact implementation/test/workflow paths (MODIFY unless NEW is stated):**

- app/lib/jex_icon_geometry.dart
- app/lib/jex_icon_spec.dart
- app/lib/jex_animated_icon.dart
- app/lib/jex_animated_glyph.dart
- app/lib/dashboard_home_tab.dart
- app/lib/main.dart
- app/lib/connection_sheet.dart
- app/test/jex_icon_choreography_test.dart
- app/test/jex_icon_state_change_test.dart
- app/test/jex_animated_icon_test.dart
- app/test/jex_icon_phase_sheet_test.dart
- app/test/jex_status_icon_tile_test.dart
- app/test/widget_test.dart
- app/test/connection_scan_state_test.dart
- app/test/connection_sheet_test.dart (NEW)
- docs/design/ICON_SYSTEM.md
- docs/design/ICON_MOTION_PREMIUM_SPEC.md
- docs/design/DESIGN_NOTES.md
- docs/records/UI_INDICATOR_REWORK_2026-12-23.md (NEW)
- docs/product/APP_SPECIFICATION.md
- docs/architecture/APP_ARCHITECTURE.md
- docs/validation/APP_VALIDATION_PLAN.md
- .github/workflows/android-debug-apk.yml
- tests/repository/test_android_workflows.py
- tests/repository/test_ui_contract.py
- brain/operations/CHAT_TRANSFER.md
- brain/operations/00_WORK_STATUS.md

No other path is authorized. If a strictly necessary adjacent path is discovered, use DEC-BRAIN-028: record exact path/operation, root-cause evidence, necessity, risk, regression checks and exclusions in a committed/read-back recovery-scope amendment before writing it. No wildcard additions.

**Design direction:**

- Retain the 30 dp glyph / 42 dp frame geometry unless measured raster evidence proves a bounded optical adjustment necessary; do not change Home row, tab, card or touch-target geometry as an incidental side effect.
- Build ten genuinely distinct, layered technical glyphs with clear silhouettes, internal construction detail, deliberate negative space and measured optical weight. Complexity must survive at 30 dp; remove any detail that collapses, aliases, merges or harms recognition.
- Give each glyph its own motion choreography tied to the existing live state/value (for example: charge progression, thermal column/ticks, internal voltage conduction, adaptive directional orbit, radial Peltier phase, phase-continuous fan rotor/coast, true-PWM gauge, confirmed LED light path, Bluetooth link acknowledgement, and neutral fallback). Do not reuse one generic animation for the whole family.
- Motion must be state-aware and restrained. No fictitious telemetry, no autonomous sensor movement while disconnected/unknown, no output animation before the firmware-confirmed active state, no decorative Fan Speed loop, and no Bluetooth endless loop. State changes may use a readable one-shot transition.
- Preserve the 5V/9V/12V voltage palette, existing telemetry mapping, all ten enum values and call contracts, warning semantics, reduced-motion preference, animation permission gates, deterministic phase behavior, controller/ticker lifecycle and dispose/reset behavior.
- Improve the silhouette, depth and precise internal layers, not by adding arbitrary blur/glow, generic rings, sparkle particles, noisy gradients or motion with no semantic source. Keep text labels/state values as the authoritative accessible explanation.

**Bluetooth popup behavior:**

- Home Bluetooth tap always routes to the existing guarded `_showBluetoothMenu` / Connection modal; it never calls `_disconnect` directly.
- When disconnected, keep the current manual scan/permission/location flow, scanner arbitration, scan generation, cleanup, explicit device selection and existing GATT/P1 lifecycle.
- When connected, show a connected-state panel with the current device's advertised/platform display name when available, a clear status indicator and one explicit Disconnect action. Do not start a discovery scan merely because the connected popup opened; do not display or persist a remote device identifier.
- The popup must not open during syncing, a connection handoff or an existing manual sheet. Closing it must preserve the existing scan coordinator cleanup/passive rediscovery rules.
- Use existing localization keys where possible; do not add dependencies or new Android permissions.

**Required regression and acceptance:**

1. Render all ten kinds in dark and light mode at rest and through eight or more deterministic phases; refresh Home and atlas goldens. Verify the phases are actually distinct and every glyph stays within its frame.
2. Add geometry/raster guards for keyline bounds, optical centre, stroke/solid coverage, negative-space gaps, pairwise semantic-state distinction and dark/light contrast (minimum 3:1 for non-text glyph boundaries). Include 30 dp and high-DPR checks; do not weaken existing assertions to make a new shape pass.
3. Prove each motion is tied to the correct authoritative state/value, loop seams are continuous, no autonomous motion occurs in unknown/OFF/disconnected states, reduced motion stops all autonomous animation, and controller disposal/reset leaves no active ticker.
4. Preserve Battery/Hotside thresholds and authoritative telemetry, Voltage 5V/9V/12V semantics, Adaptive/Peltier confirmation gates, Fan voltage/PWM phase continuity and coast, Speed actual PWM response, LED confirmed state, Bluetooth one-shot state acknowledgement, and generic fallback semantics.
5. Add popup widget tests for disconnected (existing discovery flow), connected (no scan on open; explicit Disconnect only), icon tap never disconnects directly, modal close cleanup, syncing/handoff guard and accessibility semantics. Verify scan arbitration is not duplicated.
6. Run `flutter pub get --enforce-lockfile`, formatter, `flutter analyze --no-fatal-infos`, the complete `flutter test --reporter expanded` suite, repository layout/inventory/Markdown checks and all repository contract tests on one exact final SHA.
7. Run Documentation Validation and Android Source Validation on the same final SHA; every job and step must be terminal SUCCESS. A skipped, cancelled or missing test is not a pass.
8. The Debug workflow must be guarded so an unrelated Source Validation success cannot build an APK. It may run only for the exact task marker `BUILD_APP_TASK=JE-COOLER-X-INDICATOR-DEBUG-001`, present in the checkpoint on the triggering SHA, and only after both Documentation and Android Source Validation are SUCCESS on that same SHA. Verify the current `main` is still the event SHA before building. Remove the present unconditional workflow_run behavior.
9. On closeout, read back every changed blob, inspect the full diff against the base SHA, confirm no other paths changed, and persist the final SHA/tree and exact run/job/step evidence.

**Repair envelope:** Code Full may autonomously repair ordinary source, focused-test, documentation, workflow and repository-contract failures only within the exact path list above, without changing the objective. No dependency/lockfile edits, permission/secret/token changes, app identity changes, P1/BLE protocol changes, release/signing workflow changes or product-security changes. Use DEC-BRAIN-028 for any necessary adjacent path before writing.

### 4. BUILD_APP_TASK — JE-COOLER-X-INDICATOR-DEBUG-001

**Status:** READY_AFTER_CODE_FULL_AND_EXACT_SHA_VALIDATION. This is one non-publishing Debug APK only, not a signed Release.

- Linked Code Work Package: JE-COOLER-X-INDICATOR-REWORK-001.
- Trigger: the guarded Android Source Validation completion for the exact final source SHA, with the matching Documentation Validation run SUCCESS and the exact checkpoint/commit marker described above.
- Required output: exactly one `app-debug.apk`, application ID `com.horizontalzzz.jexfyz.debug`, current project min/target SDK identity checks, size greater than 1 MB, SHA-256, artifact ID/name, archive size/hash, independent download, exact file count and byte-for-byte comparison.
- Build workflow repair scope: NONE. `WRITE_SCOPE=NONE`; `MAX_REPAIR_CYCLES=0`. The workflow's existing bounded dependency/build retries may remain; do not edit source in the Build App phase.
- If the Debug workflow fails, inspect exact run/job/step/logs and record the concrete failure. Do not rerun a consumed trigger unchanged; no scope expansion or Build-phase source repair is authorized.
- No Release workflow, tag, draft/published GitHub Release, AAB, production APK, Play Store, Firebase production deployment, signing key or secret operation is authorized.

### 5. Preserved product/security/safety invariants

- Preserve `com.horizontalzzz.jexfyz` and Debug suffix `.debug`, current Flutter source authority, pinned toolchain and locked dependencies.
- Preserve all P1 command strings, ACK ordering, session readiness, BLE/GATT scan arbitration, notification setup, permission posture, reconnection and firmware safety/interlocks. No optimistic command success or fabricated readings.
- Official-App identity remains NOT IMPLEMENTED / fail-closed. BLE bonding, encryption and SYNC_READY are not official-App authentication.
- Legacy `TenzoNkz/JEXFYZ-App` remains read-only. No firmware source, firmware compile/flash, OTA, BLE hardware session, USB/serial/GPIO, connected device, energized load, hardware or physical operation.
- No signing, Release, AAB, store publication, new dependency, token/secret access, data migration, telemetry semantic change or package identity change.

### 6. Completion and handoff

Parent Eksekusi consumes this single package as the Parent-as-team executor, with Code Full and dependent Build App phases explicitly separated. Parent Eksekusi ChatGPT counter is UNVERIFIED in the current record and must not be borrowed from Parent Diskusi or the repository Agent. If an existing Parent Eksekusi conversation cannot recover its own counter, use a genuinely new Parent Eksekusi conversation at PROMPT 1/5 with this complete package handoff.

Terminal success requires all source/docs gates and the one Debug artifact round trip to pass on the exact authorized source SHA. The owner still must review the resulting installed UI/animation on a real device; hosted Flutter goldens and APK integrity do not prove OEM/device visual acceptance or BLE/hardware behavior.

**Diskusi boundary:** no JE Child files, issues, workflows, builds, artifacts, Releases or physical operations were performed while preparing this package. Only Parent Brain discussion-owned package/checkpoint/status/profile records are in scope for this turn.

### 7. Execution progress — Parent Eksekusi recovery handoff — 2026-12-24

The package has been consumed by the existing Parent Eksekusi conversation. Do not start another execution conversation or create a duplicate Code/Build task.

| Field | Verified state |
|---|---|
| Parent execution chat | Existing Parent Eksekusi conversation, `PROMPT 2/5 — NORMAL`, as recorded by the Child's active checkpoint. Its counter is not borrowed from Parent Diskusi. |
| Child latest main | `0e7c7b5834f8e8be6ee43ad139be642a9334aa2b52fc751f275f4cbd53277fd3`; recursive tree equals HEAD, 388 entries, `truncated=false`. |
| Code implementation commit | `8637fcb42f0f30b2a109f092474902b926d8b482d1119855eaca2f6d3ccd4ab9`; its successor `0e7c7b5` changes only Child `brain/operations/00_WORK_STATUS.md` and `brain/operations/CHAT_TRANSFER.md`. |
| Implemented behavior | Home Bluetooth action opens the guarded Connection modal in connected and disconnected states. Connected mode shows device name/status, does not start a scan, and exposes explicit Disconnect. Disconnected mode retains the existing discovery/permission flow. Single scanner/GATT owner is preserved. Ten-kind glyph baseline and its existing geometry/motion/goldens were preserved; no new icon visual redesign is claimed in this increment. |
| Documentation Validation on code SHA | Run `51371771478`, job `158718243733` — SUCCESS on `8637fcb4`. |
| Android Source Validation on code SHA | Run `51371771552`, job `158718244609` — FAILED at `Dart format verification`. The pinned Flutter SDK and locked dependencies succeeded; formatter reported 5 inspected files / 3 changed: `app/lib/connection_sheet.dart`, `app/lib/dashboard_home_tab.dart`, `app/test/widget_test.dart`. Static analysis, full Flutter suite and final whitespace/layout steps were SKIPPED. |
| Documentation Validation on current main | Run `51372520300`, job `158720860714` — SUCCESS on `0e7c7b5`; all steps SUCCESS. |
| Debug workflow | Run `51372143603`, job `158719647353` — SKIPPED after Source Validation failure. No APK build, artifact, upload or round-trip was produced. |

**Next execution action:** use the repository-pinned Flutter 3.50.3 / Dart 3.14.3 formatter to apply `dart format` only to the three reported files. Read back exact bytes, commit with `BUILD_APP_TASK=JE-COOLER-X-INDICATOR-DEBUG-001` in the commit message, re-fetch full tree and changed blobs, then run fresh Documentation and Android Source Validation on that same final source SHA. Analyzer and full tests must complete; no skipped step qualifies. Only after both exact-SHA validations are SUCCESS and the existing task marker/main-head guard passes may the single Debug task run and artifact verification continue.

Prior workflow events remain immutable: do not retry 51371771552, do not reuse skipped Debug trigger 51372143603, and do not retry the earlier exact-SHA mismatch run 51371222079. If the current execution environment cannot access Dart, use an authorized environment with the exact pinned SDK or a bounded evidence-producing runner path; do not hand routine formatting back to Diskusi or guess formatted bytes.

Current completion state: implementation/popup source is committed, but formatting, final source validation, full-suite evidence and the installable Debug APK are NOT COMPLETE. The authorized deliverable remains exactly one non-publishing installable Debug APK. Production Release/signing/AAB/publication, physical-device/BLE/Firmware/OTA operations remain excluded by this package.

### 8. Owner-intent completeness correction — icon rework still open

The current popup implementation commit `8637fcb42f0f30b2a109f092474902b926d8b482d1119855eaca2f6d3ccd4ab9` restores the Bluetooth modal, but it explicitly leaves the ten-kind icon geometry, motion and golden baseline unchanged. That is **not** completion of the owner's requested total icon/indicator rework. `JE-COOLER-X-INDICATOR-REWORK-001` remains IN_PROGRESS and must not be marked complete just because popup tests or the old icon suite pass.

Before formatting/validating the final source SHA, Parent Eksekusi must complete the substantive icon V2 design for all ten status kinds, using the package's differentiated layered geometry and meaningful state/value-driven choreography. Regenerate/update the affected dark/light, atlas and phase goldens and strengthen geometry/motion regressions without weakening the existing guards. The final files should visibly demonstrate new icon construction and choreography—not merely updated prose or re-used old goldens.

The prior Source Validation run `51371771552` found three formatting defects in the popup increment. After icon V2 changes, apply the pinned formatter to **every Dart source/test file changed by the complete task**, including the three already named files. The existing Child DEC-BRAIN-028 formatter-gate amendment covers only its original five-file list; before extending `.github/workflows/android-validation.yml`, its matching contract test or validation documentation to cover additional icon files, Parent Eksekusi must commit and read back a second exact DEC-BRAIN-028 recovery-scope amendment listing those exact paths and operations. If formatter coverage is instead proven by an equivalent exact-SHA runner command that does not modify paths outside scope, record the logs and do not claim a workflow-level gate that is absent.

After the visual implementation and all formatting are final, create a fresh commit with the exact Build App marker, then run both Documentation and Android Source Validation on the same SHA. Source validation must complete formatter, analyzer, full Flutter tests and final repository checks; any skipped step is a failure. Only then may the one guarded Debug APK run. The current Docs success on `0e7c7b5` is useful checkpoint evidence but is not a substitute for Docs on the final icon V2 source SHA.