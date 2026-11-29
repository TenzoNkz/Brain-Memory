# Shared Tool, Plugin and Dependency Registry

This registry is the canonical global record for reusable AI tools, engineering plugins, agent workflows and third-party tooling discovered in any registered body.

A registry entry is not proof of installation. Installation, account connection, runtime availability and successful operation require separate evidence in the target environment.

## Adoption classes

| Class | Required behavior |
|---|---|
| GLOBAL_REQUIRED | Every compatible body must adopt it, or record a concrete blocker/incompatibility. |
| RECOMMENDED | Every body must evaluate it; adopt when evidence shows a net benefit. |
| OPTIONAL | Use only when a bounded task benefits. |
| PROJECT_LOCAL | Keep it in the originating project unless another body proves compatibility and need. |
| REJECTED / DEPRECATED | Do not adopt. Record the reason and replacement where known. |

## Registered tools and plugins

| ID | Tool / version | Pinned source | License | Capability | JE X FYZ | LOGOS S10 | Adoption |
|---|---|---|---|---|---|---|---|
| TOOL-001 | Ponytail 5.3.3 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) — `ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10` | MIT | Minimal-correct implementation guidance, YAGNI and review hooks for Codex | Source pin reviewed; installation NOT VERIFIED | Evaluate only in a compatible Codex CLI environment; installation NOT VERIFIED | RECOMMENDED |
| TOOL-002 | Elephant-Goldfish Model 0.1.1 | [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) — `46933754e63c0424daa9c270d7e0734245d79560` | Apache-2.0 | Specification drafting and independent design review when a real isolated executor is available | Requires local executor; not installed/runtime-verified | Same prerequisite; applicability depends on local executor support | OPTIONAL |
| TOOL-003 | Dart and Flutter Agent Plugins 1.0.8 | [flutter/agent-plugins](https://github.com/flutter/agent-plugins) — `ff6d472ee66dbed566c4500edee460c94fde0a02` | BSD-3-Clause | Flutter/Dart workflows and Dart MCP | Framework-aligned; installation NOT VERIFIED | NOT_APPLICABLE to the current Kotlin/Jetpack Compose and ESP32-S3 stack unless project architecture changes by owner decision | PROJECT_LOCAL |
| TOOL-004 | Unslop design-review principles | [heydamir/unslop](https://github.com/heydamir/unslop) — `620163eedb3529d9cd23a3994ed8d287d06f760d` | CC BY 4.0 | Audit-first visual critique, evidence-based polish and anti-slop design review | Flutter-specific adapted skill exists | Reuse generic audit-first principles only; do not import Flutter scripts/assets | RECOMMENDED — PRINCIPLES ONLY |
| TOOL-005 | Chunky Tofu Studios Flutter Skills | [ChunkyTofuStudios/flutter-skills](https://github.com/ChunkyTofuStudios/flutter-skills) — `5db2b8ca817b0163deac5c5a09adda80dc62652c` | MIT | Flutter design and emulator QA workflow ideas | Adapted skills exist | NOT_APPLICABLE to current native Kotlin/Compose app; reuse only general QA principles | PROJECT_LOCAL |
| TOOL-006 | Patrol | [leancodepl/patrol](https://github.com/leancodepl/patrol) | Verify upstream pin/license before adoption | Flutter native E2E | Conditional; not installed | NOT_APPLICABLE to current native Kotlin/Compose app | PROJECT_LOCAL |
| TOOL-007 | Alchemist | [Betterment/alchemist](https://github.com/Betterment/alchemist) | Verify upstream pin/license before adoption | Flutter golden testing | Conditional; not installed | NOT_APPLICABLE to current native Kotlin/Compose app | PROJECT_LOCAL |

## Mandatory evaluation process

For every new plugin/tool discovered in one body:
1. Verify official upstream source, immutable version/commit, license, maintenance and security posture.
2. Identify the concrete problem it solves and whether shared Brain/local skills already cover the capability.
3. Evaluate compatibility for every registered body separately.
4. Classify the entry and record install/runtime evidence without implying success from documentation alone.
5. Create adoption tasks for GLOBAL_REQUIRED items and evaluation tasks for RECOMMENDED items.
6. Update each affected body's local tool/skill index and pinned Brain integration record.
7. Reassess after breaking changes, deprecation or security advisories.

Do not install a plugin, grant account permissions, expose secrets, change production settings or use untrusted hooks merely because a global registry lists it.

## Evidence baseline

JE X FYZ `CODEX_AGENT_TOOLING.md` and `THIRD_PARTY_NOTICES.md` record these upstream pins. They explicitly state that Codex CLI, Flutter, Dart and ADB were unavailable in that execution runtime and installation/runtime checks were BLOCKED / NOT RUN. Pins and limited static hook review are not proof that plugins were installed or enabled.
