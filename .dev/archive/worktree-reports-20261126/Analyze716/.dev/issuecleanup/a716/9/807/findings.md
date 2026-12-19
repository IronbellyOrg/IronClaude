# Findings: issue #807 (C26) Build process for the coordinator pull requests and the local end-to-end gate

Read on 2026-11-24 against master `f2894fc44` (origin/master equals HEAD). Plan files from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/` (`<W>`).

## Relevancy

Most of this item already exists as practice or as CI on master; only two parts are new.
- S12-F4 (plan with `/sc:workflow`, build with one `/sc:implement`, ledger shows QA passed, ledger staged under `.dev/tasks/`): the item itself says it is "a reminder, not a new design". It is the owner's global rule (CLAUDE.md "How to choose a workflow", level 3) and `.dev/tasks/` staging is a standing project rule (project CLAUDE.md "`.dev/tasks/` Is Always Staged"). Nothing on master checks that a PR body links a ledger: `grep -n -i ledger .github/PULL_REQUEST_TEMPLATE.md src/superclaude/pr_submit/*.py` prints nothing. So only the "link the ledger in the PR body" check is missing.
- S12-F18 (`make lint`, `ruff format --check src/ tests/`, `make verify-deps` before a PR is opened): CI already runs all three on every PR to master or integration: `.github/workflows/test.yml:100-102` (`ruff check src/ tests/`), `:104-106` (`ruff format --check src/ tests/`), `:116-123` (`make verify-deps`), plus `make lint-architecture` at `:133-135`. This resolves the item's "UNVERIFIED whether CI already runs these". The item's note about `make format` is correct (`Makefile:53-55` runs `ruff format .`, which rewrites files). Note `make lint` (`Makefile:48-50`) is `lint-architecture` plus `ruff check .` on the whole repo, not the same as CI's `src/ tests/`. The PR template already has a generic "Lint/Format/Typecheck all pass" line (`.github/PULL_REQUEST_TEMPLATE.md`, Code Quality).
- S12-F20 (state in the PR body why a generator-side constraint was not enough): already enforced. `.github/workflows/contract3-generator-constraint-lint.yml` triggers on PRs touching `**/gates.py`, `**/structural_checkers.py`, `**/*_validator.py` (lines 26-29 of the file's `on.paths`) and requires the exact H2 `## Generator-Constraint Considered` (job name "Generator-Constraint Considered (Contract #3)"). Nothing to build; the item's third "also" line only asks that this check be green.
- S14-F1 (run the local throwaway end-to-end tests that apply and paste results into the PR before the PR adding `/sc:coordinator`): real and new, but the tests are unbuilt and unrun. `SPEC.md` section 13.2 says "Nothing below has run" and holds the live test table. The plan adopts "G1 tests T1-T13" with changes (`SPEC.md:467`: T1, T3, T4, T8, T10, T11 logic rewritten, T12 for hand-back); the design text that defined them was removed from master by PR 700 (`SPEC.md:756-762`, Appendix B). The #716 backlog review (2026-11-24, step 4) also keeps "throwaway end-to-end checks for retained lifecycle behavior". Only T13 (`tests/coordinator/test_merge_path.py`, `SPEC.md:498`) is pinned in the current plan. UNVERIFIED: where the T1-T12 definitions live now (the archive branch `clayphi/archive-orchestrator-655-20261120`, per `SPEC.md:758`).
- S14-F3 (a documented set of throwaway repos, one per org the work covers, with throwaway issues and PRs): real and new; none exists. Creating them is an outward GitHub action that needs the owner's go.
- Related fact: PR 686 (the watcher rewrite the plan builds on) is now CLOSED (`gh pr view 686`: CLOSED, draft), while PRs 700 and 701 are merged. The stage table still names "PR 686 adapted" (S11), so the stage list this item hangs on is itself being re-planned (see #761 and #777).

## Value

- Gives: a repeatable build gate for the coordinator PRs (S13 to S15, `SPEC.md:497-499`) and recorded e2e evidence; the main value is S14-F1 and S14-F3, because the plan's own live tests have never run (`SPEC.md:698`) and D07 `VERDICT.md:29` already quotes an unrun local check.
- Depends on it: S14 and each S15 PR (the PRs that add `/sc:coordinator`), and S17's enable decision.
- Without it: the code PRs still get CI lint, format, deps and Contract 3 checks, and `/sc:implement` still produces ledgers; what stays worse is the lack of recorded e2e proof and a ledger link in PR bodies.

## Contradictions

- Plan decision OA-19 (`SPEC.md:582`): "at most one throwaway repo after the shadow run, cap 1" is about switching a repo ON for the poll, not about test repos; no direct conflict, but S14-F3's "one in each org the work covers" has no plan source and should be reconciled with OA-19 before repos are created. UNVERIFIED which orgs "the work covers".
- WORKER-CONTRACT.md WC-9 (`~/.claude/WORKER-CONTRACT.md:41-45`): a worker never runs `git add`, including `.dev/tasks`; the coordinator stages it. The item's "ledger is staged under `.dev/tasks/`" is consistent only if the coordinator or a person stages it, not the worker that builds the PR. Wording should say who stages.
- WC-9 also makes every outward action off for a worker, so creating throwaway repos and running live tests that write to GitHub (`SPEC.md:700` "needs the owner's go") cannot be done by a worker: a person or the coordinator after the owner's go.
- Otherwise none found (checked `DECISIONS.md` and `SPEC.md` for "throwaway", "lint", "verify-deps", "ledger").

## Conflicts with other open issues

(`gh issue list --state open`, 140 open)
- #716: parent; the review there says C26 "applies to every pull request".
- #761 (watcher and coordinator: potential gaps) and #777 (map the whole chain, decide what to automate): overlap in what to automate in the build chain; may change the stage list C26 refers to.
- #774 (docs refresh for the watcher and coordinator): different subject, no conflict.
- #782 (C1) .. #808 (C27): C26 is blocked by none, but its S14-F1 evidence is only produced once the S14 PR exists; it is a rule for all of them, not a dependency.
- #721 (claim pipeline estimates time and complexity): no conflict.

## Recommended priority

P3: three of the five lines already hold (CI and Contract 3, owner rule); the new parts (e2e evidence, throwaway repos) only matter when S14 starts, which is Phase 2 and not started.

## Recommended complexity and size

medium, M: no large code, but S14-F3 needs owner decisions and outward GitHub actions (create repos), and S14-F1 needs the unbuilt live tests. The part that is only text is XS (PR template lines).

## Suggested action

keep open with changes: (1) drop S12-F18 and S12-F20 as already enforced by `test.yml` and the Contract 3 workflow (cite them); (2) keep S12-F4 as one PR-template line asking for the ledger link, with the staging line saying the coordinator or person stages `.dev/tasks`; (3) keep S14-F1 and S14-F3 but mark them "do when S14 starts" and need the owner's go for the repos; (4) re-check the stage names against the plan after PR 686 was closed.
