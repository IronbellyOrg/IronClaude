# Findings for #804 (C23): Short overview file for each configured repo

Checked against master `f2894fc44f6e68a7dd6a78c75f59683cb0b5acb9` (HEAD of this worktree), 2026-11-24. Evidence run: `/sc:analyze src/superclaude/cli/issue_watch --focus architecture --depth quick` (`.dev/issuecleanup/a716/8/analyze/analyze-report.md`). Plan files read from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/` (SPEC = `spec/SPEC.md`, DEC = `DECISIONS.md`). Issue #804, umbrella #716 (body and its 2026-11-24 backlog review), #655 and #718 (comments) were read live.

## Relevancy

The need as written is mostly gone; a thin remainder is left.

- Nothing exists on master: Grep of `src`, `docs` and `tests` finds no `superclaude coordinator` verb group, and no `overview` field or file in `src/superclaude/cli/issue_watch` or `src/superclaude/cli/issue_pipeline`. The per-repo config rejects unknown keys (`src/superclaude/cli/issue_watch/cycle.py:59-72`, `:223-226`), so an overview key cannot be added without a loader change.
- What master does have for "which repos are served": `orca repo list` is read and filtered by `src/superclaude/cli/issue_watch/repos.py` (module docstring, lines 1-18: id, name, path, `owner/name` slug), the dispatcher `issue-watch run-all` (`src/superclaude/cli/issue_watch/cli.py:432`) and one generated per-repo config `issue-watch.d/<name>.json` (`src/superclaude/cli/issue_watch/generate.py:43`, `:199`). None of these holds a description of what a repo is for.
- Where the overview came from: issue #655 line 56 says the orchestrator repository `IronbellyOrg/IronOrchestrator` holds "the repo list, the repo-to-checkout map and an overview of each repo". The plan rejected that registry repository (D15 VERDICT:77 row C5 "Reject"; SPEC.md:201 FR-11 "no registry repository, no `repos.yaml`"; SPEC.md:83 D07 "Project-local coordinators ... no registry repository"). The home of the overview is therefore gone, and the item names no new home.
- The coordinator is project-local: one long-running session per project (SPEC.md:18; D07 at SPEC.md:83), given a `Coordinator` working branch and worktree (SPEC.md:18). It runs inside the repo it serves, so the repo's own `README.md` and `CLAUDE.md` are what it can read at intake. UNVERIFIED: that the Coder launch loads the repo's `CLAUDE.md` into the coordinator session (not checked; Coder code is outside this repository).
- The item's own research line says the overview it cites is "a daily-report input, not a per-repo description" (TECHREF line 810, checked: `.dev/brainstorms/20261120-pr686-unify/techref/OBSERVER-SWEEP-DASHBOARD-TECHNICAL-REFERENCE.md:810` is the `run.py refresh` stage list). The daily report is parked by the owner (2026-11-22 comments on #716 and #718; restore tracked in #720).
- The verb name collides with the plan: `repos` is already a verb of the planned `superclaude coordinator` group, and its job there is guarded config writing (SPEC.md:228 FR-26 lists `repos`; SPEC.md:299 SEC-10 "`repos` verbs refuse to write `reach_daily_max`, `grants`, `merge_safety_files`, `reviewers` without an accepted record"). The item gives it a different job (list repos with overview text).
- No merged PR delivers it: the #716 backlog review found no dedicated implementation PR.

## Value

- Gives: the coordinator reads one plain sentence per repo at intake; useful only if one coordinator serves several repos, which the plan does not do.
- Depends on it: nothing. No other item lists C23 as a prerequisite (#716 review, phase 3).
- Without it: the coordinator reads the repo's own docs inside its own checkout; nothing breaks. Cost of building it: a second store that can drift from the repo's README, plus a prompt-injection surface (below).

## Contradictions

- Against the removed registry design: the overview lived in the registry repository that D15 row C5 rejected (D15 VERDICT:77) and FR-11 forbids (SPEC.md:201). Building a separate overview file store re-creates part of it. The #716 backlog review (step 1) already asks to reconcile "C23's separate overview/registry assumption".
- Against SEC-16 (SPEC.md:305): "Let no GitHub text reach a prompt, typed line, mailbox subject or argv; only a pattern-checked builder's value does." An overview that the coordinator reads into its prompt is free text. It stays outside SEC-16 only if it is written locally by a person and never copied from a GitHub description; the item does not say who writes it. The item's own watch-out raises this and gives no rule.
- Against the verb plan: `repos` as a read-only list with overview text conflicts with FR-26 and SEC-10's `repos` as the guarded writer of per-repo config (SPEC.md:228, :299). One verb would have two jobs.
- Hook for "update when a repo is added or removed": SPEC.md:61 lists per-repo configs and `run-all` as planb-only items; they are on master now (`cli.py:432`, `generate.py`), and the only repo add/remove hook is `generate.py` creating `issue-watch.d/<name>.json` when it is absent (`generate.py:199`). Nothing there handles removal or a changed purpose.
- No conflict found with WORKER-CONTRACT.md (grep for `overview` finds nothing relevant).

## Conflicts with other open issues

- #716 (umbrella): parent; its review step 1 flags this item's assumption. Not a duplicate.
- #782 (C1, skill layout) and the skeleton items #785 (C4) and #787 (C6): block. The `superclaude coordinator` group does not exist until the skeleton is built, so `coordinator repos` has no home.
- #809 to #823 (watcher W1 to W15; read by title only): no overlap found; the watcher keeps the repo list from `orca repo list` and per-repo config.
- #718 (dashboard, D3): overlap in subject only. D3 asks where the report session and its state files live, a different store; it is "not being pursued" per the owner's 2026-11-22 comment.
- Checked all 140 open issues' text on 2026-11-24 for "overview" and `coordinator repos`: only #804, #716, #717 and #718 contain them, and the last three are copies of the #716 list text.

## Recommended priority

P3: nothing depends on it, the registry it came from was rejected, and the daily report that used overviews is parked.

## Recommended complexity and size

simple, S: one file per repo plus one list verb, once the `superclaude coordinator` group exists; the open design question (who writes it, where it lives) is the real cost.

## Suggested action

close as no longer relevant: the overview belonged to the rejected registry repository (D15 VERDICT:77, SPEC.md:201), the coordinator is project-local and reads its own repo, and the `repos` verb name is already taken by the guarded config writer (SPEC.md:228, :299). If the owner still wants a purpose line per repo, a single optional `description` key in the per-repo config (added with its loader change) is the smaller form. The owner decides.
