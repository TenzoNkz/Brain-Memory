# Repository Load Manifest — Brain-Memory

This file is the stable path map for loading the current repository. Transfer prompts point here; they do not copy technical facts, project specifications, current task state or source excerpts.

## Loading contract
1. Fetch live main HEAD and the complete recursive Git tree first. Require truncated=false.
2. Load the complete files and recursive directory scopes below from that same live revision. Read full files, not search excerpts, for every file that governs the active task.
3. Follow local links and canonical references until the relevant source of truth is reached. When a Child is in scope, fetch that Child's own brain/maps/REPOSITORY_LOAD_MANIFEST.md and follow it.
4. Load current files from live main. Historical/archive material is loaded only when the active task requires its provenance.
5. Before every write, re-fetch live branch head and target blob SHA. Reconcile concurrent movement.
6. This manifest defines where to load, not what a file means. Policy, requirements, source, safety, tests and task state remain in their canonical files.

## Parent Brain — always load
- Canonical structural and path policy: docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md.
- Root navigators: README.md and AGENTS.md.
- Always load: `brain/README.md`; `brain/policy/MASTER_POLICY.md`; `brain/policy/OPERATING_MODEL.md`; `brain/operations/00_WORK_STATUS.md`; `brain/operations/CHAT_TRANSFER.md`; `brain/operations/SYNC_PROTOCOL.md`; `brain/memory/MEMORY_INDEX.md`; `brain/memory/CHANGELOG.md`; and `brain/maps/REPOSITORY_LOAD_MANIFEST.md`.
- Registry trees, recursively and in full: brain/registries/bugs/**, standards/**, decisions/**, discoveries/**, projects/**, templates/** and tools/**.
- Discover every registered Child from brain/registries/projects/INDEX.md; do not rely on a hard-coded chat summary.

## Parent Diskusi! load scope
Always load the Parent Brain set above. For cross-repository work, load each affected Child's local authority and active checkpoint, its load manifest, and the folder scopes relevant to the proposed change.

Diskusi is planning-only. It may update only text between the PARENT_DISKUSI_STATE_START and PARENT_DISKUSI_STATE_END markers in brain/operations/CHAT_TRANSFER.md and the corresponding current interaction snapshot in brain/operations/00_WORK_STATUS.md. It may not edit checkpoint metadata, execution evidence, the package outside those markers, or any other Parent/Child file. It must not modify any other Parent file or any Child Repository file.

## Parent Eksekusi! load scope
Load the active READY Parent package and its exact per-repository allowlists. For architecture work, also load docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md and the current recursive trees for every named repository.
Load all Parent files and registry trees relevant to the READY parent package. For every named Child, load that Child's manifest and recursively load the complete folders that own the allowlisted paths, plus connected callers, tests, configuration and safety/requirements records. A Parent package may span multiple repositories and may include Child App/Firmware implementation only when exact paths and operations are explicitly listed and the Child's stricter local requirements and safety controls remain satisfied.

## Authorization rule
The active Parent checkpoint is the only authorization for Parent-led cross-repository execution. The manifest never grants write permission. Do not infer permission to modify unlisted paths or perform physical, production, signing, release, flashing, device or other external side effects.
