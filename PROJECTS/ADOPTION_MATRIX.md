# Cross-Repository Brain Adoption Matrix

Last reconciled: 2026-11-30 (Asia/Jakarta).

This matrix records verified adoption, not merely repository registration. "Integrated" means the global Brain pointer, operating model, shared memory/tool/bug duties and local navigation have been committed and read back. It does not mean every optional tool is installed or project-specific source code is shared.

| Body | Repository / branch | Pinned Brain policy revision | Validated governance/content commit | Latest status-only main HEAD | Governance / memory model | Shared bug/tool duty | Adoption status |
|---|---|---|---|---|---|---|---|
| JE X FYZ | [TenzoNkz/JEXFYZ-App](https://github.com/TenzoNkz/JEXFYZ-App) / main | `a4a96884bec9964010686cbc16d87afaac218c7e` | `79afa0ee66863045c617781d8b5e784d04b67aad` | `2e3b538e18dba5726e4e9686748fdd19a416daff` | One conversation; Diskusi! + Eksekusi!; one unified execution task | Global bug/tool registries linked; applicability duties in Master Prompt and starter | INTEGRATED — DOCS CI SUCCESS |
| LOGOS S10 | [TenzoNkz/Logos-S10-App](https://github.com/TenzoNkz/Logos-S10-App) / main | `a4a96884bec9964010686cbc16d87afaac218c7e` | `a6067125a9495eef0bf5e426d8bb19146bfecd5a` | `687eecbb38845917f1aa707d3a16166490e6158d` | One conversation; Diskusi! + Eksekusi!; one unified execution task | Global bug/tool registries linked; JE-to-LOGOS reusable workflow crosswalk in SKILLS_INDEX | INTEGRATED — DOCS CI SUCCESS |

Status-only commits update the event-driven status marker after the validated content commit. The documentation workflows exclude `00_WORK_STATUS.md`-only changes, so the exact-SHA results below remain tied to the validated governance/content commits.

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
