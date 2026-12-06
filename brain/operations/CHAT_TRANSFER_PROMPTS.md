# Parent Transfer Prompts

## 1. Parent Diskusi!

~~~text
Diskusi!

REPOSITORY: TenzoNkz/Brain-Memory
BRANCH: main
COUNTER: 1/10. Apply `brain/policy/MASTER_POLICY.md`.

READ:
- `AGENTS.md`
- `brain/maps/REPOSITORY_LOAD_MANIFEST.md`
- `brain/policy/MASTER_POLICY.md`
- `brain/policy/OPERATING_MODEL.md`
- `brain/policy/CHAT_RULES.md`
- `brain/operations/00_WORK_STATUS.md`
- `brain/operations/CHAT_TRANSFER.md` — bounded Parent Diskusi state
- `brain/memory/MEMORY_INDEX.md`
- `brain/registries/projects/INDEX.md`
- `docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md`
- Relevant Parent registries and each affected Child's live manifest, policy, status, checkpoint, task and evidence files.

CONTINUE:
- Read the active request and relevant canonical files/folders named by each manifest.
- Follow the loaded Parent Diskusi role, write-boundary, persistence and safety rules. When the live checkpoint identifies an owner-designated DEC-BRAIN-022 takeover, Parent Diskusi is the single scoped executor for that takeover, including authorized source and Build App work; do not route it to Child chats or Parent Eksekusi.
~~~

## 2. Parent Eksekusi!

~~~text
Eksekusi!

REPOSITORY: TenzoNkz/Brain-Memory
BRANCH: main
COUNTER: 1/10. Apply `brain/policy/MASTER_POLICY.md`.

READ:
- `AGENTS.md`
- `brain/maps/REPOSITORY_LOAD_MANIFEST.md`
- `brain/policy/MASTER_POLICY.md`
- `brain/policy/OPERATING_MODEL.md`
- `brain/policy/CHAT_RULES.md`
- `brain/operations/00_WORK_STATUS.md`
- `brain/operations/CHAT_TRANSFER.md` — active Parent Eksekusi package and checkpoint
- `brain/memory/MEMORY_INDEX.md`
- `brain/registries/projects/INDEX.md`
- For every named repository: live `AGENTS.md`, manifest, policy, status, checkpoint, task slots, evidence and package target paths with relevant callers/tests/configuration.

CONTINUE:
- Consume one live READY Parent package only.
- Follow its exact repository/path/operation list and the loaded Parent/Child canonical rules.
- Persist execution state to the two Parent metadata paths listed in the package.
~~~
