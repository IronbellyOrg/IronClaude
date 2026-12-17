# #790 (C9): Handoff prompt template: fixed nine-section order, Fixes or Refs rule, no secrets, hand-back round block, regression gate

Checked against master f2894fc44 (2026-11-24). Plan files read read-only from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`. Static analysis: `.dev/issuecleanup/a716/3/analyze/analyze-report.md`.

## Relevancy

Real for the Fixes/Refs rule; mostly premature for the rest.

On master:
- A fixed, tested template already exists, with a different shape from the item: `src/superclaude/cli/issue_pipeline/brief.py:52-80` builds the worker brief from `templates/worker-brief.txt` (31 lines: five fixed lines, `Command:` rows for research, spec, plan and debug). Closed slots only (issue number, stage word, route, nonce). Order and content are pinned by `tests/issue_pipeline/test_brief.py` (golden brief per status `:64`, fixed lines equal the contract text `:252`, no level slot `:228`). The brief has no goal section, no Orca-task-field section, no round block and no regression-gate line, and no row runs `/sc:implement`, a commit or a push (`worker-brief.txt:7,16`, `Outward actions: none`).
- The place where a PR body is written is the launch prompt's `submit` block: `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:30-36`, step 4 `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."`. It has no Fixes or Refs rule (grep of `src/superclaude` for closing keywords finds only `sc-closeout-protocol/PROVENANCE.md:48`). So a launched full-submit agent can write `Fixes #N` on a PR that does not finish the issue and GitHub closes it at merge. That is the live risk the item names.
- Backstop already on master: `/sc:closeout` reads the PR link as data (`closing`, `refs`, `none`), lets a model decide done, and reports `already_closed` and `left_open` (`sc-closeout-protocol/PROVENANCE.md:48`, `scripts/settle.sh:230,286,686,797`, `refs/settle.md:28`; PR #683). So the closeout half of S14-F27 exists. GitHub closing at merge still happens before closeout; nothing on master prevents it.
- No secrets line in the brief or the launch prompt (grep of `src/superclaude/cli/issue_pipeline`, `templates`, `WORKER-CONTRACT.md` found none).

Not on master: Fixes/Refs rule (S03-F20, S04-F28, S07-F25, S14-F27, S10-F53 all ask for it); the post-merge audit that flags `Fixes` on a PR with remaining items (S10-F53, audit AU rows FR-36, `SPEC.md:238`, not built); round block (S04-F24) because no hand-back loop exists (C18, #799; SPEC FR-35); regression-gate line and `worker_done` result (S02-F27) because no worker route runs `/sc:implement` (issue #733 open).

Eight of the nine feature rows repeat one rule (Fixes/Refs): S03-F20, S04-F28, S07-F25, S14-F27 and S10-F53 are the same sentence with different wording; one test covers them.

## Value

Fixes/Refs: protects an issue from being closed by a partial PR; today's only guard is the person reading the PR and closeout's model judgement afterward. Section order and golden tests: protect the template from drift (already true for the five fixed lines). Secrets line: low value alone; C21 (#802) already asks for secrets hygiene in what the coordinator writes. Round block and regression gate: no value until hand-back (C18) and an implementation worker exist; building them now creates untested text. Depends on it: C11 (#792, `worker_done` carries the gate result), C18 (#799), C25 (#806, template tests). Without the Fixes/Refs line, the risk stays in the `submit` block of `launch-prompt.md` only for runs started with `--submit`; level-none workers cannot open PRs.

## Contradictions

1. Closed-slot rule: `brief.py:1-10` states "No issue text can reach the brief: the template holds every other character". The item's "tells the worker ... only when the PR fully delivers the issue's own criteria" needs the worker to know the criteria; it can read them from `issue-summary.md` without the brief carrying text, so no conflict if the rule stays a fixed sentence. A template slot filled with criteria text would break SEC-16 (no GitHub text in a typed line; cited in `SPEC.md` rows SEC-16 and the item C10 watch-out) and the `test_output_holds_only_template_characters_plus_the_issue_number` test (`tests/issue_pipeline/test_brief.py:123`).
2. "Fixed nine-section order" versus the brief of master (five fixed lines plus `Command:` rows, `WORKER-CONTRACT.md:203-217` "Brief layout" and `:313-335` template). The nine sections come from design 655; the contract's brief layout is the owner-accepted shape (D15 VERDICT.md:96, "D12 ... Adopt with change"; the check-in itself adopted, the template unspecified). Adopting nine sections replaces the contract layout and needs an owner ruling; it is not required to deliver Fixes/Refs.
3. Regression gate (S02-F27): level-none rows run only `/sc:` research, design, brainstorm, workflow and troubleshoot commands and stop before `/sc:implement` (`WORKER-CONTRACT.md:297`); a "run the regression gate" instruction has nothing to gate. Not a conflict, a missing prerequisite (#733).
4. Hand-back round block (S04-F24): D15 R-6 and QG1 OD-2 (`debates/QG1/VERDICT.md:27`: round 2 re-plans and the person re-approves; the owner's cheaper alternative (b) carries the remaining list in the round block) were not answered. The cap number 3 is labelled "not measured" (`SPEC.md:237`, FR-35). Unresolved owner decision, not a contradiction.
5. Orca task-field names (S04-F22): UNVERIFIED against Orca's current skill (the item says so). `orca orchestration worker-start --help` lists `--task-title`, `--spec`, `--deps`, `--comment`; it names no "target, change, constraints, ownership, observable acceptance" fields. Do not pin those names.
6. S10-F53 (audit flags `Fixes`): audit AU1 to AU8 are in the plan (FR-36, `SPEC.md:238`) but not built; it belongs with the merge gate (C16, #797) and closeout.
7. Nothing found against WC-8 or WC-13 (a command or worker never starts workers): templates here are text only.

## Conflicts with other open issues

- #792 (C11, validate `worker_done`): overlap on S02-F27 (the regression-gate result in `worker_done`); build the field once in C11, the instruction line in C9.
- #799 (C18, hand-back rounds): blocked by; S04-F24 depends on the round loop.
- #797 (C16, merge gate) and #798 (C17): S10-F53's post-merge audit belongs there.
- #806 (C25, template tests): overlap; the golden tests of C9 are the first of C25's per-template tests.
- #802 (C21, text hygiene and no secrets): overlap on S04-F26; keep the secrets line in one place.
- #771 (wire closeout and worktrees into the finish): related; closeout's `already_closed` and `left_open` are the finishing side of the Fixes/Refs risk.
- #733 (unattended mode for `/sc:implement`): blocks S02-F27 and any implementation worker brief.
- #776 and #773: related (the plan-approval and setup routine); no direct conflict.
- #790 and #716: umbrella; C9's own related item is C11 (#792).

## Recommended priority

P2: the Fixes/Refs sentence protects against a real wrong-close and is a few lines in `launch-prompt.md`; the rest has no consumer yet.

## Recommended complexity and size

medium, M: Fixes/Refs plus golden tests alone is simple and XS; the full item (nine-section template, round block, regression line, audit) is complex and L; sizing the whole item at M assumes the rest is deferred.

## Suggested action

keep open with changes: (1) cut the item to the Fixes/Refs rule plus the no-secrets line and its golden tests, placed in the two real PR-writing places (`launch-prompt.md` `submit` block and the worker brief template); (2) defer S04-F24 to C18 (#799), S02-F27 to C11 (#792) and #733, and S10-F53 to C16 (#797); (3) drop the "nine sections" and the Orca task-field names unless the owner rules otherwise; (4) state in the skill, as S07-F25 asks, that no script checks the Fixes/Refs choice.
