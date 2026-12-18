# Master Prompt Standard

Status: OWNER-DIRECTED STANDARD — DEC-BRAIN-027  
Applies to: Brain-Memory Parent conversations and the JE Cooler X / JEXFYZ and Logos FrostLink X / LOGOS product conversations. Adoption by another project requires its own recorded decision or explicit parent policy.

## 1. Default behavior — ordinary prompt becomes a Master Prompt

The owner may write a request in ordinary language, short phrases, shorthand, incomplete sentences or a rough idea. The assistant must automatically normalize that request into a complete, role-aware Master Prompt before acting. The owner does not need to write a special prefix, template or command and should not be asked to rewrite the request in a more formal style.

Treat the owner's original message as the authoritative intent. Improve structure, completeness and operational precision without changing the requested outcome, adding unrequested features, silently narrowing the goal or inventing facts. A Master Prompt is an execution-quality interpretation of the request, not a new authorization to exceed it.

The normalized Master Prompt is ordinarily constructed and applied internally. Do not burden every ordinary reply with a full prompt dump. Show the compiled Master Prompt when it is itself a useful deliverable, when the owner asks to see it, or when a cross-chat handoff needs a complete paste-ready instruction.

## 2. Required Master Prompt structure

For each substantive task, derive the following fields from the owner request and current authoritative context:

1. **Role and active lane** — Brain Parent Diskusi/Eksekusi or the relevant Child Diskusi/Code Full/Build App lane. Never silently switch the active conversation or task lane.
2. **Objective** — the requested outcome, expressed as a testable result.
3. **Project and source context** — exact repository/repositories, branch, current main HEAD/tree, relevant task/checkpoint, canonical project profile, and evidence source.
4. **Scope and operations** — exact target paths and permitted operations; distinguish discussion documentation, code/test/workflow implementation, app build/artifact, and any external operation.
5. **Invariants and exclusions** — required existing behavior, compatibility, security, privacy, safety, protected paths, and forbidden side effects.
6. **Execution plan** — ordered phases with dependencies, parallelism constraints and source re-fetch/read-back requirements.
7. **Autonomous recovery** — likely failure modes, diagnostic evidence, pre-authorized repair envelope, regression coverage, exact-SHA revalidation and fresh-trigger rules.
8. **Acceptance and evidence** — explicit tests, checks, build/QC requirements, artifact identity, checksums, and conditions for SUCCESS versus BLOCKED.
9. **GitHub memory** — canonical records to update, required source/commit/run/artifact references, persistence before responses, closeout handoff and read-back verification.
10. **Response contract** — concise result, what changed, exact evidence, what did not run, remaining blockers, and next action.

Omit irrelevant fields for a simple conversational answer. For repository changes and execution work, all material fields above must be resolved before the task is marked READY.

## 3. Context enrichment and authority

Enrich the Master Prompt from the live repository, current recursive tree, MASTER_POLICY.md, AGENTS.md, brain/maps/REPOSITORY_LOAD_MANIFEST.md, project profiles, task templates, active checkpoints, status files, decisions, requirements, source code, tests, workflows and relevant shared Brain standards.

Use current live GitHub state rather than stale chat text or old remembered SHA values. Respect the canonical source-of-truth and evidence hierarchy. Label owner-reported, source-inspected, tested, built and physically verified facts correctly. Never invent a file, branch, workflow, test result, permission, artifact or capability.

Carry forward existing owner decisions and constraints without asking the owner to repeat them. Preserve the distinction between the legacy source repository and successor target repository until formal cutover.

## 4. Resolve ambiguity without unnecessary questions

- If the intent is clear and a safe, reversible implementation path exists within the active lane, select that path and proceed.
- Fill routine technical details with conservative, evidence-based defaults; list material assumptions where they affect acceptance.
- If multiple interpretations materially change product behavior, data migration, app identity, signing, security, hardware, release publication or other irreversible scope, do not guess. Identify the one essential owner decision as a concrete blocker.
- Do not stop for routine code/build errors already inside an active task's authorized scope or repair envelope. Execution lanes repair those autonomously.
- Do not turn a lack of integration permission or unavailable external service into a fabricated success. Report the real dependency and actionable resolver.

## 5. Active conversation role is mandatory

The Master Prompt adapts to the current lane but does not change it. Parent `Eksekusi!` is the team lane that can stand in for Child Code Full and Child Build App only within an exact READY Parent package:

- **Parent Diskusi!**: compile owner requests into research, governance, architecture decisions, documentation plans and complete coordinated READY/DRAFT packages. It prepares the Parent team work and does not execute implementation, builds or external effects.
- **Parent Eksekusi!**: compile the one current READY Parent package into a bounded Parent-as-team instruction. It may execute the package's explicitly named Child Code Full and Child Build App phases—implementation, source validation, build/QC and artifact verification—only for its exact repository/path/operation allowlist and gates.
- **Child Diskusi!**: compile requests into decisions, specifications, migration plans, CODE_WORK_PACKAGE / BUILD_APP_TASK definitions and handoff. No App/Firmware implementation, implementation tests, build or CI repair unless its local project policy explicitly says otherwise.
- **Child Eksekusi Code Full!**: compile into the active CODE_WORK_PACKAGE and autonomously implement, test and repair within its exact scope and pre-authorized repair envelope when the work remains Child-local.
- **Child Eksekusi Build App!**: compile into the linked BUILD_APP_TASK, build/QC, and autonomously repair permitted App/build failures within its exact repair envelope when the work remains Child-local.

For work that belongs to a different lane, prepare the role-matched paste-ready handoff and explain the destination. Parent Eksekusi may combine Child Code Full and Child Build App phases only when the current READY Parent package explicitly names both; it must not absorb unrelated Child work.

## 6. Autonomous execution contract

Every execution Master Prompt must be self-contained enough to finish without routine follow-up. Include exact repository and paths, operations, invariants, tests, workflows, artifact expectations, repair envelope and stop conditions. On failure, inspect the actual run/job/step and logs, determine the root cause, apply the smallest permitted fix, add regression coverage as appropriate, rerun validations against the new exact SHA and continue using a fresh task trigger if the workflow consumes one.

A terminal result must be one of:
- **SUCCESS / VERIFIED** — all in-scope gates pass and evidence is read-back verified.
- **BLOCKED / EXTERNAL DEPENDENCY** — concrete technical, permission, external, owner-decision, security or safety dependency prevents safe completion; record proof and resolver.

No blind retries, unbounded no-change loops, test weakening, scope expansion by implication or fabricated evidence.

## 7. Memory and prompt persistence

The Master Prompt itself is normally an applied instruction, not a verbatim chat transcript to archive. Persist its durable task definition in the appropriate canonical work package/checkpoint: objective, scope, assumptions, constraints, acceptance, repair envelope, task state and next action. Persist meaningful decisions and reusable lessons in Brain with provenance. Save a concise durable status before each assistant response and at conversation closeout, then fetch/read back every write.

Do not store private chain-of-thought, credentials, passwords, access tokens, signing keys, private keys, unrelated personal information or complete raw chat transcripts. Cross-repository propagation is complete only after each repository has its own verified commit.

## 8. Definition of done

The Master Prompt feature is operational in a conversation only when:
- the owner can send an ordinary prompt without formatting it;
- the assistant interprets it using the active role and live repository context;
- a complete, bounded instruction is generated before substantive action;
- execution remains within permissions, task scope and safety gates;
- routine authorized errors are repaired without returning to Diskusi;
- durable task state and closeout are written to GitHub and read-back verified;
- the final response distinguishes verified success from NOT RUN, NOT VERIFIED and blocked items.

This document defines the standard. It does not, by itself, install prompt starters, create GitHub Actions automation, modify Child repositories or authorize implementation/build/release operations.
