# Knowledge Record Template

Use this copy-ready structure for a durable owner decision, discovery, reusable engineering lesson, risk or change.

## 1. Record identity

| Field | Value |
|---|---|
| Stable ID | FIND-XXX-NNN / DEC-XXX-NNN |
| Title | <short, specific title> |
| Date recorded (Asia/Jakarta) | YYYY-MM-DD |
| Project(s) | Brain-Memory / JE X FYZ / LOGOS S10 / other |
| Record type | DECISION / FINDING / LESSON / RISK / CHANGE |
| Status | DRAFT / OPEN / OWNER-DECIDED / VERIFIED / SUPERSEDED |
| Confidence | HIGH / MEDIUM / LOW |

## 2. Statement

> **Durable statement:** <one precise, standalone fact, decision or lesson.>

Separate verified facts from owner reports, assumptions and hypotheses. Do not embed multiple unrelated findings in one record.

## 3. Provenance

| Field | Evidence |
|---|---|
| Source repository | <owner/repository> |
| Branch | <branch> |
| Exact commit SHA | <40-character SHA or NOT AVAILABLE> |
| Source path / section | <file path and section or line range> |
| External source / datasheet | <official URL, exact revision, or NOT APPLICABLE> |
| Evidence class | OWNER-DECIDED / OWNER-REPORTED / SOURCE-INSPECTED / etc. |
| Reproduction / proof | <steps, test, log, diff, measurement, or NOT RUN> |

## 4. Applicability

| Project body | Classification | Technical reason / evidence |
|---|---|---|
| JE X FYZ | GLOBAL_REQUIRED / REQUIRED_IF_AFFECTED / PROJECT_LOCAL / NOT_APPLICABLE / UNVERIFIED | <reason and source> |
| LOGOS S10 | GLOBAL_REQUIRED / REQUIRED_IF_AFFECTED / PROJECT_LOCAL / NOT_APPLICABLE / UNVERIFIED | <reason and source> |
| Other registered body | <classification> | <reason and source> |

**Reusable across projects?** YES / NO / CONDITIONAL

**Required adaptation:** <describe what must change for each compatible body.>

## 5. Impact and follow-up

| Item | Record |
|---|---|
| Severity / impact | <severity and affected system> |
| Affected Brain files | <canonical files> |
| Affected project files | <canonical local evidence paths> |
| Risks / conflicts | <residual risk or NONE> |
| Required owner decision | <decision or NONE> |
| Next action | <bounded follow-up or NONE> |
| Verification required | <specific check and expected evidence> |

## 6. Closure evidence

| Body | Implementation commit | Test / CI / bench evidence | Disposition |
|---|---|---|---|
| JE X FYZ | <SHA or NOT APPLICABLE> | <run, result, or NOT RUN> | OPEN / VERIFIED / NOT_APPLICABLE |
| LOGOS S10 | <SHA or NOT APPLICABLE> | <run, result, or NOT RUN> | OPEN / VERIFIED / NOT_APPLICABLE |

## Update discipline

- Keep the record concise and independently understandable.
- Link to the canonical project document instead of copying detailed project-local requirements.
- Never invent a commit, test, CI result, measurement or datasheet.
- Update MEMORY_INDEX.md when a canonical file is added or changes role.
- Update CHANGELOG.md when global policy, structure or shared capability materially changes.
