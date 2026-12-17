> **Updated 2026-12-03 after a relevance review.** Three of the five rows (the lint, format and dependency checks, the Generator-Constraint heading check, and the plan-then-implement routing) are already enforced by CI and by the routing guide, so they are marked as covered below. The plan files named here are now in the repository on `integration`, and the coordinator skill and the Orca guide load now have their own issues (#782 and #785). The original text is in the issue history.

## What was tried
This is item C26 of the coordinator issue #716 (next release: the features of issue 655 that the current plan does not cover), split out so it can be built and tracked on its own. Issue 655 was split into its 14 sections and one analyst per section classified every design feature against the unification spec and its decision record; this item is one of the features that were found missing. Nothing in this item is built yet. #716 stays the umbrella issue: its closing review holds the build order, the phases and the open owner decisions.

## Relevant files and links
- Parent issue: #716 (this item is a sub-issue of it). Sister issues of the split: watcher #717, TUI dashboard #718. Source design: #655.
- Current plan (in the repository on `integration`): `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` (stages S0 to S17, Appendix B after PR 700), `.dev/brainstorms/20261120-pr686-unify/DECISIONS.md` (43 recorded decisions), `.dev/brainstorms/20261120-pr686-unify/debates/*/VERDICT.md`, `.dev/brainstorms/20261120-pr686-unify/spec/FOLLOW-UPS.md`.
- Per-section analysis with every row, status and evidence (in the repository on `integration`): `.dev/implement/reference-our-research-a-3463b8ef/sections/section-01.md` to `section-14.md` (check that all 14 files are present before relying on them; sections 12 and 14 are).
- Pull request 697 (closed unmerged revert of PR 682, replaced after PR 700 by PR 701) and the follow-up issues 698 and 699 come from the same review work.
- Related issues: #782 (C1, the coordinator skill) and #785 (C4, load Orca's own orchestration guide at run time) are open and approved to go ahead (recorded on #716 on 2026-12-02); the "`/sc:coordinator` PR" gate in S14-F1 should attach to them. #772 (stage flow through the watcher) owns the stage flow. #954 and #771 touch the same finish and ledger area (related only, nothing to merge). #837 covers rulesets on the other IronbellyOrg repos, which bears on how many organizations S14-F3 needs. Coordinate with these; do not merge or close any of them from here.

## Done when
The item below is built, tested and checked against its own lines, or the owner records in chat that it is dropped. The text is copied from #716, with the status of each row added where the review found it already covered.

### C26. Build process for the coordinator pull requests and the local end-to-end gate (655 section 12, 14; rows S12-F4, S12-F18, S12-F20, S14-F1, S14-F3)
  - What to build: Each stage PR of section 8.2 is planned with `/sc:workflow` and built with one `/sc:implement` run whose ledger shows per-task QA passed, and the ledger is staged under `.dev/tasks/`.
    - Status 2026-12-03: planning and building through `/sc:workflow` then `/sc:implement`, and opening with `/sc:pr-submit --monitor 3`, is already the routing rule (`src/superclaude/core/HOW-WE-WORK.md` level 3). What is not there is a line in `.github/PULL_REQUEST_TEMPLATE.md` asking for the ledger path under `.dev/tasks/` and a statement that every task shows QA passed. That one template line is what is left of S12-F4.
  - Also in this item:
    - S12-F18: Every stage PR also passes `make lint`, `uv run ruff format --check src/ tests/` and `make verify-deps` before it is opened.
      - Status 2026-12-03: already covered. `.github/workflows/test.yml` runs `ruff format --check src/ tests/` (line 106) and `make verify-deps` (line 123), and `.github/workflows/README.md` lists them (lines 18 and 20). Only the author's local run before opening is not enforced; decide whether that needs more than the CI result.
    - S12-F20: Stage PRs that touch a gate or validator file state in the body why a generator-side constraint was not enough, under the exact heading the workflow checks.
      - Status 2026-12-03: already built. `.github/workflows/contract3-generator-constraint-lint.yml` (check name `Generator-Constraint Considered (Contract #3)`) requires the `## Generator-Constraint Considered` section on PRs that touch `gates.py`, `structural_checkers.py` or `*_validator.py`. Nothing is left to build.
    - S14-F1: Before the PR that adds `/sc:coordinator` (S14, and each S15 PR) is opened, the author runs the local throwaway end-to-end tests that apply to that PR and pastes the pass or fail result of each into the PR description.
      - Note: no `/sc:coordinator` command or skill file exists on `integration` yet. The coordinator skill is #782 and the Orca guide load is #785; see "Open decisions for the owner" for how this row should be worded now. `docs/designs/issue-pipeline-fu1.md` (owner-run throwaway-issue runbook for the issue pipeline) is the closest existing model.
    - S14-F3: Provide and document a set of throwaway repos, one in each org the work covers, with throwaway issues and PRs that the local tests T1 to T13 can use and that are closed afterwards.
      - Note: this part needs GitHub repositories created outside this repository and an owner decision on how many organizations are needed.
  - Done when: every stage PR body links its `/sc:implement` ledger and the ledger lists every task as QA passed.
    - also: each stage PR body records a pass for those three commands next to MC-1 to MC-12.
    - also: the `Generator-Constraint Considered (Contract #3)` check is green on each such PR (already enforced by the workflow above).
  - Research and debate results from our documents:
    - S12-F4: SPEC.md:372 "The state of its `/sc:implement` run is UNCLEAR and must be re-checked ... the ledger ... ends `T28: complete`, `FINAL: pass`"; this shows an `/sc:implement` ledger is the practice but its state was disputed, which is the reason a "ledger shows QA passed" check has value.
    - S12-F20: .github/workflows/contract3-generator-constraint-lint.yml:46 "this PR touches a validator/gate surface (gates.py / structural_checkers.py / *_validator.py) but the PR body lacks a '## Generator-Constraint Considered' section".
    - S14-F1: .dev/brainstorms/20261120-pr686-unify/debates/D07/VERDICT.md:29 quotes Clay's own design: "UNVERIFIED and ... the first local end-to-end check" (Clay's design already admitted its claims rested on an unrun local check). SPEC.md:698 "Nothing below has run."
  - Watch out:
    - S12-F4: The owner's global rule already routes planned work through `/sc:workflow` then `/sc:implement` (CLAUDE.md "How to choose a workflow", level 3), so this is a reminder, not a new design. `.dev/tasks/` must stay staged (owner rule).
    - S12-F18: Only `ruff format --check src/ tests/` is not a Makefile target (`make format` rewrites files, Makefile:53-55); a builder must run the check form, not `make format`. CI does run these checks (see the status above).


## Open decisions for the owner
1. Does C26 still apply as written? Options: (a) shrink it to the PR template line for the ledger, plus the throwaway-repo set and the pre-PR local end-to-end results for the coordinator PRs; (b) keep it whole; (c) drop it.
2. How should the "S14 and S15 PRs" gate be worded now, since the coordinator skill is #782 and the Orca guide load is #785? Options: (a) attach the gate to #782 and #785 and keep the stage names only as history; (b) keep the S numbers and say which plan version they refer to; (c) drop the gate.
3. Are throwaway repositories in several organizations still wanted? Options: (a) one throwaway repo in one organization; (b) one in each organization the work covers (the original text); (c) none, and use a runbook like `docs/designs/issue-pipeline-fu1.md` instead.
4. The ids MC-1 to MC-12 and T1 to T13 come from `SPEC.md` in the plan files. Are they still the current checks? Options: (a) yes, keep them; (b) name the end-to-end checks again for #782 and #785.

## Pick-up note
- Read the review at the end of #716 first: it holds the build order, the three phases and the owner decisions that gate this item. The related-item ids above (C numbers) refer to the sibling sub-issues of #716.
- The plan files named above are in the repository on `integration`; whether they still describe the current plan is open decision 2 and 4.

