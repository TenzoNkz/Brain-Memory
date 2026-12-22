# Agent Skill Catalog

This record states where every Agent Skill used by this project family lives, which scope it belongs to, which exact upstream commit it came from, and how to restore it. It is an inventory of tooling, not a grant of authority.

## Catalog rebuild rule

A conversation's available-skills catalog is built when the conversation starts. Editing or installing a skill file has no effect on the running conversation. The OpenHands skill documentation states it directly: *"Start a new conversation after changing skill files so OpenHands rebuilds the available-skills catalog."* Two `invoke_skill` attempts in the PROMPT 39 and PROMPT 41 sessions confirmed it: the tool answered `Unknown skill` and advertised the same fixed registry.

## Scopes and precedence

| Scope | Location | Applies to | Precedence |
|---|---|---|---|
| Repository context | `<repository>/AGENTS.md` | Conversations in that repository | Injected as context, not a skill |
| Project skills | `<project>/.agents/skills/` | Conversations using that workspace | Highest among skills |
| User skills | `~/.agents/skills/` | Every conversation for this user | Overrides public |
| Public skills | `OpenHands/extensions` registry clone | Conversations that load the registry | Lowest |

The public registry at `/var/openhands/cache/skills/public-skills` is a managed shallow clone (`OH_ACP_SKILL_SOURCING=openhands_managed`). Directories added there are untracked and can be removed by a registry re-sync, so that location is never the durability layer.

## Scope 1 — project skills owned by the product repository

`TenzoNkz/JE-Cooler-X-NewRepo` is the source of truth for the JE Cooler X product skills. They live in that repository at `.agents/skills/` and load automatically for a conversation whose workspace is that repository.

`brain/agents-and-rules`, task slots, product identity, BLE/P1, firmware safety, hardware, OTA, CI triage, golden QA and documentation governance skills are all owned there and must be edited there, not here.

Brain-Memory owns exactly one project skill: `.agents/skills/repository-hygiene/`, which mirrors `.github/skills/repository-hygiene/` byte for byte.

## Scope 2 — user skills restored from pinned upstream commits

Installed at `~/.agents/skills/` for every conversation regardless of workspace. Each directory contains the upstream body verbatim, the upstream licence, and a generated `SOURCE.md` naming the repository, commit and licence.

| Skill | Upstream repository | Commit | Licence |
|---|---|---|---|
| `ui-ux-pro-max` | `nextlevelbuilder/ui-ux-pro-max-skill` | `9e49c6c9fe950f558a5f0806ad02ff81a6f61227` | MIT |
| `dart-best-practices` | `kevmoo/dash_skills` | `3b788be08fcd98d64d7cdd5ee56e030e3093cc1d` | Apache-2.0 |
| `dart-test-fundamentals` | `kevmoo/dash_skills` | `3b788be08fcd98d64d7cdd5ee56e030e3093cc1d` | Apache-2.0 |
| `dart-doc-validation` | `kevmoo/dash_skills` | `3b788be08fcd98d64d7cdd5ee56e030e3093cc1d` | Apache-2.0 |
| `flutter-testing` | `MADTeacher/mad-agents-skills` | `2fb67e384c6d91f32025bd96400d33b73f21bdc7` | MIT |
| `flutter-animations` | `MADTeacher/mad-agents-skills` | `2fb67e384c6d91f32025bd96400d33b73f21bdc7` | MIT |
| `flutter-internationalization` | `MADTeacher/mad-agents-skills` | `2fb67e384c6d91f32025bd96400d33b73f21bdc7` | MIT |
| `flutter-adaptive-ui` | `MADTeacher/mad-agents-skills` | `2fb67e384c6d91f32025bd96400d33b73f21bdc7` | MIT |
| `flutter-accessibility` | `thienqo/flutter-skills` | `a696db8a7768d37c47a3f7d63d8dbf083ddc8b47` | BSD-3-Clause |
| `flutter-build-release` | `thienqo/flutter-skills` | `a696db8a7768d37c47a3f7d63d8dbf083ddc8b47` | BSD-3-Clause |
| `flutter-ci-cd` | `thienqo/flutter-skills` | `a696db8a7768d37c47a3f7d63d8dbf083ddc8b47` | BSD-3-Clause |
| `systematic-debugging` | `obra/superpowers` | `522986dabe61efd8bee711a6ffe30df679cf6195` | MIT |
| `verification-before-completion` | `obra/superpowers` | `522986dabe61efd8bee711a6ffe30df679cf6195` | MIT |
| `test-driven-development` | `obra/superpowers` | `522986dabe61efd8bee711a6ffe30df679cf6195` | MIT |

Mirrors of the JE product skills are also present in the user scope so a conversation opened in the Brain-Memory workspace still has them. In a JE workspace the project copies take precedence, so the product repository stays authoritative.

## Restore procedure

```
python3 scripts/restore_agent_skills.py --check
python3 scripts/restore_agent_skills.py
```

`--check` reports coverage and exits non-zero when a skill is missing. The installer downloads each pinned commit archive, copies only the named skill directory verbatim, writes the licence and `SOURCE.md`, and prints the reminder to open a new conversation. It runs no upstream installer, package manager, hook or script.

## Review standard applied before installation

Each candidate was read before it was copied: licence present, `name` and `description` frontmatter valid, no duplicate name against the installed set, no network client, no `subprocess`/`eval`/`exec`, no credential or home-directory access, and no install-style instructions. Two repositories were rejected on that basis: `Nutlope/hallmark` and `pbakaus/impeccable` are web-page and browser-tooling skills, and `anthropics/skills` carries no SPDX licence and duplicates already-installed skills.

## Known gaps

No installed skill covers golden-test baselines or the `CustomPainter` glyph conventions of this product. Those remain owned by the product repository: `flutter-golden-qa` and `flutter-app-engineering` there are authoritative.

## Operational notes

- Never run a skill's bundled script against a governed repository without owner approval; several skills ship local shell or Python helpers.
- Do not use `--persist` from `ui-ux-pro-max`: it writes a `design-system/` tree into the current directory, which is rejected by the repository inventory gates.
- Vendor third-party skills into a governed repository only with an explicit owner decision. Brain-Memory and the product repository both require byte-identical skill mirrors and one inventory row per tracked file, so a wholesale vendor would double the payload and force normalisation of upstream whitespace.
