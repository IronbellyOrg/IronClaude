42182a7865d68a3fdcd038fdd8ec6bce631d9042
Review one task for spec compliance.

Task brief: ## Task 5: Add the attestation option and the narrower rule to closeout.md, then copy the skill and command into the plugin tree

Depends on: Task 4

Covers: REQ-1209003

Edit `src/superclaude/commands/closeout.md` with section 6 of `./source.md`: add the option row `--handback-clear` (no value) in the file's own table format with the attestation text of decision DD-9; change the `--dispatch` row (line 37) to "The worker's Dispatch id; used to find the worker's task and, after a done closeout, to release its terminal"; add `[--handback-clear]` in place to the argument-hint (line 9) and the Usage line (line 28); replace the Will Not line 75 and the Orca scope line 81 with the same text as Task 4 uses in `SKILL.md`; and add the one Will bullet. Also edit line 41 of the file in place, the STOP rule, so it reads "a flag with no value, except `--handback-clear`, which takes none"; it keeps the substring "a flag with no value" (`tests/commands/test_closeout_command.py` line 100 pins it) and adds no line, and this edit lands before the `cp -p` step below. The file has 98 lines today and must end at exactly 100.

Then make the plugin copies with `cp -p`, from the repository root, because `make build-plugin` writes only `dist/` and never updates `plugins/`: copy `src/superclaude/commands/closeout.md` over `plugins/superclaude/commands/closeout.md`, and copy every file under `src/superclaude/skills/sc-closeout-protocol/` (including `settle.sh`, `refs/`, `templates/`, `SKILL.md` and `PROVENANCE.md`) over the file of the same relative path under `plugins/superclaude/skills/sc-closeout-protocol/`. `cp` onto an existing file keeps its executable bit. Task 13 repeats this copy after the last edit under `src/superclaude/`.

Acceptance criteria (ids added by the orchestrator in source order):
T5.AC1: `wc -l src/superclaude/commands/closeout.md` prints 100.
T5.AC2: The Will Not and Orca scope lines are identical to the lines of `SKILL.md` edited in Task 4, so the equality test at `tests/commands/test_closeout_command.py` lines 131 to 140 can pass.
T5.AC3: The option table names `--handback-clear` with the sentence that without it closeout keeps the terminal.
T5.AC4: The STOP rule line of the command names `--handback-clear` as the one flag that takes no value and still contains the substring `a flag with no value`.
T5.AC5: `cmp` shows every file under `src/superclaude/skills/sc-closeout-protocol/` equal to its copy under `plugins/superclaude/skills/sc-closeout-protocol/` and the command equal to `plugins/superclaude/commands/closeout.md`, `settle.sh` and `branch-landed.sh` are still executable in the plugin tree, and `git status --porcelain` lists no path under `.claude/`.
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
Start sha: 42182a7865d68a3fdcd038fdd8ec6bce631d9042
Diff against the start snapshot: the unified diff is saved at /tmp/impl1209/T5-diff-1-1.patch (Read it in full; untracked files appear as new-file diffs)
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
