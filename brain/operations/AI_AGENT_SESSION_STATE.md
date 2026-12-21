# Unified AI Agent Session State

Purpose: durable state for the ONE persistent AI Agent chat that can operate the Parent/Child virtual roles. This state is separate from all ChatGPT conversation counters and checkpoints.

## Active session

| Field | Value |
|---|---|
| Session status | NOT STARTED — awaiting the first owner message in the unified AI Agent chat. |
| Session label | PRIMARY_UNIFIED_AGENT_SESSION |
| Prompt counter | 0 — the first separately submitted owner message in the Agent chat becomes prompt 1. |
| Counter policy | Monotonic; every owner message counts once across all virtual roles and repositories; no fixed 10-prompt cap. Assistant/tool activity does not count. |
| Active virtual role | NONE — select automatically from the next owner request and live repo/task state. |
| Current objective | NONE |
| Active repository family | Brain-Memory / JE / Logos — verify live repository access at session start. |
| Active package/task | NONE — load the current live package and task slots before starting work. |
| Last verified Parent main | f78e7b581c3935524979b9d8b635ef8fc68ac7b1 (read-only baseline at 2026-12-21 session setup; re-fetch before use). |
| Next action | Paste/configure AI_AGENT_UNIFIED_MASTER_PROMPT.md in one Agent chat, then submit the first owner request. |

## Per-response update template

After each owner message, update this file with:

- Session status and monotonically incremented Agent prompt count.
- Active virtual role and why the role applies.
- Objective and named repositories.
- Active Parent package / Child task IDs and exact current statuses.
- Current repository heads, trees, changed paths and commit SHAs.
- Exact test / Documentation Validation / Source Validation / build/QC / artifact evidence, including skipped or failed gates.
- Current blockers, consumed retries/triggers and exact next action.
- Cross-surface handoff source/destination when applicable.

Do not store private reasoning, raw chat transcripts, credentials, secrets, tokens, signing keys or unnecessary personal data. Never update or borrow a ChatGPT counter here.

## Current session history

- NOT STARTED. The prompt is installed as canonical guidance; no AI Agent chat or prompt count is claimed to exist yet.

