# Tenzo Brain-Memory

**Tenzo Brain-Memory** is the canonical global knowledge base for the Tenzo repository ecosystem.

It stores reusable engineering standards, cross-project bug intelligence, tool/plugin evaluations, verified discoveries, owner decisions and lessons. Each project repository remains authoritative for its own product, source, requirements, hardware, safety and validation evidence.

> **Core principle — ONE BRAIN, MULTIPLE BODIES**
>
> Share proven methods and reusable intelligence. Do not copy project-specific implementation or assumptions without independent review and owner approval.

## Quick start

| Need | Open this file | Purpose |
|---|---|---|
| Global authority | [brain/policy/MASTER_POLICY.md](brain/policy/MASTER_POLICY.md) | Authority order, evidence, anti-slop and memory rules |
| Repository architecture | [REPOSITORY_ARCHITECTURE_STANDARD.md](docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md) | Canonical Parent/Child directory, file-ownership, naming and migration contract |
| Two-mode operation | [brain/policy/OPERATING_MODEL.md](brain/policy/OPERATING_MODEL.md) | Diskusi! and Eksekusi! in one continuing conversation |
| Prompt budget | [brain/policy/MASTER_POLICY.md](brain/policy/MASTER_POLICY.md) and [brain/policy/OPERATING_MODEL.md](brain/policy/OPERATING_MODEL.md) | Maximum 10 user prompts per conversation; prompt 8 warning, 9 transfer, 10 closeout |
| Start this Brain conversation | [brain/operations/CHAT_TRANSFER_PROMPTS.md](brain/operations/CHAT_TRANSFER_PROMPTS.md) | Stable Parent starter prompt |
| Load current repository files | [brain/maps/REPOSITORY_LOAD_MANIFEST.md](brain/maps/REPOSITORY_LOAD_MANIFEST.md) | Recursive folder/file loading map |
| Current task and handover | [brain/operations/CHAT_TRANSFER.md](brain/operations/CHAT_TRANSFER.md) | Single active checkpoint and bounded work packages |
| Current interaction state | [brain/operations/00_WORK_STATUS.md](brain/operations/00_WORK_STATUS.md) | Event-driven work/status snapshot |
| Canonical file ownership | [brain/memory/MEMORY_INDEX.md](brain/memory/MEMORY_INDEX.md) | Where each category of memory belongs |
| Cross-repository adoption | [brain/operations/SYNC_PROTOCOL.md](brain/operations/SYNC_PROTOCOL.md) | Pinning, review and explicit synchronization |
| Registered projects | [brain/registries/projects/INDEX.md](brain/registries/projects/INDEX.md) | Project bodies and local authorities |
| Adoption evidence | [brain/registries/projects/ADOPTION_MATRIX.md](brain/registries/projects/ADOPTION_MATRIX.md) | Per-body Brain pin, validation and adoption gaps |

## Copy-ready mode commands

Send one command as a standalone message in this same conversation.

**Plan cross-repository changes without changing repository content:**

~~~text
Diskusi!
~~~

**Implement the complete cross-repository package marked READY in the live checkpoint:**

~~~text
Eksekusi!
~~~

Parent Diskusi! may write only the Parent discussion/save-state section and current status. Parent Eksekusi! may change exact allowlisted paths across named Child repositories. Local technical and safety authorities remain controlling; physical and production operations require separate explicit authorization.

## Registered project bodies

| Project | Repository | Local authority retained |
|---|---|---|
| JE X FYZ / JE Cooler | [TenzoNkz/JEXFYZ-App](https://github.com/TenzoNkz/JEXFYZ-App) | Flutter App, ESP32-C3 Firmware, BLE/P1, OTA, product and release evidence |
| LOGOS S10 | [TenzoNkz/Logos-S10-App](https://github.com/TenzoNkz/Logos-S10-App) | ESP32-S3, Peltier, power, thermal, coolant, safety, App and Firmware evidence |

New repositories are registered only after their canonical repository, branch and purpose are explicitly confirmed by the owner. All registered repositories adopt the common path and ownership contract in [REPOSITORY_ARCHITECTURE_STANDARD.md](docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md) through separate verified commits; no automatic cross-repository sync is assumed.

## Shared intelligence registries

| Record | Canonical file | What belongs there |
|---|---|---|
| Shared bugs and vulnerabilities | [brain/registries/bugs/SHARED_BUG_REGISTER.md](brain/registries/bugs/SHARED_BUG_REGISTER.md) | Stable findings, applicability, remediation and evidence |
| Tools and plugins | [brain/registries/tools/TOOL_PLUGIN_REGISTRY.md](brain/registries/tools/TOOL_PLUGIN_REGISTRY.md) | Upstream pins, license, compatibility, security and install evidence |
| Common engineering baseline | [brain/registries/standards/SHARED_ENGINEERING_STANDARDS.md](brain/registries/standards/SHARED_ENGINEERING_STANDARDS.md) | Minimal-correct, anti-AI-slop, review and evidence standards |
| Owner decisions | [brain/registries/decisions/DECISION_LOG.md](brain/registries/decisions/DECISION_LOG.md) | Global decisions and consequences |
| Findings and lessons | [brain/registries/discoveries/FINDINGS_LOG.md](brain/registries/discoveries/FINDINGS_LOG.md) | Evidence-backed discoveries with provenance |

## Current adoption

| Body | Adopted Brain policy revision | Validated governance/content commit |
|---|---|---|
| JE X FYZ | ecc80aa5c8d7c18644fb61c485de17e180ba7b86 (architecture/transfer baseline) | 12d42557b0ffc07aab826705a4de2c6bed75cea2 |
| LOGOS S10 | ecc80aa5c8d7c18644fb61c485de17e180ba7b86 (architecture/transfer baseline) | 31afc488487626033e95352a079acec61a9e626e |

The Parent has one continuing chat with Diskusi! and Eksekusi!. Each registered Child has three separate chats: Diskusi!, Eksekusi Code Full! and Eksekusi Build App!. New App/Firmware work follows CODE_WORK_PACKAGE → successful Code Full closeout → BUILD_APP_TASK; Build App performs build/QC and bounded App-only repairs. Flutter is the default framework for Android/mobile companion Apps; any exception requires explicit owner approval and a documented local rationale. See [brain/policy/OPERATING_MODEL.md](brain/policy/OPERATING_MODEL.md), [brain/policy/MASTER_POLICY.md](brain/policy/MASTER_POLICY.md) and each repository's brain/maps/REPOSITORY_LOAD_MANIFEST.md. Exact policy adoption and validation evidence are in [ADOPTION_MATRIX.md](brain/registries/projects/ADOPTION_MATRIX.md).

The commit values above identify validated content, not permanent write targets. Fetch each live main branch before every new task.

## Memory integrity and synchronization

- GitHub commits are durable shared memory; private chat transcripts are not automatically shared.
- A Brain commit does not update a project repository. Each adoption requires an explicit local change, pinned revision, exact read-back and recorded validation.
- A registry entry is not proof that a plugin is installed or connected.
- Documentation CI is not an App/Firmware build or a physical safety test.
- Project-local requirements and stricter safety boundaries always remain authoritative.
