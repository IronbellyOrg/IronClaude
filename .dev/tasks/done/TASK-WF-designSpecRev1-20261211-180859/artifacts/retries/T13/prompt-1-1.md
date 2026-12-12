23cc2858394b4c9c9b832e6ef2297b63c43ba630
Review one task for spec compliance.

Task brief: ## Task 13: Update the closeout design document, PROVENANCE and the user guide for the new rule, then sync and check

Depends on: Task 7, Task 5, Task 10, Task 11, Task 12

Covers: REQ-1209003

Edit `docs/designs/sc-closeout.md` (lines 70, 366, 492 and 577) and `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md` per section 6 of `./source.md`: grep both for "never releases, stops or messages a Dispatch", "release, stop, abandon or message a worker or its Dispatch", `worker-release` in a forbidden list and "`orca` anywhere but in `settle.sh task`"; change only the sentences that now contradict the code; add one sentence to decision D15 naming the `terminal` step; and record at line 366 that `dispatch=` on the `TASK` line still means the dispatch status and that `dispatched` was seen on 2026-11-19. Do not rewrite any other paragraph. Also edit the `/sc:closeout` section of `docs/user-guide/commands.md` (about lines 392 to 432) and its one-line summary of closeout (about line 107), which quote the command: add `[--handback-clear]` to the syntax line, add its row to the options table, change the `--dispatch` row from "used only to find the worker's task" to the new text of Task 5, add the terminal step to "What it does" and "What it writes" (a done closeout of a merged pull request with no hand-back pending releases the finished worker's terminal through Orca's release operation; every other case keeps it and says why), add the `terminal` field to "The result", and make the summary line say the terminal is released; leave `docs/user-guide/orchestrator-mode.md` and `src/superclaude/core/HOW-WE-WORK.md` unchanged because neither states the old rule. This is the last edit under `src/superclaude/`, so finish by running `make sync-dev`, then repeat the `cp -p` copies of Task 5 for every changed file of the closeout skill (`PROVENANCE.md` included) and the command into `plugins/superclaude/`, then run `make verify-sync`, `make lint`, `uvx ruff@0.15.20 format --check src/ tests/` and `uvx --from shellcheck-py==0.9.0.6 shellcheck --severity=warning src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` from the repository root (the two tool versions are the ones that `pyproject.toml` and `.pre-commit-config.yaml` pin and that CI uses; the ruff of the project environment is newer and formats differently, and shellcheck is not installed in the workspace); the synced `.claude/` copies are gitignored output and are never staged.

Acceptance criteria (ids added by the orchestrator in source order):
T13.AC1: A grep of both files for the old rule text finds no sentence that says closeout never releases a terminal.
T13.AC2: The line about the test table (line 577) says `worker-release` is banned in every script except `settle.sh`.
T13.AC3: No sentence outside the contradicting ones changed (`git diff` of the design document and PROVENANCE shows only those edits).
T13.AC4: `docs/user-guide/commands.md` no longer says the `--dispatch` value is used only to find the task, lists `--handback-clear`, and describes the terminal release and the `terminal` field of the result, with no em or en dash.
T13.AC5: `cmp` shows every file of `src/superclaude/skills/sc-closeout-protocol/` and the command equal to its copy under `plugins/superclaude/`, and the executable bit of the two scripts is kept there.
T13.AC6: `make verify-sync` exits 0, `git status --porcelain` lists no path under `.claude/`, `make lint`, the pinned `ruff@0.15.20` format check and the pinned `shellcheck` run exit 0, and `uv run pytest tests/commands/test_closeout_command.py tests/skills/test_closeout_protocol.py tests/skills/test_worker_contract.py -q` passes with no failure.
T13.AC7: `grep -rn 'src/superclaude' src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks` shows no new hit from the edited primitives.
Global constraints: 
- Edit only under `src/superclaude/`, `tests/` and `docs/`, the package's own `./artifacts/`, and the byte copies of the closeout skill and command into `plugins/superclaude/` that Task 5 and Task 13 make with `cp -p` (`make build-plugin` writes only `dist/` and never updates `plugins/`, so those copies are made with `cp` and checked with `cmp`, and are never edited in place). Never stage or edit anything under `.claude/` or `.dev/issues/`. Run `make sync-dev` after the last edit under `src/superclaude/`.
- The design in `./source.md` is the authority. Its decisions DD-1 to DD-13 and its F1 to F10 facts are taken as given. Its section 13 lists corrections from the plan review and wins wherever it disagrees with sections 1 to 12. Line numbers in it are current at the time of writing; re-read each file before editing, because #869 and #881 edit neighbouring text.
- Orca's `worker-release` is the only release verb. Never use the terminal close command, `worker-stop`, `worker-abandon`, `worker-start` or a message to a worker. The verb `worker-release` appears once in `settle.sh`, inside `cmd_terminal`, and not in its header comments.
- `scripts/worktree_cleanup.py` is not changed, and `.claude/scheduled_tasks.lock` is never whitelisted or deleted (#881).
- `check` keeps reading only the `ISSUE` and `TASK` items; `cmd_task` output does not change.
- Every phrase pinned by `tests/skills/test_worker_contract.py` stays word for word, and the Terminal settlement lines keep exactly the 13 backticked hyphenated tokens of `_SETTLEMENT_TOKENS`.
- A comment in `settle.sh` or a line in a Markdown file of the skill or the command that names a `gh issue` or `gh pr` command carries `--repo "$GH_REPO"` (or the repository name), or does not name the command, because two scans in `tests/skills/test_closeout_protocol.py` fail on it.
- Plain English in all skill, command and contract text, with no em or en dashes.
- This work cannot run the live checks V-1 and V-2 (it is not bound to an Orca Run), so the pull request says `Refs #1209` and carries the live-check procedure.
- Where `./source.md` (section 8, section 9.3 or Correction 4 of section 13) writes the O9 pin as `` `/sc:closeout` itself ends ``, the pin of Task 12, `` `/sc:closeout` itself `` without "ends", wins (finding M-1 of the review), because the longer pin overlaps the retained key phrase; and where `./source.md` is silent, the STOP-rule edit of Task 5 wins (finding M-2).
Start sha: 23cc2858394b4c9c9b832e6ef2297b63c43ba630
Diff against the start snapshot: the unified diff is saved at /tmp/impl1209/T13-diff-1-1.patch (Read it in full; untracked files appear as new-file diffs)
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
