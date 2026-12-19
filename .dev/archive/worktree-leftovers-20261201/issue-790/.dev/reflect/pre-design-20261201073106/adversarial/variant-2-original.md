persona: qa
model_class: opus
model: claude-gw-tier1a

# Pre-execution re-review of the issue 790 tasklist (regenerated plan)

**Result: PASS.** No Blocking finding stands. The plan fixes all four earlier Blocking findings (F1, F2, F4, F5) and answers every earlier Medium and Note. It keeps F3's zero-failure baseline. The fresh walk through Tasks 1 to 11 found 4 Medium findings and 5 Notes. None makes an acceptance check impossible when the plan is read sensibly, and the stop-and-report rule (plan:29) covers an executor who reads them strictly.

Path key: PLAN = /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-072839/TASK-WF-design-20261201-072839.md, SRC = source.md in the same folder, SPEC = /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md, LP = src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md, ORCA = src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py, TIP = tests/skills/test_issue_protocol.py, TOW = tests/skills/test_issue_orca_worktree.py, TWC = tests/skills/test_worker_contract.py (all under /home/coder/workspaces/worktrees/IronClaude/issue-790/).

## Findings

| id | grade | claim | evidence (file:line read) | consequence if uncorrected |
|---|---|---|---|---|
| M1 | Medium | The command-line refusal part of T10 is never specified. Task 6 tells the executor to write only two kinds of T10 case: direct calls that raise `ValueError`, and flag values that exit 2. Task 9's first bullet then depends on "the refusal part" of T10 (a refusal prints `{"status": "failed"}` and writes no file), but no task adds that case. Task 9 does not edit tests. If the executor does add a command-line refusal case, T10 still fails at Task 8, because `--round` is not a known option until Task 9 and argparse exits 2. Task 8's "the direct-call part of T10 passes" then cannot be seen in a pytest result, since T10 is one function. The spec's "no file written" clause for T10 is also missing from Task 6. | PLAN:98, :102, :128, :140; SPEC:254; ORCA:912-913, :2007-2016; TOW:1208 | Task 9's refusal check has no test behind it, so it is either checked by hand or left unchecked. T14 still shows that the flags exist. Fix: in Task 6, list T10's command-line refusal cases (round 2 with no prior, round 1 with a prior, a repeated prior), each expecting `status: failed` and no `--out` file. Change Task 8's bullet to "T10's direct-call assertions pass (T10 as a whole passes at Task 9)". |
| M2 | Medium | T13 does not say which level it renders. The spec's T13 is "`--round 2` with and without `--submit`: none of `PR_TOKENS` outside the `submit` text". At level `worktree`, the prohibition line holds `git commit`, `git push` and `/sc:pr-submit`. The existing `test_pr4` exempts that line for this reason. If T13 renders level `worktree`, it can never pass, and Task 8's "T13 passes" stalls. | PLAN:98, :128; SPEC:257; LP:27; TOW:1182-1193 | An executor who reads "without `--submit`" as "every level" writes a test that cannot pass. Fix: in Task 6, say that T13 renders level `full` both with and without `--submit`. |
| M3 | Medium | The final checks are weaker than the Goal. The Goal says "every existing pinned test still passes", but Task 10 runs only the six named files. Other test files read the files this plan changes: tests/skills/test_issue_worker_agents.py and tests/skills/test_model_alias_policy.py (both scan sc-issue-protocol), tests/commands/test_issue_command.py and tests/hooks/test_launch_level_observations.py (both name launch-prompt.md). Also, "no test id that passed ... fails or is skipped" does not catch a test id that disappears, and Task 7 may rename one. | PLAN:15, :111, :150, :155; Grep results for sc-issue-protocol and launch-prompt.md under tests/ | A break in a test file outside the six would ship unnoticed, and a vanished baseline id passes the check. I found no actual break in those files. Fix: add `uv run pytest tests/skills tests/commands tests/hooks -q` (or `make test`) to Task 10. Also require every baseline id to be present, except the one rename Task 7 allows. |
| M4 | Medium | One Task 11 check asks for an issue number that does not exist. Task 11's bullet says "It names each deferred item with its issue number". The task text itself lists the closeout audit as "a new issue ... pending ruling R4", which has no number. | PLAN:161, :165; SPEC:325 | A strict checker cannot meet the bullet for the audit item and would stop under PLAN:29. Fix: "names #792, #733 and #799 with their deferred items, and the closeout audit as a new issue pending ruling R4". |
| N1 | Note | One line-shift range in the Constraints is off. It says Task 7 moves test_issue_protocol.py lines "below line 309" down by one. Inserting "round" after "full" (line 298) moves every line from 299 down. No later task cites lines 299 to 309. | PLAN:28; TIP:298-299 | Wording only. |
| N2 | Note | The naming rule ("round2"/"round3" only with "handback") is checked at the wrong time. The bullet sits in Task 1, where no round test exists yet. The names Task 6 spells out already comply. | PLAN:44, :98; SRC:35 | The check is empty when it runs. |
| N3 | Note | The rename condition in Task 7 cannot be met as worded. Task 7 renames the block-list test only if "nothing else cites it". The plan, the spec, source.md and older .dev/ logs all cite the name, so the rename never happens. Keeping the name "ten_blocks" with 14 blocks breaks no test. | PLAN:111 | The test name stays out of date. Fix: say whether .dev/ mentions count. |
| N4 | Note | T2 drops one spec duty. The spec says T2 states that the "with issue <N>" ban does not forbid `fix` as a conventional-commit type. Task 1's description of T2 leaves this out. | SPEC:164; PLAN:37 | A clarifying assertion or comment from the spec is lost. |
| N5 | Note | Two task cross-references are loose. (a) The render matrix in Tasks 7 and 8 includes worktree with `--submit`, which only a direct `render_prompt` call can produce (`main` refuses it). (b) Task 6's "every test of Task 1 that passed" could mean passed at Task 1 or passed now. | PLAN:103, :109, :123; ORCA:2037-2038 | Wording only. |

## Earlier findings

- F1: resolved. PLAN:42 now says T2, T4, T5, T6 and T17 fail because the text is absent, and T3, T7 and T18 pass before any edit and still pass after Task 3. Checked against LP:13-77.
- F2: resolved. PLAN:70 names the two write-verb tests plus T17. PLAN:27 adds the numeric-order rule.
- F3: kept as refuted. PLAN:43 still requires zero failures in the baseline.
- F4: resolved. PLAN:68 compares template line with template line through `git show HEAD:`, and rendered line with the committed line after replacing `<R>`. LP:39 is step 1 and holds no `<N>`.
- F5: resolved. PLAN:98 spells the eighth anchor out; the rendered step 6 reads "Run `/sc:pr-submit --monitor 3 --head <branch> ..." (LP:42).
- N1: resolved in wording (PLAN:102, :140). The leftover gap is new finding M1.
- N3: resolved (PLAN:131). N4: resolved (PLAN:116). N5: resolved (PLAN:98). N6: resolved (PLAN:154). N7: resolved (PLAN:21). N8: resolved (PLAN:28; one range slightly off, new Note N1). N9: resolved (PLAN:39, :155). N10: resolved (PLAN:109, :123). N11: resolved (PLAN:29). N12: resolved (PLAN:116).

## What I checked and found no defect in

- Line citations: every one the plan uses is correct for the committed files (LP 1-11, 22, 24, 27, 39; ORCA 853-889, 892-914, 893-905, 908, 912-913, 2007-2016; WORKER-CONTRACT.md 341-350; test_brief.py 252-276; TWC 484-490, 870-914, 2211-2214, 3465-3496; TIP 295-309, 317-328; TOW 2487-2491, 2494-2503; SKILL.md 92).
- Block count: 13 blocks today, so adding round makes 14, matching PLAN:114.
- Write-verb scan covers only skills, commands and agents (TWC:2203-2207); only the two keys in Task 4 change.
- Task order: at the end of Task 6 every new test fails for want of the round block, the arguments or the flags; Task 7 leaves round-1 renders byte-identical; Task 8 keeps the six positional arguments; T14's fixtures exist, and the keep check looks at the `--out` file (ORCA:903).
- T1 anchors appear exactly once, in the stated order, in a full + submit + plan + round 2 render.
- Other pinned tests (test_st8, test_pr4, test_r23, test_st12, test_brief.py) stay green with the new text.
- Plan gate: no numbered or checkbox lines, no absolute paths, every Depends-on names a lower task, code spans balanced.
- Coverage: D1 to D6, E1 to E12, T1 to T18, B1 to B8 and C-1 to C-4 each land in a task.
- Not checked, because I run nothing: whether the baseline files and `make lint` are green today.

Verdict: PASS

confidence: 0.80

finding_counts: {blocking: 0, medium: 4, note: 5}

## Calibration (blind, Wave 3C)

```yaml
calibration:
  calibrator_model_class: sonnet
  calibrator_diversity: full
  dimensions: {citation_grounding: 0.92, coverage_completeness: 0.85, classification_clarity: 0.85, risk_surface: 0.80, actionability: 0.90}
  calibrated_confidence: 0.86
  self_reported_confidence: 0.80
  note: spot-checked lines match, including M1 and N1; card runs nothing, so risk_surface is lower
```
