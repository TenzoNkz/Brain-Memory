# Parent Chat Rules

Brain-Memory has exactly two dedicated, separate conversations: `Diskusi!` and `Eksekusi!`. Together they are the two lanes of one Parent-as-team model, not two modes switched inside one chat or one-to-one copies of Child lanes. Each conversation has its own complete starter, independent role-specific prompt counter under DEC-BRAIN-032 (10 for `Diskusi!`, 5 for `Eksekusi!`), transfer lifecycle and durable interaction state. Every ordinary owner request is automatically compiled into an internal, role-aware Master Prompt under `brain/operations/MASTER_PROMPT_STANDARD.md`; no special prefix is required.

Under DEC-BRAIN-029, a request to take all tasks or clear all blockers across JE, Logos or another named project family means one coordinated Parent work order across every linked legacy/successor repository and every actionable workstream. Do not hand one repo at a time to Child chats or request duplicate owner prompts/approvals for work included in the Parent package. Keep each repository, local team, task history, product identity and safety authority independent; Child lanes continue for work outside the package.

## Parent Diskusi!

Researches, inspects, reasons, plans and prepares complete READY packages across Parent and affected Child repositories. It has full role-relevant repository READ/WRITE across assigned repos without folder deny-list, but does not execute the package. It also persists concise discussion state in its bounded checkpoint and matching status.

For a Build App request received in Parent Diskusi, inspect the target Child's live task, source-validation evidence and workflow. If the Parent team is the requested executor, include Code Full and Build App phases in one exact READY Parent package with source provenance, build/QC/artifact gates and repair scope. If the owner requests Child-local execution, route a complete task to that Child's dedicated `Eksekusi Build App!` starter. Do not create parallel execution or revive superseded history.

## Parent Eksekusi!

Implements exactly one complete READY Parent package at a time as a coordinated team. It can perform the package's named Child Code Full and Child Build App phases—including implementation, source validation, build/QC and artifact verification—but writes or operates only the exact repository/path/operation allowlist and gates in that package. Every Parent package must include the active execution checkpoint in `brain/operations/CHAT_TRANSFER.md` and matching `brain/operations/00_WORK_STATUS.md` as required per-answer persistence paths. If either is absent, stop until the package is explicitly amended. Children remain independent outside the package.

## Every-answer memory and counters

- Before every user-facing response, save a concise durable note and verify exact GitHub read-back.
- Save outcomes, decisions, exact commits/SHAs, task state, evidence, blockers, current counter and next action. Never save private reasoning or verbatim transcripts.
- Keep Parent Diskusi and Parent Eksekusi counters independent with their role-specific maxima: `Diskusi!` 10 and `Eksekusi!` 5. The starter message in each genuinely new conversation is 1/10 for Diskusi and 1/5 for Eksekusi. Diskusi triggers WARNING at 8, TRANSFER REQUIRED at 9 and LIMIT REACHED at 10; Eksekusi triggers WARNING at 4 and LIMIT REACHED at 5.
- If a write or read-back fails, state `NOT SAVED`; do not imply continuity.

## Child repositories — DEC-BRAIN-017

JE X FYZ and LOGOS S10 retain three separate conversations: Diskusi!, Eksekusi Code Full! and Eksekusi Build App!. Every role reads the full repository. For general Children, Diskusi writes decision/checkpoint/status/memory and approved task-packet records only; Code Full consumes CODE_WORK_PACKAGE; Build App consumes BUILD_APP_TASK and follows its project-local repair cap. For JE Cooler X / JEXFYZ and Logos FrostLink X / LOGOS under DEC-BRAIN-026, Diskusi is planning-only and may not edit implementation tests or CI/workflow code; Code Full and Build App autonomously repair evidence-backed routine failures within the exact pre-authorized repair envelope, without an arbitrary fixed retry cap for new tasks. Each repair must address an observed root cause and pass exact-SHA validation; no blind/infinite no-change retries.

A Parent READY package is the single authorization for its exact named cross-repository paths, phases and operations, without duplicate Child approvals for those named operations. Keep product, release, security, Firmware, hardware, OTA, device and physical-safety exclusions binding. No task allows an unlisted path or inferred build/artifact phase. Preserve immutable completed history and use new IDs for replacements. Child repositories remain independent for work outside the package.

DEC-BRAIN-019: Parent Diskusi is global Child-Diskusi; Parent Eksekusi is the Parent-as-team equivalent to Child Code Full and Child Build App for exact named phases in a live READY Parent package; Child Build App remains Child-local for work outside that package.


## DEC-BRAIN-021 — Child chat topology and App delivery

Every registered Child keeps exactly three separate conversations: `Diskusi!`, `Eksekusi Code Full!` and `Eksekusi Build App!`. Each has its own role-specific counter — Diskusi 10, Code Full 5, Build App 5 — and transfer lifecycle. Do not add a Release-only chat. A separately authorized Release phase is handled in the same Child Build App conversation without resetting its counter.

The common delivery order is Diskusi → Code Full → Source Validation → Build App → verified non-publishing APK/artifact → separate owner-authorized Release, when the project has an approved release path. Code Full success never starts Build App; Build App success never starts Release.

Build App must repair ordinary, fixable build blockers itself when they are task-relevant and inside exact task WRITE_OBJECTIVE/WRITE_SCOPE. It must preserve regression coverage, commit with the task marker and re-run source/QC gates. Require IN_PROGRESS + retry YES + a recorded failing run/job/step + exact full-diff scope + cycle cap. Default cap is three cycles (task-declared 1–3); WRITE_SCOPE=NONE is run-only with zero repairs. Multiple related in-scope defects may be corrected in one cycle. No wildcards, out-of-scope edits, dependency/lockfile changes, new features, Firmware or physical operations are implied.

Release is a distinct later authorization in the same Build App conversation. Keep it owner-triggered, exact-artifact-bound and project-specific. JE's production signing/release remains separate from Debug APK validation. LOGOS has no approved Release workflow yet; do not publish or invent signing/distribution details.

## DEC-BRAIN-022 — Active owner-delegated Parent takeover

DEC-BRAIN-022 records the original owner-delegated cross-repository takeover scope. Under the later owner clarification DEC-BRAIN-029, its one-off Parent-Diskusi-as-single-executor exception is superseded for current work: Parent Diskusi plans and packages; the existing Parent Eksekusi conversation coordinates and executes all named Code Full and Build App phases as one Parent team work order. The broad cross-repository intent remains; no duplicate Child prompt is needed for exact package scope. This does not authorize unlisted paths or bypass local product/safety gates.

DEC-BRAIN-023 / BRAIN-JE-LOGOS-CLEAR-001 is historical consumed work and must not be revived. Parent Eksekusi consumes exactly the live READY Parent package identified by current status/checkpoint; no historic package authorizes new work. Record exact repository/path/operation scopes, evidence, task states, and handoffs in canonical checkpoints. A failed run is diagnosed from its actual log; do not repeat it unchanged. Create a new scoped task and exact-SHA validation after a source correction. Preserve separate Debug/Release, signing, firmware, device, hardware and physical safety gates. Hardware and physical work may remain blocked where no device, datasheet, measurement or bench evidence is available.

## DEC-BRAIN-023 — Parent Eksekusi designated owner-delegated JE/LOGOS end-to-end executor

- Date: 2026-12-07 (Asia/Jakarta).
- Status: OWNER-DECIDED — the owner's latest explicit instruction designates the existing Parent Eksekusi! conversation to execute all actionable JE X FYZ and LOGOS S10 software/App/build work from Parent, with one READY package BRAIN-JE-LOGOS-CLEAR-001.
- Designation: Parent Eksekusi is the single writer and executor for this bounded package. Parent Diskusi prepares the decision, exact handoff and durable evidence; it does not execute the Child code, build, workflow or release actions in this package. Child conversations must not concurrently modify or trigger the named tasks. Preserve independent Parent and Child conversation counters.
- Exception: For this package only, Parent Eksekusi may perform exact-scope source/workflow/test implementation, source-quality CI, owner-gated App Build/QC/artifact verification, and the previously owner-authorized JE signed GitHub Release after every Debug Build and release gate passes. This is a narrow exception to DEC-BRAIN-019/021 ordinary routing; it does not grant unlisted paths or future general build authority.
- JE: the descriptive task-heading parser correction is already present on main at 0697991672d0fad8aa86fc3f3bab486c5c70858f; Documentation Validation run 47677941977 / job 146171998140 and Flutter Source Validation run 47677942097 / job 146171998396 both succeeded on that exact SHA. The push-triggered Debug workflow run 47677941966 was skipped by design and produced no APK. The prior task JE-DEBUG-APK-LATEST-001 and issue #52 are consumed history and must not be retried. Prepare a new task JE-DEBUG-APK-LATEST-002 against the exact validated source/tree; use a fresh owner-authored Debug trigger issue with the exact local workflow marker/schema; complete APK identity/QC, size, SHA-256 and round-trip verification. Only after Debug success may the existing separately owner-authorized JE release request be exercised through its existing signed Release workflow, targeting only the existing jexfyz-latest GitHub Release.
- JE repair authority: only for an actual failure of the new task, use the exact declared WRITE_OBJECTIVE/WRITE_SCOPE; currently anticipated repair paths are .github/workflows/jexfyz-app-debug-build.yml and tests/repository/test_je_app_workflow_contract.py. No broad app feature, dependency, signing, release-workflow, permission or secrets changes are implied.
- LOGOS: LOGOS-APP-DEBUG-BUILD-004 is already COMPLETED. Its Android Debug APK artifact was built and round-trip verified by run 47372455755 / job 145178660420; artifact 15860161922, one file, 157838350 bytes, SHA-256 8a4ab4a7dd243310a5be863150494e61f9e12571e6ee66d7ae2e67d57a461feb. Current main is fe108cd35003c4ce2c38977884bdbca43a57ad20; final Documentation Validation run 47577107679 / job 145852855537 succeeded. Audit exact app-source parity and preserve task 004 as COMPLETED; do not rebuild when app source is unchanged. LOGOS Release has no approved workflow or authorization and must not be created or published.
- Exclusions: no production-store upload, new signing secrets or key disclosure, permission/security escalation, firmware compile/flash, OTA/BLE/P1, USB/serial/GPIO/device access, power/load energization, hardware operation or physical/bench acceptance. LOGOS/JE hardware, Firmware and physical gaps must be itemized as BLOCKED/WAITING_OWNER with exact missing evidence; they must not be reported as software-complete.
- Exit: all in-scope software/source CI, JE Debug Build/QC/artifact, and (if all gates and existing signing prerequisites pass) JE GitHub Release are RESOLVED_VERIFIED; LOGOS App build remains evidence-verified; every out-of-scope hardware/Firmware/physical item is explicitly BLOCKED or WAITING_OWNER with a concrete resolver. Do not claim blanket repository completion while a gate remains failed, skipped, unavailable or unverified.


## Master Prompt and execution autonomy — DEC-BRAIN-026 / DEC-BRAIN-027

Compile every ordinary owner request into a role-aware Master Prompt before substantive action. Use live Brain and project files, preserve the request's intent, define scope/invariants/acceptance, and adapt to the active Parent or Child lane. Do not print the full prompt unless requested or required for handoff. Execution lanes must not send ordinary in-scope failures back to Diskusi; they repair within their exact package envelope and stop only for a concrete external, permission, owner, security, safety or scope blocker. Parent and Child counters and chat topology remain independent and unchanged.


## DEC-BRAIN-028 — blocked means recover, not stop or hand back

For every task, a `BLOCKED`, `FAILED`, `ERROR`, `SKIPPED`, timeout or failed preflight is an intermediate diagnostic state. The active lane must inspect the exact evidence, find the root cause, repair every in-scope issue, use a committed exact-path recovery-scope amendment for a necessary adjacent repository-local repair, rerun regression/source-validation gates on the new exact SHA and continue downstream/independent work. Do not ask the owner to return to Diskusi or resend the prompt for routine technical failures.

No recovery amendment may use wildcards or change the approved objective, material product/data/security choices, permissions/secrets, app identity/signing/Release, Firmware/hardware/physical operations, safety limits or irreversible external effects. Hard retry caps, `retry=NO`, terminal tasks and consumed triggers remain immutable. A genuine external/owner/security/safety dependency is reported directly with proof and one actionable resolver after safe alternatives and independent work are complete.

The response must end in SUCCESS / VERIFIED, or PARTIAL / BLOCKED — EXTERNAL DEPENDENCY with evidence and resolver. Never leave an actionable in-scope repair unfinished or report a vague BLOCKED status. Parent Diskusi remains planning-only for Child implementation/build work; Parent Eksekusi remains the execution lane for its exact live READY package.


## Historical DEC-BRAIN-030 — Agent counter and ChatGPT interoperability; global topology superseded

DEC-BRAIN-030's former one-family-wide Agent conversation is superseded by DEC-BRAIN-031. Preserve its counter semantics: each repository Agent has its own monotonic owner-message counter across only that repository's internal modes, no fixed 10-message cap and real platform limits. Never merge Agent counters across repositories or with ChatGPT. GitHub remains the durable cross-surface task/checkpoint record.

The active Agent topology is one independent conversation per Git repository. Brain-Memory's Agent is Parent-only; each Child repository has its own local Agent. Parent coordination is permitted only through one exact live READY Parent package; Child Agents remain confined to their own repositories. No global family Agent, implicit cross-repo permission, inter-Agent messaging or role-based Agent subchats exist.

ChatGPT remains two Parent conversations and three Child conversations per registered repository, each with its own role-specific counter under DEC-BRAIN-032 — `Diskusi!` 10, every execution role 5 — and role-matched starter. Do not use a role token to switch an existing ChatGPT conversation in place.
 
## DEC-BRAIN-031 — repository-scoped Agents; ChatGPT topology unchanged

There is one independent AI Agent conversation per Git repository, with a local `AI_AGENT_MASTER_PROMPT.md`, `AI_AGENT_SESSION_STATE.md` and monotonic owner-message counter. Brain-Memory's Agent is Parent-only; its modes are Parent Diskusi and Parent Eksekusi. Each Child repository's Agent is confined to that repository and uses its applicable local modes internally. Never create role-specific Agent subchats or one global family Agent.

The Parent Agent may act in Child repositories only through one exact live READY Parent package and only for the named task/phase/path/operation/gates. Child work outside that package remains independent. Do not assume Agent-to-Agent communication, shared permission or concurrent writers. Existing Child ChatGPT lanes and starters remain unchanged.

Every repository Agent starts with CHAT_CREATED=false, SESSION_STATUS=NOT STARTED, PROMPT_COUNTER=0 and ACTIVE_MODE=NONE. The first owner message after actual chat creation is prompt 1. Count each owner message once across internal modes; the counter is monotonic with no fixed 10-message cap, subject to platform limits. Never transfer or merge Agent counters with another repository or ChatGPT.

ChatGPT remains two Parent conversations and three Child conversations per registered JE/LOGOS repository, each with an independent role-specific counter under DEC-BRAIN-032 and the current role-matched starter. DEC-BRAIN-030's one-family-Agent topology is superseded; its remaining counter and cross-surface continuity rules remain.

## DEC-BRAIN-032 — role-specific ChatGPT prompt budgets

| ChatGPT conversation role | Maximum | Lifecycle |
|---|---:|---|
| Parent `Diskusi!` | 10 | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED / close |
| Child `Diskusi!` (each registered Child) | 10 | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED / close |
| Parent `Eksekusi!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |
| Child `Eksekusi Code Full!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |
| Child `Eksekusi Build App!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |

Counters are independent per conversation and never reset, truncated or borrowed on adoption. An execution conversation verified below 5 keeps that count under the `n/5` denominator; one at or above 5 closes at the next safe response with a complete handoff; an unverified count is labelled UNVERIFIED. The per-repository AI Agent counter stays monotonic and uncapped. Only the ChatGPT prompt budget changes; task authorization, package scope and every product, security, Release, Firmware, hardware and physical-safety gate remain unchanged.
