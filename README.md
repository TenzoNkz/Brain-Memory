# Tenzo Brain-Memory

**Tenzo Brain-Memory** is the canonical global knowledge base for the Tenzo repository ecosystem.

It stores reusable engineering standards, cross-project bug intelligence, tool/plugin evaluations, verified discoveries, owner decisions and lessons. Each project repository remains authoritative for its own product, source, requirements, hardware, safety and validation evidence.

> **Core principle — ONE BRAIN, MULTIPLE BODIES**
>
> Share proven methods and reusable intelligence. Do not copy project-specific implementation or assumptions without independent review and owner approval.

## Quick start

| Need | Open this file | Purpose |
|---|---|---|
| Global authority | [MASTER_BRAIN.md](MASTER_BRAIN.md) | Authority order, evidence, anti-slop and memory rules |
| Two-mode operation | [OPERATING_MODEL.md](OPERATING_MODEL.md) | Diskusi! and Eksekusi! in one continuing conversation |
| Start this Brain conversation | [CHAT_TRANSFER_PROMPT.md](CHAT_TRANSFER_PROMPT.md) | One copy-ready starter prompt |
| Current task and handover | [CHAT_TRANSFER.md](CHAT_TRANSFER.md) | Single active checkpoint and bounded work packages |
| Current interaction state | [00_WORK_STATUS.md](00_WORK_STATUS.md) | Event-driven work/status snapshot |
| Canonical file ownership | [MEMORY_INDEX.md](MEMORY_INDEX.md) | Where each category of memory belongs |
| Cross-repository adoption | [SYNC_PROTOCOL.md](SYNC_PROTOCOL.md) | Pinning, review and explicit synchronization |
| Registered projects | [PROJECTS/INDEX.md](PROJECTS/INDEX.md) | Project bodies and local authorities |
| Adoption evidence | [PROJECTS/ADOPTION_MATRIX.md](PROJECTS/ADOPTION_MATRIX.md) | Per-body Brain pin, validation and adoption gaps |

## Copy-ready mode commands

Send one command as a standalone message in this same conversation.

**Discuss, research or maintain non-App/non-Firmware files:**

~~~text
Diskusi!
~~~

**Execute exactly one complete task already marked READY in the live checkpoint:**

~~~text
Eksekusi!
~~~

An Eksekusi! command is not authorization for unrelated work, another task, a release, signing, flashing or physical operation. The live checkpoint and project safety authority remain controlling.

## Registered project bodies

| Project | Repository | Local authority retained |
|---|---|---|
| JE X FYZ / JE Cooler | [TenzoNkz/JEXFYZ-App](https://github.com/TenzoNkz/JEXFYZ-App) | Flutter App, ESP32-C3 Firmware, BLE/P1, OTA, product and release evidence |
| LOGOS S10 | [TenzoNkz/Logos-S10-App](https://github.com/TenzoNkz/Logos-S10-App) | ESP32-S3, Peltier, power, thermal, coolant, safety, App and Firmware evidence |

New repositories are registered only after their canonical repository, branch and purpose are explicitly confirmed by the owner.

## Shared intelligence registries

| Record | Canonical file | What belongs there |
|---|---|---|
| Shared bugs and vulnerabilities | [BUGS/SHARED_BUG_REGISTER.md](BUGS/SHARED_BUG_REGISTER.md) | Stable findings, applicability, remediation and evidence |
| Tools and plugins | [TOOLS/TOOL_PLUGIN_REGISTRY.md](TOOLS/TOOL_PLUGIN_REGISTRY.md) | Upstream pins, license, compatibility, security and install evidence |
| Common engineering baseline | [CORE/SHARED_ENGINEERING_STANDARDS.md](CORE/SHARED_ENGINEERING_STANDARDS.md) | Minimal-correct, anti-AI-slop, review and evidence standards |
| Owner decisions | [DECISIONS/DECISION_LOG.md](DECISIONS/DECISION_LOG.md) | Global decisions and consequences |
| Findings and lessons | [DISCOVERIES/FINDINGS_LOG.md](DISCOVERIES/FINDINGS_LOG.md) | Evidence-backed discoveries with provenance |

## Current adoption

| Body | Adopted Brain policy revision | Validated governance/content commit | Latest inspected main HEAD |
|---|---|---|---|
| JE X FYZ | a4a96884bec9964010686cbc16d87afaac218c7e | 79afa0ee66863045c617781d8b5e784d04b67aad | 2e3b538e18dba5726e4e9686748fdd19a416daff |
| LOGOS S10 | a4a96884bec9964010686cbc16d87afaac218c7e | a6067125a9495eef0bf5e426d8bb19146bfecd5a | 687eecbb38845917f1aa707d3a16166490e6158d |

Both bodies use one continuing conversation with Diskusi! and Eksekusi!, one unified execution-task gate, and links to the shared bug/tool/standards registries. Exact validation runs and remaining adoption notes are in [ADOPTION_MATRIX.md](PROJECTS/ADOPTION_MATRIX.md).

The SHA values above are audit snapshots, not permanent write targets. Fetch live main before every new task.

## Memory integrity and synchronization

- GitHub commits are durable shared memory; private chat transcripts are not automatically shared.
- A Brain commit does not update a project repository. Each adoption requires an explicit local change, pinned revision, exact read-back and recorded validation.
- A registry entry is not proof that a plugin is installed or connected.
- Documentation CI is not an App/Firmware build or a physical safety test.
- Project-local requirements and stricter safety boundaries always remain authoritative.
