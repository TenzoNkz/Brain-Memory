# Shared Engineering Standards

These are the cross-project minimum standards for registered Tenzo repositories. Project-specific requirements and stricter safety controls remain authoritative.

## 1. Repository-first truth
Inspect the live branch, commit, tree, source, configuration, tests and workflow before making claims. Stale prompts, memory summaries and chat recollection are navigation aids, not implementation evidence.

## 2. Minimal-correct / anti-AI-slop
- Solve the demonstrated problem with the smallest maintainable change.
- Avoid unnecessary abstractions, dependencies, duplicated frameworks, generated filler and speculative features.
- Preserve product identity, existing architecture and owner-approved contracts.
- Prefer measurable acceptance criteria and evidence over aesthetic claims or vague "best practices".

## 3. Risk-adaptive review
Scale review depth to failure impact. Hardware, power, thermal, physical safety, security, authentication, firmware, release and migration work requires deeper analysis and fail-closed gates than low-risk documentation changes.

## 4. One canonical owner per fact
Project-local requirements, source behavior, hardware identity and validation evidence belong in the owning project repository. Brain-Memory stores distilled reusable lessons and links to local evidence. Avoid duplicate competing truth.

## 5. Bounded execution
Every execution task specifies one repository, objective, base SHA, exact allowed paths, exclusions, invariants, dependencies, acceptance criteria, required evidence and stop conditions. One Eksekusi command consumes one task only.

## 6. Evidence integrity
Distinguish owner-reported, source-inspected, datasheet-verified, static-checked, test-verified, CI-verified, build-verified and bench-verified evidence. A tool being listed is not installed; a workflow being defined is not passed; a compile is not physical validation.

## 7. Memory continuity
Record durable owner decisions, bugs, discoveries, rejected options, tool choices and blockers in canonical files. Keep checkpoints concise and current; preserve historical evidence in append-only logs or archives. Do not dump raw transcripts.

## 8. Shared bug intelligence
A meaningful bug triggers an applicability review across every body that may share the affected component, dependency, protocol or workflow. Applicable bodies must remediate; unaffected bodies must record why. No blanket copy/paste fix.

## 9. Shared tool/plugin management
A useful plugin discovered in one project must be evaluated by all other compatible projects. GLOBAL_REQUIRED tools must be adopted or blocked with evidence; RECOMMENDED tools must be evaluated. Compatibility, license, security, version pin and actual installation evidence are mandatory.

## 10. Tests and CI
Inspect workflow triggers, path filters, permissions and commands. Verify terminal results on the exact commit SHA. Report skipped, untriggered, blocked and not-run checks distinctly. Never rerun blindly.

## 11. Security and physical safety
Use least privilege, immutable dependency/action pins where practical, no secret leakage and explicit production/release gates. Software checks never prove electrical, thermal, mechanical or physical safety.

## 12. Change review and read-back
Re-fetch target SHA before writing, serialize changes to shared main, review the complete diff, preserve history and read back every changed file and final commit. Update the local inventory and canonical changelog.
