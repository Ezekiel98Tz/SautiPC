# Architecture Decision Records (ADRs)

This folder records significant technical decisions made by the SautiPC team. An ADR explains **why** a design was chosen so future members and coding agents can understand the reasoning, revisit it deliberately, and avoid repeating old debates.

Significant decisions include (but are not limited to): architecture boundaries, dependencies, database schema/migrations, speech/ML engine selection, confidence/confirmation policies, adaptive retraining rules, and repository/tooling conventions.

## Index

| ADR | Title | Status | Date |
|---|---|---|---|
| [0001](0001-layered-foundation-and-entry-points.md) | Layered foundation and thin entry points | Accepted | 2026-12-28 |
| [0002](0002-configuration-and-logging.md) | Local configuration and standard-library logging | Accepted | 2026-12-28 |
| [0003](0003-sqlite-connection-and-migrations.md) | SQLite connection foundation and versioned migrations | Accepted | 2026-12-28 |
| [0004](0004-pyside6-shell-and-startup-verification.md) | PySide6 shell, startup verification and foundation tooling | Accepted | 2026-12-28 |
| [0005](0005-repository-hygiene-and-branching.md) | Repository hygiene, default branch and `.idea/` handling | Accepted | 2026-12-28 |
| [0006](0006-github-collaboration-workflow.md) | GitHub collaboration workflow and protected `main` | Accepted | 2026-12-28 |

## When to write an ADR

Write (or update) an ADR when a decision:

- changes architecture, module boundaries, data flow or safety controls;
- adds, removes or replaces a dependency or external tool;
- changes the database schema strategy, migration rules or data retention;
- selects an ASR/ML approach, threshold policy or adaptive-update rule;
- changes repository, branch, testing or release conventions.

Small local refactors that do not change these concerns can stay in code review and `PROJECT_PLAN.md` change history.

## Required sections

Every ADR should include:

1. **Problem / context** — what needs to be decided and why it matters.
2. **Alternatives considered** — realistic options, including the option of doing nothing where relevant.
3. **Selected approach** — the decision in concrete terms.
4. **Reason for selection** — why this option fits SautiPC's goals, safety rules and team context.
5. **Consequences and trade-offs** — benefits, costs, restrictions, follow-up work and known limitations.
6. **Status and ownership** — proposed, accepted, superseded or deprecated; who owns it and what evidence/verification exists.

## Conventions

- File name: `NNNN-short-kebab-case-title.md` using the next four-digit number.
- ADRs are append-only in spirit: do not rewrite an accepted decision silently. Add a new ADR that supersedes it and update the old record's status and link.
- Keep the language clear enough for students who are still developing their engineering judgement; explain jargon the first time it is used.
- Link related ADRs, `PROJECT_PLAN.md` decision IDs (`TD-xxx`) and relevant source/tests.
- ADR acceptance follows the team's review rule in `CONTRIBUTING.md`: at least one other member reviews safety/architecture/database decisions.
