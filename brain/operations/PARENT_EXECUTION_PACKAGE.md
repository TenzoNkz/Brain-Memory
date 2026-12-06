# Parent Execution Package — BRAIN-JE-LOGOS-CLEAR-001

Status: READY_FOR_PARENT_EKSEKUSI
Owner decision: DEC-BRAIN-023 — 2026-12-07 (Asia/Jakarta)
Designated executor: the existing Parent Eksekusi! conversation. Continue that conversation; this is not a new chat and does not reset its counter.
Owner target: clear all actionable JE and LOGOS software/App/build items on 2026-12-07 (Asia/Jakarta). This is a target, not a promise; report hard blockers immediately and never bypass a gate to meet the date.

Prepared Brain-Memory governance base before package/status pin updates: main b4dc737ef404f7c80f61e16ab69eba4d4ae6875f; recursive tree 2139c7e69a9fa57f2705ac5c51c4ede5cba86f1b; 157 entries; truncated=false. This is a baseline reference, not the latest final handoff commit. Parent Eksekusi must still re-fetch main/tree before consuming this package.

## Objective

Close the outstanding software/App/build issues for JE X FYZ and LOGOS S10 from Parent Eksekusi. JE requires a fresh Debug APK task/build/QC/artifact verification, then the existing separately authorized signed GitHub Release if every prerequisite passes. LOGOS already has a completed, verified Debug APK; confirm exact App-source parity and preserve that completion rather than rebuilding unnecessarily. Reconcile authoritative status and record all unresolved Firmware/hardware/physical items as blocked with exact evidence needed.

## Baselines and verified evidence

### JE X FYZ — TenzoNkz/JEXFYZ-App, branch main

- Current main: 0697991672d0fad8aa86fc3f3bab486c5c70858f; recursive tree 406a78846898b252ef5d5f2b41824190b38b20a6; 348 entries; truncated=false.
- Parser fix commit title: fix(ci): extract descriptive Debug task packet headings. The Debug Build parser now accepts the canonical descriptive suffix by exact task-ID delimiter matching, emits a clear missing-packet error, and has executable Bash extractor regression coverage.
- Documentation Validation: run 47677941977 / job 146171998140 — SUCCESS on exact main SHA above.
- Flutter Source Validation: run 47677942097 / job 146171998396 — SUCCESS on exact main SHA above.
- Push-triggered Debug Build run 47677941966 — SKIPPED by design on ordinary push; this is not a failure and produced no APK.
- Historical Build App task JE-DEBUG-APK-LATEST-001 and issue #52 are consumed/blocked history. Issue #52 remains OPEN but its event is consumed. Do not reopen/retry it or reuse its task ID.
- No APK/artifact exists for JE's current parser-fix commit. Create JE-DEBUG-APK-LATEST-002 with exact source SHA above and recomputed exact recursive source tree SHA. Re-fetch the workflow and active checkpoint to establish current packet schema, trigger title/marker, owner guard and dispatch support.

### LOGOS S10 — TenzoNkz/Logos-S10-App, branch main

- Current main: fe108cd35003c4ce2c38977884bdbca43a57ad20; recursive tree 5baa3a95ca36409149e26c01940f1d0dbe17c833; 279 entries; truncated=false.
- Build App task LOGOS-APP-DEBUG-BUILD-004 is COMPLETED. Build run 47372455755 / job 145178660420 — SUCCESS.
- Artifact ID 15860161922, name logos-s10-ultra-debug-apk, unexpired at handoff preparation. GitHub reports artifact ZIP size 79,119,420 bytes. The inner APK evidence is 157,838,350 bytes and SHA-256 8a4ab4a7dd243310a5be863150494e61f9e12571e6ee66d7ae2e67d57a461feb. Do not confuse ZIP archive bytes with APK payload bytes.
- Flutter Source Validation: run 47576846232 / job 145852010789 — SUCCESS on implementation SHA 585e38054d376a041055c3c308b493e260e2d6e3. Final Documentation Validation: run 47577107679 / job 145852855537 — SUCCESS on current main fe108cd35003c4ce2c38977884bdbca43a57ad20.
- Verify no app/** or Android build-input changes occurred after the APK's validated source. If parity holds, retain task 004 as COMPLETED; do not create another LOGOS task or dispatch a duplicate build.
- No approved LOGOS Release workflow or owner Release authorization exists. Do not create a workflow, trigger or publish a LOGOS Release.

## Exact repository write allowlist

Read-only inspection may cover full recursive repositories and relevant callers/configuration. All writes must be within these exact repository/path/operation entries:

### Parent — TenzoNkz/Brain-Memory

- MODIFY brain/operations/CHAT_TRANSFER.md — active Parent Eksekusi checkpoint region and bounded Parent Diskusi save-state region only; preserve historical records and markers.
- MODIFY brain/operations/00_WORK_STATUS.md — current status projection only; preserve historical records below the current snapshot.
- MODIFY brain/registries/projects/ADOPTION_MATRIX.md — current evidence-backed JE/LOGOS adoption status.
- MODIFY brain/registries/projects/JE_X_FYZ.md — current JE software/build/release status and unresolved blockers only.
- MODIFY brain/registries/projects/LOGOS_S10.md — current LOGOS App/build status and Hardware/Firmware/physical blockers only.

### JE — TenzoNkz/JEXFYZ-App

- MODIFY brain/operations/CHAT_TRANSFER.md — active task slot and current BUILD_APP_TASK packet; preserve task 001 and consumed trigger history verbatim.
- MODIFY brain/operations/00_WORK_STATUS.md — current status projection.
- MODIFY brain/registries/problems/records/JE-PROBLEM-DEBUG-BUILD-STATUS-ROW-001.md — mark resolved only after task 002 build/QC and artifact acceptance pass; otherwise keep exact blocker.
- MODIFY brain/registries/problems/INDEX.md — reconcile to the canonical problem record.
- CONDITIONAL MODIFY .github/workflows/jexfyz-app-debug-build.yml — only if a real task-002 failing run/job/step proves a task-relevant preflight/build blocker.
- CONDITIONAL MODIFY tests/repository/test_je_app_workflow_contract.py — add regression test for any such in-scope repair.
- Conditional workflow repair scope is limited to those two paths, with task-specific WRITE_OBJECTIVE, exact WRITE_SCOPE and max 3 repair cycles. No Dart/App feature changes, dependency/lockfile changes, Android signing, production Release workflow, permissions or secret changes.

### LOGOS — TenzoNkz/Logos-S10-App

- MODIFY brain/operations/CHAT_TRANSFER.md — current task/evidence closeout note and explicit remaining blockers only; preserve task 004 and old history.
- MODIFY brain/operations/00_WORK_STATUS.md — current status projection.
- No App/Firmware source, tests, dependency, lockfile, Android runner or workflow writes are authorized.

## Execution order

1. Preflight the latest live main HEADs, full recursive trees (must be truncated=false), task slots, target file blobs, issues, workflow runs/jobs and artifacts for all three repositories. Reconcile only metadata-only drift in the two mandatory Parent persistence paths; stop for material source/task drift.
2. Verify JE main SHA 0697991672d0fad8aa86fc3f3bab486c5c70858f and API-backed terminal SUCCESS for both Docs run 47677941977/job 146171998140 and Source run 47677942097/job 146171998396. Confirm they both validate that exact SHA. Recompute the exact recursive Git tree SHA; never copy an unverified/stale tree id.
3. Create JE Build App task JE-DEBUG-APK-LATEST-002 with exact source SHA/tree, Docs+Source validation provenance, expected Debug APK path/package identity, owner trigger title/body/marker copied from the current workflow, full formatter/analyzer/test/build/APK/QC/artifact acceptance, exclusions and stop conditions. Set the canonical task slot to this one task; old task 001 remains immutable and consumed.
4. Task 002 repair contract: WRITE_OBJECTIVE = minimum evidence-led repair for a demonstrated task-relevant Debug Build preflight/build-contract defect only; WRITE_SCOPE = MODIFY .github/workflows/jexfyz-app-debug-build.yml; MODIFY tests/repository/test_je_app_workflow_contract.py; MAX_REPAIR_CYCLES=3; REPAIR_RETRY_ENABLED=NO while READY and may become YES only after a real failing run/job/step while IN_PROGRESS; unique task-002 repair marker. Do not widen these scopes or touch App product code/dependencies.
5. The live Debug workflow supports owner-only workflow_dispatch with exact inputs task_id and expected_source_sha; its guard requires github.actor == github.repository_owner. Prefer this route to avoid another duplicate issue because #52 remains OPEN with its original event consumed. Dispatch on main using task_id=JE-DEBUG-APK-LATEST-002 and expected_source_sha=the exact validated SHA. Do not trigger or reopen #52. Do not create a second Debug issue unless workflow_dispatch is unavailable at execution and the owner issue route is confirmed to be the only valid route; any such issue must use title JE X FYZ — EKSEKUSI BUILD APP DEBUG TRIGGER, marker JEXFYZ_APP_DEBUG_BUILD_V1, exact task ID and exact source SHA.
6. Execute Debug Build/QC. Diagnose any failing run from its actual logs. Repair only under the task-002 exact scope and retry cap; run exact-SHA Source Validation as required before packaging. Verify APK application ID/package/version, debug signature/flags, exactly one non-empty APK artifact, payload size, SHA-256 and complete byte-for-byte download round-trip. A missing artifact is not completion.
7. Only after JE Debug artifact/QC fully passes, use the pre-existing owner authorization recorded 2026-12-06 to update the existing jexfyz-latest GitHub Release (Release ID 403010611) through the current signed Release workflow. Re-fetch .github/workflows/jexfyz-app-build-trigger.yml; verify exact owner issue title/marker/payload and required secret-presence gates. Search for duplicate OPEN Release triggers first; create one fresh owner-authored Release issue only when all Debug prerequisites are complete. Verify signed APK + matching source archive, certificate fingerprint, V1/V2/V3 signature checks, tag/source SHA and downloaded asset hashes. This authorizes updating that GitHub Release only, not Play Store/Firebase upload. Never read or expose secret values. If signing secrets are missing or a gate fails, stop and record WAITING_OWNER/BLOCKED.
8. Audit LOGOS task 004: verify current artifact 15860161922 is still unexpired, check the recorded run/job and prior APK size/SHA/round-trip evidence, compare App source/build-input changes from validated source commit to current main. If App inputs are unchanged, preserve COMPLETED and do not rebuild. If drift is discovered, stop and report the exact diff; do not invent a replacement task in this package.
9. Reconcile the JE/LOGOS work status, problem memory and Parent project/adoption registries within the exact allowlist. Read back every changed blob, confirm exact changed-path diff, validate links/inventory/contracts and check all refs. Preserve historical task/issues/runs/releases.
10. Close only validated software/build work. List Firmware, hardware identity, display/touch interfaces, electrical, thermal, hydraulic, condensation, device communication and physical acceptance separately as BLOCKED/WAITING_OWNER with the exact datasheet/board/module identity/measurement/bench evidence required. No firmware compilation/flashing, OTA/BLE/P1, device/serial/GPIO or load energization is authorized.

## Acceptance report

- JE parser/code: exact source SHA and tree, changed paths, regression tests, exact-SHA Docs and Source terminal SUCCESS with run/job IDs.
- JE Debug Build: task 002, trigger issue or dispatch inputs, terminal build run/job, expected APK identity/version, artifact ID/name, exactly one file, payload size/SHA-256 and downloaded bytes equal original.
- JE Release: only if passed; existing Release ID, tag/source SHA, signed asset names/sizes/hashes, certificate/signature gate results and downloaded hash equality. Otherwise precise WAITING_OWNER/BLOCKED reason, no claim of release.
- LOGOS: task 004 COMPLETED, current App-source parity, artifact ID/expiry state, successful build run/job and APK size/SHA/round-trip proof. No duplicate build.
- Parent: exact changed-path list, all blob read-back SHAs, refs/trees, updated project status and checkpoint.
- Use distinct states: RESOLVED_VERIFIED, BLOCKED, WAITING_OWNER, NOT_RUN, SKIPPED and FAILED. An ordinary-push SKIPPED Build workflow is expected no-op, not an APK. Never state both repositories are wholly clear while any required build/release/software gate remains unresolved or physical work is unverified.

## Stop conditions

- Any non-reconcilable change to a live repository head, task slot, exact blob or workflow contract.
- Docs/Source Validation is not terminal SUCCESS on the exact JE task source SHA.
- Trigger issue author/title/marker/task/source does not match live workflow exactly or workflow dispatch inputs are unsupported.
- Any required path is outside the allowlist; repair requires more than 3 cycles; missing exact failing run/job/step; source validation/build SHA mismatch; artifact count/identity/hash/round-trip failure.
- JE signing secrets are absent, certificate/tag/asset validation fails, or a permission/security/secret modification would be required.
- Any task would require unverified physical, electrical, thermal, hydraulic, Firmware, BLE/P1, OTA, serial/GPIO, device or energized-load operations.

## Mandatory persistence

- Every Parent Eksekusi response updates and reads back brain/operations/CHAT_TRANSFER.md active execution checkpoint and brain/operations/00_WORK_STATUS.md current status.
- Preserve Parent Diskusi PROMPT 8/10 WARNING. Parent Eksekusi is its own continuing conversation, currently PROMPT 1/10; next user message there is PROMPT 2/10.
- Close the package only after exact HEAD/tree, exact changed-path diff, blob read-back, exact-SHA CI, build/artifact/release evidence and explicit remaining blockers are durably recorded.

This package is a narrow owner-approved Parent Eksekusi exception under DEC-BRAIN-023. It overrides ordinary role routing only for this package, not for future Build App or Release work.
