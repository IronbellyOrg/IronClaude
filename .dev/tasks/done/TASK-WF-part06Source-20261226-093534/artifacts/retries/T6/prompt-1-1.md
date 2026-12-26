16f7fa363cf70ac054cdf4a81b3eefb66f168fdb
Review one task for spec compliance.

Task brief: 
## Task 6: Write the pull request notes, and check the ledger and the long records

Depends on: Task 5

Write `./artifacts/pr-notes.md` and `./artifacts/raw-records.md`. Source: Section 1, "Risks"; Section 2, "Standing limits for this part".

`./artifacts/pr-notes.md` holds:

- What is not proven: attach with the exact name form is checked only through recorded calls and needs one check by hand against a real tmux session; whether the real-tmux test of Task 1 ran or was skipped on the building machine.
- The stated effects: the text of a `parse_error` reviewer leaves `merged.md` but stays in its own file; old files in a reused folder are not deleted; `merge.py` is not changed; `swarm kill` typed inside the job's own tmux session can end before it writes the final state; `swarm kill` looks only in the terminal multiplexer server it is typed in (this rule was not tried), so when that server uses another socket than the job's, it is run from outside (review finding F2); a new run with fewer successful reviewers than the minimum writes no `merged.md`, so in a reused folder an older `merged.md` stays on disk (review finding F4).
- Every existing test changed, by file and test name, with the reason: `test_kill_tmux_unavailable_exits_usage` (the check it patched is deleted) and the four removed patches of `is_tmux_available` in `tests/swarm/test_kill_cmd.py`.
- The reading of the source's document line numbers (Task 5), and the follow-up list: each passage under `docs/swarm`, or in the script's companion document, that is wrong but outside the listed lines, found with `grep -n -i -E 'nested|readiness|merged\.md' docs/swarm/*.md` and read one by one. One is known at planning time: `docs/swarm/env-readiness.md` lines 134 to 135 quote the error text without its last words "(GLM slots are not used)"; this was wrong before this change and is not edited.
- The index of the failing and passing evidence files of Tasks 1 to 4.

The ledger check: list the test modules this work changed (`git diff --name-only -- tests/swarm`) and, for each, whether it carries the `imm` or `inv` marker (`grep -n -E 'pytestmark|pytest\.mark\.(imm|inv)'`). If a new test id sits in a marked module, add one keep row per id to `tests/ci_support/ledger.yaml` in the form of the existing rows (approver `COORD-IronClaude, 2026-12-26`) and raise the counts in `tests/ci_support/test_selection_check.py`. Run `make ci-check` either way.

`./artifacts/raw-records.md` lists every generated record of this work with more than 1000 lines, with its path and sha256, or says that there is none.

Acceptance criteria:
- [T6.AC1] `./artifacts/pr-notes.md` holds the five parts above, and each changed existing test is named with its reason.
- [T6.AC2] `make ci-check` passes, and `./artifacts/pr-notes.md` states whether any new test id is collected by two lanes and, if so, names the keep rows added.
- [T6.AC3] `./artifacts/raw-records.md` exists, and no file it lists is staged.

Global constraints: 
## Constraints

- Scope is part 06 of the source only (findings C-0470, C-0638, C-0468, C-1152): three separate parts, each with its own tests. One passing part does not stand in for another. No new command option, no new field in any file a run writes.
- Line numbers in this plan were read at commit `14e7011bc`. Line numbers inside Section 1 of `./source.md` are older and are leads only; Section 2 of the source holds the current ones.
- Not changed: `src/superclaude/cli/swarm/merge.py` (it has a written limit on its content and length, enforced by tests); `session_name` in `src/superclaude/cli/swarm/tmux.py` (it names new sessions and appears in messages); the "tmux available" check of launch (`src/superclaude/cli/swarm/commands.py` line 1469) and of attach (line 4280); `list_swarm_sessions`. No old file in an output folder is deleted.
- No model call and no real swarm run. The job-control test that uses a real tmux server starts only `sleep`, uses a private socket folder (the `TMUX_TMPDIR` variable) with the `TMUX` variable removed, ends its own server when done, and is skipped when the tmux program is missing. The readiness tests give the script a made-up key value and never a real one. Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first: each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-part06Source-20261226-084437 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing and the skipped cases. Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares. A skipped tmux test is not proof: when the real-tmux test of Task 1 is skipped, `./artifacts/pr-notes.md` says so.
- Only the test files a task names are run while building. `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect`, `make lint`, the format check, `make sync-dev`, `make verify-sync` and one full test run are the executor's gate before the single commit.
- No existing test is loosened. The one test that pins the old behaviour (`test_kill_tmux_unavailable_exits_usage`, `tests/swarm/test_kill_cmd.py` line 104) is changed in Task 2 and named in `./artifacts/pr-notes.md` with the reason.
- Documents: under `docs/swarm` only the passages Task 5 lists are corrected, each read at its current line number and edited only when this plan's code change makes it wrong. A passage outside that list is never edited; Task 6 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` and raised counts in `tests/ci_support/test_selection_check.py` (the line that holds `len(keep) == 219`), in the same commit. This plan adds tests only to four unmarked modules (Task 6 checks it).
- A generated record of more than 1000 lines is not committed; Task 6 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. One commit and one pull request, whose text says "Refs IronbellyOrg/IronClaude#1765 (part 06)" and uses no closing word; the text also includes from `./artifacts/pr-notes.md` the three limits that Section 2 of the source, "Standing limits for this part", names (review finding F3). No GitHub issue is created.

Start sha: 16f7fa363cf70ac054cdf4a81b3eefb66f168fdb
Diff against the start snapshot: 

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/pr-notes.md (81 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/pr-notes.md):
# Pull request notes: issue 1765, part 06

Part 06 makes three things honest: the job commands (`swarm attach`, `swarm kill` and the session lookup) reach only their own job, the merged report holds only the text of reviewers that succeeded in this run, and the readiness script gives the same verdict on the proxy variables as the command's own check.

## 1. What is not proven
... (middle left out; read the file for all of it) ...
7. `docs/swarm/README.md` line 116 ("All worker outputs merged"), `docs/swarm/user-guide.md` line 74 ("all workers' normalized output") and `docs/swarm/wizard-guide.md` line 107 ("the combined findings from all reviewers") do not say that a reviewer that did not succeed has a heading with no text.
8. The description at the top of `src/superclaude/cli/swarm/tmux.py` (line 24) and of `tests/swarm/test_attach_cmd.py` (lines 8 to 9) are out of date after this change.
9. The plan review notes F7, F8, F9, N1 and N3 were not repaired (they are notes). N1: the plan names the archived first plan folder as the owner of the captured test logs, so the logs are under `.dev/evidence/TASK-WF-part06Source-20261226-084437/`.
10. The repair tool counted 0 fix cycles from the folder chain while the true count is 1; the plan's contract keeps 1.

The other hits of `grep -n -i -E 'nested|readiness|merged\.md' docs/swarm/*.md` were read one by one and need no change: the attach and launch lines still refuse inside tmux, and the remaining lines name the readiness document or `merged.md` without saying whose text it holds.

## 5. Evidence index

Every run was started with the variable `T2ProxyKey` removed from the environment; the capture helper does that outside the recorded command, so the saved summaries do not show it. No run called a model or a real proxy.

| Task | Failing run | Passing run |
|---|---|---|
| 1 | `./artifacts/t1-fail.md` (3 failed, 1 passed) | `./artifacts/t1-pass.md` (122 passed, 2 skipped) |
| 2 | `./artifacts/t2-fail.md` (3 failed) | `./artifacts/t2-pass.md` (80 passed, 2 skipped) |
| 3 | `./artifacts/t3-fail.md` (4 failed); `./artifacts/t3-fail-first-try.md` is an earlier failing run that failed for a wrong reason (a missing import in the test file) and is kept | `./artifacts/t3-pass.md` (601 passed) |
| 4 | `./artifacts/t4-fail.md` (4 failed, 4 passed: blank credentials, missing address, white-space-only slots and the plain-Python fallback pass before the change) | `./artifacts/t4-pass.md` (21 passed) |
| 5 | none (documents) | `./artifacts/t5-pass.md` (39 passed), `./artifacts/t5-pass-after-fix.md` (60 passed, after the review fix) |
| 6 | none | `./artifacts/t6-ci-check.md` (`make ci-check`, exit 0) |

The two skips in Tasks 1 and 2 are declared in `tests/swarm/test_tmux_detached.py` (lines 117 and 130) and fire only when tmux is absent or patched away.

## 6. CI selection ledger

The four changed test files (`tests/swarm/test_attach_cmd.py`, `tests/swarm/test_kill_cmd.py`, `tests/swarm/test_reduce.py`, `tests/swarm/test_t2_env_contract.py`) carry neither the `imm` nor the `inv` marker, and a collection of the four files with `-m "inv or imm"` selects no test. No new test id is collected by two lanes, so no keep row was added to `tests/ci_support/ledger.yaml` and the counts in `tests/ci_support/test_selection_check.py` are unchanged. `make ci-check` passes (`./artifacts/t6-ci-check.md`).

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/raw-records.md (12 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/raw-records.md):
# Generated records of more than 1000 lines: issue 1765, part 06

Checked on 2026-12-26 over the plan package, the two archived plan packages of this part, the three review folders of this part under `.dev/reflect/` and the captured test logs under `.dev/evidence/TASK-WF-part06Source-20261226-084437/`.

Two records have more than 1000 lines. Both stay out of the commit (the whole `.dev/reflect/` folder of this part is left untracked and unstaged):

| Path | Lines | sha256 |
|---|---|---|
| `.dev/reflect/pre-TASK-WF-part06Source-20261226085723/reviewer-briefs/reviewer-1.md` | 1826 | `9fde144a0bf140b0bc791286d78a0bbc0cbad6426fd6ddc7d50ad00e4796c5c3` |
| `.dev/reflect/pre-TASK-WF-part06Source-20261226085723/reviewer-briefs/reviewer-2.md` | 1472 | `b3e19692ab15755231f759d731c20fde2cabcb62007d4f3f4adfc47a1c2c19d9` |

No file in the plan package or in the two archived packages has more than 1000 lines. The folder `.dev/evidence/` is ignored by git.

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t6-ci-check.md (15 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t6-ci-check.md):
argv: make ci-check
exit code: 0
result: pass
complete: yes
summary: kind=command kept=8 of=8 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t6-ci-check-20261226T100800Z-d60b24b2.log sha256=d60b24b29b2a106b725fec834e930e5a9a610f2367c1398b88a786d6ef698b75 bytes=396 lines=8 redactions=0
@@ raw 1-8 sha256=d60b24b29b2a106b725fec834e930e5a9a610f2367c1398b88a786d6ef698b75
Checking the CI test selection...
uv run python scripts/ci_selection.py inventory > /dev/null
warning: exclusion path tests/sprint/test_property_based.py does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
uv run python scripts/ci_selection.py ledger --validate
ledger ok: 242 row(s)
uv run python scripts/ci_selection.py check --phase plan
check plan: ok
elapsed: 0.22 s

Codegraph context
index_state: fresh
checked_at: 2026-12-26T09:46:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope
Extra context from the implementing session (observed command results, not claims to trust: check them against the files).

1. `git diff --name-only -- tests/swarm` printed four files: tests/swarm/test_attach_cmd.py, tests/swarm/test_kill_cmd.py, tests/swarm/test_reduce.py, tests/swarm/test_t2_env_contract.py.
2. `grep -n -E 'pytestmark|pytest\.mark\.(imm|inv)'` over those four files printed nothing (exit 1).
3. Collecting those four files with the marker expression "inv or imm" selected no test (127 deselected).
4. Line counts were taken with `wc -l` over the plan package, the two archived plan packages (.dev/tasks/archive/TASK-WF-part06Source-20261226-084437 and -093121), the three review folders of this part under .dev/reflect/ and .dev/evidence/TASK-WF-part06Source-20261226-084437/. The two longest files are the two reviewer briefs named in raw-records.md (1826 and 1472 lines); the next longest has 877 lines. `sha256sum` printed the two sums in the table.
5. Nothing is staged (`git status --short` shows no staged file). The folder .dev/reflect/ of this part is untracked.
6. The coordinator message named in the notes (msg_7e7274529a72) is a message of the work coordinator to this session; it is not a file in the checkout.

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
