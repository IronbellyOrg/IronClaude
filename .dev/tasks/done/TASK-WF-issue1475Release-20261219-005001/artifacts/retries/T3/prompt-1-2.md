<!-- trimmed 2026-12-22 from 312 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-issue1475Release-20261219-005001/artifacts/retries/T3/prompt-1-2.md -->
f0b592d0cb63eaadc879cde9196ded5b4e7ab351
Review one task for spec compliance.

Task brief: ## Task 3: Write the runner script

Create `src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh` (mode 755), in the shape of `scripts/record.sh`: `set -u -o pipefail`, `SELF_DIR` and `. "$SELF_DIR/common.sh"`, `USAGE_LINES`, one `dispatch` with `plan` and `run`. Use `parse_flags "row commit staging baseline file"`, `need_set commit staging`, `origin_repo` (gives `<R>`), `catalogue_rows` (row id to step file), `load_steps` (reads the step file at the commit; set `X` to the full sha from `git rev-parse --verify "$COMMIT^{commit}"`), `step_entries` (which headings are in scope: `step_entries ab ""` for a `Gnn` row, `step_entries row "$id"` for a cross-cutting row), `make_work`, `refuse`, `clip`. Usage: `run-test.sh plan --row <id> --commit <sha> --staging <role value> [--baseline <ref>]` and the same with `run` and `--file <evidence file>`.

Refuse as `not_a_runner_row` the rows `R1` and every `GnnC` row (the session runs those as today). Add only the reading that `step_entries` lacks, as one awk program: for each in-scope `####` entry, track the `### Tier A` or `### Tier B` section and collect the fenced blocks between its `**Do:**` label and its `**Expected result:**` label into files `<tier>-<NNN>.sh` in the work folder (tier `row` for a cross-cutting entry), and print one manifest line per entry: `BLOCK`, `NOTRUN` (the heading ends with `[NOT RUN: 16 Nov ruling]`, nothing is taken) or `NOBLOCK` (an entry with no fenced block, such as one that holds only a `reuse:` pointer). An entry that has a `reuse:` line and also a fenced block (G01 Step 1) is a `BLOCK` entry: its block is run. Pass the heading list to awk through the environment, not `-v`.

Fill the placeholders in each block: `<R>` from `origin_repo`, `<staging>` from `--staging`, `<head>` the full commit sha, `<baseline>` from `--baseline`; a block that still holds `<baseline>` with no `--baseline` is refused as `need_baseline`.

`plan` prints, per tier, each entry heading and its filled blocks, then the `NOT RUN` entries (with the reason `16 Nov ruling`) and the entries with no block ("not run by the runner: the session runs it"), and for a group row one line saying the run installs the candidate first. It writes nothing outside the work folder and runs nothing.

`run` needs `--file`. Its outputs folder is `<evidence file>.out`. Steps: make a checkout of the commit as the working folder with `git clone -q --shared --no-checkout`, `git checkout -q --detach <sha>` and `git remote set-url origin` to the session's origin URL (so steps that call `git` see a real repository and the real origin). For a `Gnn` row, first run the candidate's own `docs/testing/release/e2e-install.sh --scenario INSTALL --candidate <sha>` from that checkout, save its output as `install.out`, require `RESULT: GREEN` and `REAL_HOME_UNCHANGED` in it (else `REFUSE install_failed:` naming `install.out`), and read the `ROOT=` line; the throwaway install is then `<root>/inst`. Build one script per tier in the work folder: every block runs as a brace group in that one shell, `{` block `} >"<out>" 2>&1 </dev/null`, then its exit code is written to a `.rc` file, so functions and variables set in an early step are there in a later one and no output is lost. Run each tier script with the checkout as working folder: for a `Gnn` row as `env HOME=<root>/inst/home PATH=<root>/inst/home/.local/bin:<root>/inst/shims:$PATH bash <tier script>` (no `env -i`, so the session's own `gh`, `jq` and `uv` stay on the path, and `superclaude` is the candidate's); for a cross-cutting row as plain `bash <tier script>` with the session's environment, because its steps already carry their own `env -i HOME=...` where they need it and row C1 needs the session's `gh` login. Afterwards remove the install root only when it matches `/tmp/rt-install.????????` (the guard `e2e-install.sh` uses).

Write the evidence file from the pieces: line 1 `RESULT <id> <sha> {{VERDICT}}` (left for the session; `{{VERDICT}}` makes `record.sh result` refuse the file until the session replaces it), then `who: run-test.sh run, <where>` (a throwaway HOME with the candidate installed, or the session's own environment, in a checkout of the commit), one `cmd: <first line of the block, clipped> (exit <n>) output: <path>` line per block and per tier shell, `not run: <heading>: NOT RUN: 16 Nov ruling` for each marked step, and `not run: <heading>: no fenced Do block, the session runs it` for each entry with no block. Print one last line, `RAN <id> evidence=<file> outputs=<folder>`; the script exits 0 whatever the exit codes of the blocks were, because it decides no verdict.

Nothing may tie it to this machine: no absolute path except `/tmp` guards, no user name, no host name, no repository name (sub-issue 8 runs it on the Coder test workspace).

Dependents: `refs/run.md` (Task 4) names it. It calls `e2e-install.sh --scenario INSTALL` (Task 1) and `parse_flags --baseline` (Task 2).

Acceptance criteria:
- T3.AC1: `run-test.sh plan` of a row prints every filled block with `<R>`, `<staging>`, `<head>` and `<baseline>` replaced, lists the not run entries, and starts no command of a block.
- T3.AC2: `run-test.sh run` of a cross-cutting row writes an evidence file whose first line the session replaces with a `RESULT` line, after which `record.sh result` accepts the file; a block without `env -i` sees the session's environment variables.
- T3.AC3: `run-test.sh run` of a group row runs each tier with `HOME` and `PATH` of the throwaway install, `superclaude` resolves to the candidate's, the later steps of a tier see functions defined in its first step, `install.out` holds `REAL_HOME_UNCHANGED`, and the install root is gone afterwards.
- T3.AC4: `bash -n` passes and the script has no `integration`, `master`, `main` or version tag literal in its code lines.
- T3.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:135

Depends on: Task 1, Task 2


Global constraints: 
- Clay's "Build small" order of 18 Dec binds this plan: reuse what exists (`step_entries`, `load_steps`, `catalogue_rows`, `origin_repo`, `make_work`, `parse_flags`, the evidence form `record.sh result` checks, and `e2e-install.sh`), copy no stage logic, and add no framework, option, configuration file, module or test the issue does not ask for.
- Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`. The models for shape and size are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Tests cover script behaviour only: one small test per behaviour the issue names, added to an existing test file where one fits. No test pins prose, no test per error code, no broken copy tests, no edge case matrix.
- Prose says what the session does; rules live in the script. No new rules and no new rules file about how skills are designed.
- Plain English, plain ASCII punctuation (no em or en dashes) in every changed text. A script types no branch name and no version tag (`tests/skills/test_release_testing_e2e_install.py` checks the install script for both).
- The new `CHANGELOG.md` heading under `[Unreleased]` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`.
- Edit under `src/superclaude/` and `docs/` only, never under `.claude/`; run `make sync-dev` and `make verify-sync` afterwards.
- Only the sub-issue 7 work: the runner does not run Tier C, `GnnC` rows, row `R1` or any `[PERSON]` step, and it decides no verdict.


Start sha: f0b592d0cb63eaadc879cde9196ded5b4e7ab351
Diff against the start snapshot: git diff <start tree> <current tree> over the files this task delivered (untracked files included; the repository root is the current directory)
[trimmed: 243 lines copied from .dev/tasks/done/TASK-WF-issue1475Release-20261219-005001/artifacts/superseded-prompts/T3-prompt-1-1.md lines 48-290]
Codegraph context: index_state: absent; checked_at: 2026-12-19T00:53:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1475; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1475. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
