a67b6d638cc39e7709315e4ea2289e2f50d23a95
Review one task for spec compliance.

Task brief: ## Task 3: Add the terminal field and the TERMINAL line to the result references

Depends on: Task 2

Covers: REQ-1209001, REQ-1209002

Edit three files under `src/superclaude/skills/sc-closeout-protocol/`, following section 7 of `./source.md`. In `refs/result.md`: add the row `closeout.terminal` (keys `status`, `detail`, `dispatch_id`, `handle`, `state`) after the `closeout.task` row of the field table (lines 9 to 22) with the paragraph on its values, STOP behaviour (all five keys `null`; a `SETTLE_FAIL` of the step prints `status: kept` and `detail: not_reached`), the rule that the terminal is not an item and never turns `complete` into `partial`, a sentence in "The check" (lines 36 to 38) that `check` ignores a `TERMINAL` line, the `settle.sh terminal` line in the direct-script block (lines 59 to 67) and one sentence on `--handback-clear` in the paragraph at line 69. In `templates/result.md`: add the `terminal:` group with the five keys after the `task:` group (lines 22 to 26) and before `escalations` (line 27). In `refs/settle.md`: add a `TERMINAL` row to the line-shape table (lines 20 to 25) and a paragraph with the five statuses and the closed tokens of section 4.2 (19 printed `kept` tokens, `not_reached` set by the skill, `no_dispatch`, `released`, `already_released`, and the three `failed` tokens), token rows whose first cell is `terminal` with one plain meaning each (never `issue`, `task`, `both` or `any`), and move facts F1 to F10 to verified in section 8 while keeping the four facts still open. Any `gh issue` or `gh pr` command named in these files carries `--repo`.

Acceptance criteria (ids added by the orchestrator in source order):
T3.AC1: `terminal` rows use the first cell `terminal`, so the `check` pattern at `settle.sh` line 136 and the 16-token pin (`test_check_knows_every_why_token_of_the_reference`) still find exactly 16 tokens.
T3.AC2: `templates/result.md` still parses as YAML after the new group, and its `terminal` keys are the same five that `refs/result.md` lists.
T3.AC3: The result block says, for a kept terminal, the status `kept` and the why token in `detail`, and for a released one the status `released`, so a reader of the block sees what happened to the terminal.
T3.AC4: No `gh issue` or `gh pr` text in the three files lacks `--repo` (the scan `gh_lines_missing_repo` over every Markdown file of the skill finds none).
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
Start sha: a67b6d638cc39e7709315e4ea2289e2f50d23a95
Diff against the start snapshot: the unified diff is saved at /tmp/impl1209/T3-diff-1-1.patch (Read it in full; untracked files appear as new-file diffs)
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
