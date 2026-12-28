# ADR 0006: GitHub Collaboration Workflow and Protected `main`

- **Status:** Accepted
- **Date:** 2026-12-28
- **Owner:** All three team members; coordination by Abubakari Sued
- **Related plan items:** TD-013; `CONTRIBUTING.md` Sections 3–5; `AGENTS.md`; `.github/` templates

## Problem / context

SautiPC is a shared GitHub repository with three team members working on safety-sensitive, interrelated components (speech, ML, GUI, database and Windows automation). The repository started with a single `main` branch and no enforced GitHub collaboration rules. Without a clear workflow:

- unreviewed or accidental changes could reach stable code;
- team members might overwrite or diverge from each other's work;
- review could become one person's responsibility, reducing learning and bus factor;
- force pushes or branch deletion could destroy history;
- pull requests and issues could omit tests, documentation or safety considerations.

The team needs a lightweight workflow that protects `main` while remaining practical for a final-year academic project and teaching all members to review engineering work.

## Alternatives considered

1. **Direct pushes to `main` with informal chat coordination.** Lowest overhead, but provides no review gate, weakens traceability and risks breaking the stable branch — especially for safety-critical automation/validation changes.
2. **Full GitFlow (`develop`, `release/*`, `hotfix/*` branches).** Strong release separation for large products, but excessive ceremony for a three-member project with a single desktop application and no production release pipeline yet.
3. **Short-lived task branches plus reviewed pull requests and protected `main` (selected).** Uses `feature/`, `fix/`, `docs/` and `test/` branches, at least one teammate approval, repository templates and branch protection. Small enough for students to follow, strict enough to protect stable code and teach review skills.

## Selected approach

- **`main`** is the stable, reviewed branch and must not receive direct pushes, force pushes or deletions.
- **Task branches** follow the approved types:
  - `feature/<task-name>` for new features and implementation tasks;
  - `fix/<task-name>` for bug/safety/regression fixes;
  - `docs/<task-name>` for documentation-only changes;
  - `test/<task-name>` for testing-only changes/evaluation harnesses.
- **Pull-request workflow** (documented fully in `CONTRIBUTING.md` Section 3.2):
  1. Pull latest `main`.
  2. Create a task-specific branch.
  3. Implement only the assigned task.
  4. Run relevant tests and record actual results.
  5. Update documentation and `PROJECT_PLAN.md` honestly.
  6. Commit using meaningful Conventional Commit messages.
  7. Push the task branch.
  8. Open a PR against `main` using `.github/PULL_REQUEST_TEMPLATE.md`.
  9. Request review from a teammate.
  10. Resolve feedback and merge only after approval.
- **Synchronization without rewriting shared history:** fetch regularly; for pushed/under-review branches, merge `origin/main` into the branch and push normally. Rebase only a local unpushed branch. Never force-push `main` or shared branches.
- **Team review responsibilities:**
  - Abubakari Sued — Technical Lead: architecture review, integration and final technical approval.
  - James Mwanjotile — ML/data review, dataset and classifier contributions.
  - Daniel Emmanuel — GUI, application functionality, database and testing contributions.
  - All members review changes beyond their main area; no single person is the only reviewer or the only person expected to understand the code. Every PR requires at least one approval from a teammate other than the author.
- **Repository templates:**
  - `.github/PULL_REQUEST_TEMPLATE.md` — summary, related task/phase, implementation details, tests performed, documentation updated, screenshots where relevant, reviewer checklist.
  - `.github/ISSUE_TEMPLATE/feature_request.md` — scoped task/problem/acceptance criteria/risks/tests/docs.
  - `.github/ISSUE_TEMPLATE/bug_report.md` — actual vs expected behaviour, reproduction, environment, evidence, safety impact.
- **Main branch protection to enable in GitHub repository settings:**
  - require a pull request before merging;
  - require at least one approval;
  - block force pushes;
  - restrict deletions of `main`.

## Reason for selection

- **Protects stable code:** every change to `main` is reviewed and backed by recorded tests/evidence.
- **Learning and shared ownership:** all members practise reviewing code, asking questions and explaining engineering decisions across areas rather than leaving review to one person.
- **Traceability:** PRs and issues link each change to a `PROJECT_PLAN.md` task, tests, documentation and safety considerations.
- **Low ceremony:** four simple branch types and a short PR template fit the team's size without introducing release branches they do not need.
- **History safety:** merge-based synchronization and no force pushes on shared branches prevent lost work.

## Consequences and trade-offs

- Even small documentation fixes require a branch and PR, adding a little overhead compared with direct commits; this is accepted to keep `main` consistently protected.
- At least one teammate must be available to review before merging; PRs should stay small and reviewed promptly to avoid blocking progress.
- Branch protection is a GitHub repository setting, not something stored in Git files. It must be configured by a repository owner/admin in the GitHub UI; until then the workflow relies partly on team discipline. The current environment had no GitHub CLI or authenticated token, so automatic configuration was not performed.
- If administrators are allowed to bypass protection, the rules can be bypassed in emergencies; the recommended configuration keeps bypass disabled or tightly controlled.
- Feature branches must be synchronized carefully; developers should prefer merging `origin/main` over rebasing pushed branches, which may add merge commits to history.
- Documentation and workflow expectations must be followed consistently; reviews check readability, WHY-comments, tests and honest `PROJECT_PLAN.md` updates.

## Verification / references

- Policy and templates: `CONTRIBUTING.md` §3–§5, `AGENTS.md`, README contribution reference, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/ISSUE_TEMPLATE/bug_report.md`.
- Repository metadata inspected: `origin` = `https://github.com/Ezekiel98Tz/SautiPC.git`; default branch `main`; public repository; no branch rules detected via unauthenticated public API; GitHub CLI not installed and no token available.
- Manual GitHub settings still required (as listed above) because protection changes need authenticated repository-owner/admin access.
