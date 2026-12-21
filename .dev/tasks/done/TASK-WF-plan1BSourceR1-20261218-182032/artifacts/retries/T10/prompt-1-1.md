6dec5082008a811e53ab2b0557e683a229b12aa2
Review one task for spec compliance.

Task brief: ## Task 10: Select all 16 eligible cases

Depends on: Task 1, Task 9

The harvest was run outside this plan on 2026-12-18; its pool is `~/.local/share/superclaude/decide-eval/owner30-s1/pool.jsonl` with `excluded.jsonl` beside it and an earlier quota-draw `selection.json`. Check that `pool.jsonl` holds exactly 16 rows; any other count ends the task with one `DECISION NEEDED:` line (the owner approved 16 only). Copy the old `selection.json` to `selection-quota-draw.json` in the same folder, then run `uv run superclaude review decide eval select --pool ~/.local/share/superclaude/decide-eval/owner30-s1/pool.jsonl --n 16`. Write `./artifacts/harvest-counts-n16.md` with numbers and rule ids only: E, the count per exclusion rule from `excluded.jsonl`, the chosen count, the `relaxed` ids, the counts per stratum (binary, three or more options, override, per ISO week), and 0 beyond the drawn set.

Acceptance criteria:
- `~/.local/share/superclaude/decide-eval/owner30-s1/selection.json` lists 16 chosen ids with `relaxed` equal to `["Q-WEEK-MAX"]`, `selection-quota-draw.json` holds the earlier draw, both exist outside every git checkout, and `./artifacts/harvest-counts-n16.md` states E of 16, one count per exclusion rule, and the stratum counts (6 binary, 10 with three or more options, 2 override) with no case text.
- `git status --short` shows no file from the private root and no case text in any tracked or staged file.

AC ids (in the order of the Acceptance criteria list): T10.AC1, T10.AC2
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: 6dec5082008a811e53ab2b0557e683a229b12aa2
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/harvest-counts-n16.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/harvest-counts-n16.md
new file mode 100644
index 000000000..13cad5f56
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/harvest-counts-n16.md
@@ -0,0 +1,54 @@
+# Harvest counts at n = 16 (Task 10, 2026-12-18)
+
+Numbers and rule ids only. No case text, no case ids, no references.
+
+Commands run from the worktree root:
+
+- Copied the earlier quota-draw `selection.json` to `selection-quota-draw.json` in the private study root (private root `~/.local/share/superclaude/decide-eval/owner30-s1/`, outside every git checkout).
+- `uv run superclaude review decide eval select --pool ~/.local/share/superclaude/decide-eval/owner30-s1/pool.jsonl --n 16` printed `chosen=16; relaxed=["Q-WEEK-MAX"]` and exited 0.
+
+## Eligible set
+
+| Item | Value |
+|---|---|
+| `pool.jsonl` rows (E) | 16 |
+| Sources | S1 15, S4 1 |
+| Chosen | 16 |
+| `relaxed` | `["Q-WEEK-MAX"]` (equals this list exactly) |
+| `tail` | 0 |
+| Beyond the drawn set (`beyond_drawn`) | 0 |
+
+## Strata of the 16 chosen cases
+
+| Stratum | Count |
+|---|---|
+| Binary (2 options) | 6 |
+| Three or more options | 10 |
+| Override cases | 2 |
+| ISO week 2026-W45 | 1 |
+| ISO week 2026-W46 | 10 |
+| ISO week 2026-W47 | 3 |
+| ISO week 2026-W49 | 2 |
+
+## Excluded rows by rule (`excluded.jsonl`, 630 rows)
+
+Each row has a recorded `rule` (the rule counted as its reason) and a list `rules` of every rule that hit it.
+
+| Rule | Rows where it is the recorded `rule` | Rows where it is among all rules that hit |
+|---|---|---|
+| DUP | 145 | 145 |
+| E1 | 134 | 134 |
+| E2 | 85 | 92 |
+| E3 | 157 | 444 |
+| E4 | 0 | 94 |
+| E5 | 5 | 7 |
+| E6 | 0 | 5 |
+| E7 | 0 | 2 |
+| E8 | 0 | 0 |
+| E9 | 13 | 74 |
+| E10 | 6 | 30 |
+| E11 | 0 | 0 |
+| E12 | 0 | 0 |
+| E13 | 85 | 97 |
+
+The recorded-rule column sums to 630 (145 + 134 + 85 + 157 + 5 + 13 + 6 + 85). The last column counts a row once for each rule that hit it, so it sums to more.

Codegraph context: index_state: fresh; checked_at: 2026-12-18T19:05:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
