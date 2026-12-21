# Repository-Scoped AI Agent Matrix — DEC-BRAIN-031

Each actual GitHub repository has exactly one independent Agent conversation, one repository-specific `AI_AGENT_MASTER_PROMPT.md`, one `AI_AGENT_SESSION_STATE.md` and one monotonic owner-message counter. Agent roles are internal modes within that repository's single chat; there are no role-specific Agent subchats and no family-wide/global Agent chat.

| Agent context | Repository | Agent scope and modes | Current repository authority |
|---|---|---|---|
| Parent Agent | `TenzoNkz/Brain-Memory` | Parent Diskusi and Parent Eksekusi only. Coordinates Child work solely through one exact live READY Parent package. | Parent policies, decisions, registries, package and checkpoint. |
| JE legacy Agent | `TenzoNkz/JEXFYZ-App` | One local Child Agent; applicable Diskusi, Code Full, Build App and local Firmware modes. | Legacy JE source authority and local policy; local task slots and protected BLE/P1, OTA, signer and physical gates. |
| JE successor Agent | `TenzoNkz/JE-Cooler-X-NewRepo` | One local Child Agent; applicable Diskusi, Code Full and Build App modes. | JE Cooler X local policy, successor source, exact task slots and fail-closed official-App identity/security controls. |
| LOGOS legacy Agent | `TenzoNkz/Logos-S10-App` | One local Child Agent; applicable Diskusi, Code Full, Build App and local Firmware modes. | Legacy LOGOS source, local hardware/Firmware records, READY task `LOGOS-FW-TFT28-TOUCH-001`, completed Build App history and physical-safety gates. |
| LOGOS successor Agent | `TenzoNkz/Logos-FrostLink-X-NewRepo` | One local Child Agent; applicable Diskusi, Code Full and Build App modes. | FrostLink X local policy; offline/local SIM-only Kotlin/Compose simulator and Debug-only delivery boundary. |

## Independent session initialization

All five repositories initialize their own state with `CHAT_CREATED=false`, `SESSION_STATUS=NOT STARTED`, `PROMPT_COUNTER=0` and `ACTIVE_MODE=NONE`. The first separately submitted owner message after the owner actually creates that repository's Agent chat becomes prompt 1. This governance package does not create any Agent chat.

Each Agent counter is monotonic, counts every owner message once across that repository's internal modes, has no fixed 10-message cap and remains subject to platform limits. Counters never transfer between repositories or into ChatGPT.

## ChatGPT remains unchanged

Brain-Memory retains two separate Parent ChatGPT conversations. Each registered Child repository retains three separate Child ChatGPT conversations: Diskusi, Eksekusi Code Full and Eksekusi Build App. Each actual ChatGPT conversation retains its independent maximum-10 owner-message lifecycle and existing starter. The Agent interface is additive and does not replace or reset ChatGPT chats.

## Coordination boundary

The Parent Agent is not a global Agent for the family. It coordinates all repositories named in a family-wide request only through one current READY Parent package. The four Child Agents remain independent and may work only in their own repository unless an exact Parent package delegates named work to the Parent executor. Never assume agent-to-agent communication, wildcard access, parallel writes or authority from a prompt alone.
