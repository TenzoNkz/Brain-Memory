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
| TOOL-003 | Dart and Flutter Agent Plugins 1.0.8 | [flutter/agent-plugins](https://github.com/flutter/agent-plugins) — `ff6d472ee66dbed566c4500edee460c94fde0a02` | BSD-3-Clause | Flutter/Dart workflows and Dart MCP | Framework-aligned; installation NOT VERIFIED | FRAMEWORK-APPLICABLE to the owner-approved Flutter App; evaluate individual capabilities against the pinned local SDK/task before any install; installation/runtime NOT VERIFIED | PROJECT_LOCAL |
| TOOL-004 | Unslop design-review principles | [heydamir/unslop](https://github.com/heydamir/unslop) — `620163eedb3529d9cd23a3994ed8d287d06f760d` | CC BY 4.0 | Audit-first visual critique, evidence-based polish and anti-slop design review | Flutter-specific adapted skill exists | Reuse generic audit-first principles only; do not import Flutter scripts/assets | RECOMMENDED — PRINCIPLES ONLY |
| TOOL-005 | Chunky Tofu Studios Flutter Skills | [ChunkyTofuStudios/flutter-skills](https://github.com/ChunkyTofuStudios/flutter-skills) — `5db2b8ca817b0163deac5c5a09adda80dc62652c` | MIT | Flutter design and emulator QA workflow ideas | Adapted skills exist | FRAMEWORK-APPLICABLE to the approved Flutter App; existing LOGOS local skills and app/README.md remain canonical; review generic techniques individually rather than copying JE product-specific material; no additional skill adopted in this package | PROJECT_LOCAL |
| TOOL-006 | Patrol | [leancodepl/patrol](https://github.com/leancodepl/patrol) | Verify upstream pin/license before adoption | Flutter native E2E | Conditional — consider only for a separately justified Android-native boundary after the Flutter app exists; built-in widget tests first; pin/license/compatibility review required; not installed | PROJECT_LOCAL |
| TOOL-007 | Alchemist | [Betterment/alchemist](https://github.com/Betterment/alchemist) | Verify upstream pin/license before adoption | Flutter golden testing | Conditional — prefer Flutter built-in golden support first; evaluate only if a proven matrix gap remains after Flutter migration; pin/license/compatibility review required; not installed | PROJECT_LOCAL |


| TOOL-008 | Codex Security plugin / CLI (plugin changelog 0.1.32; package/manifest version must be checked separately) | [openai/codex-security](https://github.com/openai/codex-security) — inspected main commit `4370dd37a527d2a14845a4bb4aed180d6a3497c6`; official plugin changelog reports 0.1.32 | Apache-2.0 | Interactive repository/diff security scanning, validation, attack-path analysis, threat models, patch-risk review, SARIF/report export and fix verification | RECOMMENDED — manual read-only scan first; install/runtime NOT VERIFIED | RECOMMENDED — manual read-only scan first; install/runtime NOT VERIFIED | RECOMMENDED |
| TOOL-009 | zizmor 1.33.1 | [zizmorcore/zizmor](https://github.com/zizmorcore/zizmor) — release commit `0af0be985a4cae71ecfaa64ef574a94b35dc722a` | MIT | GitHub Actions security audit for dangerous workflow patterns, untrusted inputs, token permissions and action supply-chain risks | RECOMMENDED — existing Actions workflows; not installed/run | RECOMMENDED — existing Actions workflows; not installed/run | RECOMMENDED |
| TOOL-010 | actionlint 1.7.12 | [rhysd/actionlint](https://github.com/rhysd/actionlint) — release commit `914e7df21a07ef503a81201c76d2b11c789d3fca` | MIT | Static validation of Actions YAML, expressions, action inputs/outputs, reusable workflow contracts, runner labels and script-injection patterns | RECOMMENDED — existing Actions workflows; not installed/run | RECOMMENDED — existing Actions workflows; not installed/run | RECOMMENDED |
| TOOL-011 | OSV-Scanner 2.7.1 | [google/osv-scanner](https://github.com/google/osv-scanner) — release commit `02f96a40691c2d155fdda799af436e111231e365` | Apache-2.0 | Lockfile and source dependency vulnerability scanning; current documentation lists Dart Pub and Gradle lockfile support; C/C++ commit-level coverage is partial | RECOMMENDED — directly evaluate against `pubspec.lock`; not installed/run | CONDITIONAL — once the Flutter `pubspec.yaml`/`pubspec.lock` exists, review Dart Pub scanning against the pinned tool; no LOGOS Flutter lockfile is present at this governance baseline; not installed/run | RECOMMENDED |
| TOOL-012 | GitHub Dependabot (native service) | GitHub-managed capability; no repository-side executable pin | GitHub platform service; no separately vendored package license | Creates dependency and GitHub Actions update pull requests for supported ecosystems | RECOMMENDED — evaluate `pub` and `github-actions`; no root `.github/dependabot.yml` found | CONDITIONAL — after Flutter manifests exist, evaluate `pub` and `github-actions`; no `.github/dependabot.yml` found at this baseline; no configuration was added | RECOMMENDED |
| TOOL-013 | GitHub CodeQL / code scanning (native service) | GitHub-managed capability; language packs and action versions must be checked at adoption | GitHub platform service | Static code analysis for supported languages including C/C++, Kotlin/Java and GitHub Actions; Dart is not a supported CodeQL language | RECOMMENDED — consider Firmware C/C++ and Actions only; no Dart coverage | RECOMMENDED — evaluate C/C++ Firmware and Actions only; Dart is unsupported, so CodeQL does not cover the Flutter App; no source was changed by this governance package | RECOMMENDED |
| TOOL-014 | GitHub Secret Scanning + Push Protection (native service) | GitHub-managed repository security feature; no local plugin pin | GitHub platform service | Detects supported secret patterns and can block supported secret pushes on eligible repositories | Verify actual repository settings and alert state; NOT VERIFIED in this audit | Verify actual repository settings and alert state; NOT VERIFIED in this audit | GLOBAL_REQUIRED — verify eligibility/configuration for every public registered repository; do not claim enabled until inspected |

### Version, security and scope notes

- Codex Security has separate plugin and CLI/package version numbering. The official plugin changelog identifies plugin release `0.1.32`; the current upstream repository's `.codex-plugin/plugin.json` reports `0.1.95`. The official changelog says to inspect the installed environment and use `npx @openai/codex-security info --json` to identify package and bundled plugin versions. Do not assume those values are interchangeable.
- Codex Security's plugin manifest declares Interactive, Read and Write capabilities. A scan should begin as a read-only review. Source excerpts and tool replies may be sent to the configured model provider; confirm the provider/data policy before private-source scans. Never apply generated patches in Diskusi or without a separate READY implementation task.
- The Codex Security GitHub Action requires an API key and has per-scan cost exposure. Do not add scheduled or PR-triggered cloud scans until owner-approved cost, secret exposure, fork behavior and CI permissions are reviewed. Prefer manual local scanning first.
- OSV-Scanner `v2.7.1` is selected instead of `v2.7.0`. The v2.7.1 release includes Go 1.27.3; the upstream change log identifies a Go certificate-validation security issue affecting the older build. Always refresh the release and immutable commit before installation.
- actionlint and zizmor overlap only partially: actionlint checks workflow correctness and expressions; zizmor audits workflow security patterns. Use both only where Actions files exist and preserve their findings as review evidence, not an automatic permission to rewrite workflows.
- Dependabot updates arrive as pull requests; keep human review mandatory and disable auto-merge unless the owner separately approves a tested policy.
- CodeQL does not cover Dart. Do not describe it as Flutter source coverage.
- GitHub public-repository eligibility does not prove a given setting or alert state. Verify actual Secret Scanning and Push Protection settings for each registered repository.
- No tool in TOOL-008 through TOOL-014 was installed, connected, run against a project, or granted permissions by this registry update.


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

- **LOGOS Flutter status update — 2026-11-30:** owner-approved Flutter 3.50.1 / Dart 3.14.0 / `material_ui` 1.11.1 is specified in `TenzoNkz/Logos-S10-App/app/README.md`; the Flutter implementation/lockfile is still pending the separate `LOGOS-FLUTTER-001` Build App task. TOOL-003 and TOOL-005 are now framework-applicable for evaluation, Patrol/Alchemist remain conditional, OSV/Dependabot depend on actual Flutter manifests, and CodeQL explicitly does not cover Dart. No tool/plugin was installed, connected, configured or run as part of this policy adoption.
