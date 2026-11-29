# Cross-Repository Brain Adoption Matrix

Last reconciled: 2026-11-30 (Asia/Jakarta).

This matrix records verified adoption, not merely repository registration. "Integrated" means the global Brain pointer, operating model, shared memory/tool/bug duties and local navigation have been committed and read back. It does not mean every optional tool is installed or project-specific source code is shared.

| Body | Repository / branch | Pinned Brain policy revision | Validated governance/content commit | Latest documentation-maintenance validation commit | Governance / memory model | Shared bug/tool duty | Adoption status |
|---|---|---|---|---|---|---|---|
| JE X FYZ | [TenzoNkz/JEXFYZ-App](https://github.com/TenzoNkz/JEXFYZ-App) / main | `a4a96884bec9964010686cbc16d87afaac218c7e` | `79afa0ee66863045c617781d8b5e784d04b67aad` | `d2f14dd573821d15a7e16066be133a301544167d` | One conversation; Diskusi! + Eksekusi!; one unified execution task | Global bug/tool registries linked; applicability duties in Master Prompt and starter | INTEGRATED — DOCS CI SUCCESS |
| LOGOS S10 | [TenzoNkz/Logos-S10-App](https://github.com/TenzoNkz/Logos-S10-App) / main | `a4a96884bec9964010686cbc16d87afaac218c7e` | `a6067125a9495eef0bf5e426d8bb19146bfecd5a` | `b501ea140d90ef805b3703ea9c8e9e048222838e` | One conversation; Diskusi! + Eksekusi!; one unified execution task | Global bug/tool registries linked; JE-to-LOGOS reusable workflow crosswalk in SKILLS_INDEX | INTEGRATED — DOCS CI SUCCESS |

The validated governance/content commits above remain the Brain-policy adoption evidence. The later documentation-maintenance commits listed in the final table below are separate presentation/current-state improvements and do not change the adopted Brain policy pin.

## Exact validation evidence

| Body | Workflow run / job | Exact commit | Result | Executed evidence |
|---|---|---|---|---|
| JE X FYZ | [Run 46310241970](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/46310241970) / `141494757098` | `79afa0ee66863045c617781d8b5e784d04b67aad` | SUCCESS | Python 3.12.3; 19/19 Markdown checker tests; 65 tracked Markdown files checked with no broken local links or heading fragments. |
| LOGOS S10 | [Run 46310288786](https://github.com/TenzoNkz/Logos-S10-App/actions/runs/46310288786) / `141494908126` | `a6067125a9495eef0bf5e426d8bb19146bfecd5a` | SUCCESS | Python 3.12.3; 12/12 checker tests; 70 Markdown files validated; 76 tracked files passed inventory validation. |

## Integration boundaries

- No JE App or Firmware source was copied into LOGOS.
- JE retains its Flutter, ESP32-C3, BLE/P1, OTA, product and release contracts.
- LOGOS retains its Kotlin/Jetpack Compose App decision, ESP32-S3, Peltier, power, thermal, coolant, condensation, GPIO and ArduinoDroid constraints.
- LOGOS keeps its nine project-specific engineering skills and uses a documented crosswalk to mature reusable JE process skills.
- Flutter/Dart plugins and Flutter-only tools are not applicable to LOGOS's current Kotlin/Compose and ESP32-S3 architecture unless the owner approves a future architecture change.
- Tool registry entries are evaluations and source pins, not installation proof. No tool was installed or account permission granted by this migration.
- No shared bug was confirmed across the two bodies at the initial baseline; future findings must trigger the global applicability workflow.

## Remaining global limitations

- Cross-repository propagation is commit-based and explicitly verified. A Brain update does not automatically commit changes into another repository.
- New repositories still require registration, local policy adaptation, a pinned Brain revision and verified adoption.
- Each new bug/tool/standards update must be assessed against both bodies; `GLOBAL_REQUIRED` adoption is not closed until each compatible body records its implementation evidence or an evidence-backed blocker/`NOT_APPLICABLE` disposition.


## Live-load audit — 2026-11-30

- Brain-Memory live `main` HEAD inspected: `8712e69f134efbe581d38efb60fe047062f6d4dd`.
- JE X FYZ audit-start `main` HEAD before documentation tidy: `2e3b538e18dba5726e4e9686748fdd19a416daff`.
- LOGOS S10 audit-start `main` HEAD before documentation tidy: `687eecbb38845917f1aa707d3a16166490e6158d`.
- Both project pointers remain pinned to the adopted Brain policy revision `a4a96884bec9964010686cbc16d87afaac218c7e`. The three commits after that revision were reviewed. They reconcile adoption metadata/project snapshots and clarify in `SYNC_PROTOCOL.md` that metadata-only closeout commits do not change the adopted policy revision. No change was found in `MASTER_BRAIN.md`, `OPERATING_MODEL.md`, `MEMORY_INDEX.md`, the shared bug register, tool/plugin registry or shared engineering standards. The adopted policy pin therefore remains `a4a...`; each interaction must still inspect live Brain `main`.
- Current adoption remains INTEGRATED for both bodies: one continuing conversation, two modes, one unified execution slot, global registries linked, exact content validation recorded. No automatic synchronization is implemented.
- Documentation gaps FIND-BRAIN-007, FIND-BRAIN-008 and FIND-BRAIN-009 were remediated in the documentation tidy pass; each resolution is recorded in FINDINGS_LOG.md.
- Shared bug registry: no cross-project defect confirmed at this audit. Tool registry: no `GLOBAL_REQUIRED` install; installation/runtime claims remain NOT VERIFIED where stated.
- Follow-up disposition: the documentation-only remediation is COMPLETED in both project bodies. No App/Firmware source or physical/production operation was changed; no execution task is READY.


## Latest documentation-maintenance validation — 2026-11-30

| Body | Workflow run / job | Exact final documentation SHA | Result | Executed evidence |
|---|---|---|---|---|
| JE X FYZ | [Run 46312822004](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/46312822004) / `141502871327` | `d2f14dd573821d15a7e16066be133a301544167d` | SUCCESS | Python 3.12.3; 19/19 checker tests; 65 tracked Markdown files checked with no broken local links or heading fragments. |
| LOGOS S10 | [Run 46312828458](https://github.com/TenzoNkz/Logos-S10-App/actions/runs/46312828458) / `141502891460` | `b501ea140d90ef805b3703ea9c8e9e048222838e` | SUCCESS | Python 3.12.3; 12/12 checker tests; 70 Markdown files checked; inventory matched 76 tracked files. |

Both latest validation runs checked out the exact final documentation-maintenance commit in their respective repositories. These are documentation checks, not App/Firmware builds or physical validation.


## Status-marker closeout commits

The following commits update only the event-driven per-interaction status markers after the validated documentation commits. The respective Documentation Validation workflows exclude status-only paths, so these markers are not represented as separately validated by those runs.

| Body | Status-only closeout commit | File | Validation disposition |
|---|---|---|---|
| JE X FYZ | `f9e8d416d7fb8f4158eece53e93ee35533cee0c4` | `00_WORK_STATUS.md` | NOT RUN by path filter; documentation content validation remains tied to `d2f14dd573821d15a7e16066be133a301544167d` |
| LOGOS S10 | `80b5d1289cdc58c9d65799b103f2350d26e9a0b9` | `00_WORK_STATUS.md` | NOT RUN by path filter; documentation content validation remains tied to `b501ea140d90ef805b3703ea9c8e9e048222838e` |
