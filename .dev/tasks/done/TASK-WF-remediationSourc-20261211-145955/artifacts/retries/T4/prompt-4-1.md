8a01b62e3f232dc45aba1219d0ae3b71758d0e90
Review one task for spec compliance.

Task brief: Task 4 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1285/.dev/tasks/to-do/TASK-WF-remediationSourc-20261211-145955/TASK-WF-remediationSourc-20261211-145955.md ("Task 4: Report excluded rows and fix the coverage wording"; read the section "## Task 4" of that file for the exact text). Body: In `src/superclaude/cli/sweep/report.py`, `_ask_coverage` (:899-919) adds `"excluded_rows"`: sorted, `sanitize`d row ids of rows with `ask_coverage_excluded`, built like `unknown_rows`; `complete` stays `not unknown and not unscanned`. Replace "no assistant record" with "no human reply" in the report line at :411-413, the `_ask_coverage` docstring (:900-906) and the module docstring (:23-26), keeping the exact prefix `Ask coverage unknown` that `relay.COVERAGE_MARK` matches; document `excluded_rows` in both docstrings.
AC ids:
- T4.AC1: `tests/sweep/test_cli_contract.py` (:1051-1055) adds `"excluded_rows": [str]` to the `ask_coverage` shape.
- T4.AC2: The three exact-dict tests in `tests/sweep/test_report.py` (:770-774, :783-787, :797-801) add `"excluded_rows": []` to their expected dicts.
- T4.AC3: New test in `tests/sweep/test_report.py`: one excluded row and no unknown rows gives `complete: True` and that id in `excluded_rows`; ids pass through `sanitize`.
- T4.AC4: No file under `src/superclaude/cli/sweep/` still contains "no assistant record" (Grep), and `uv run pytest tests/sweep -q` passes. (The wording may be wrapped across two lines in a docstring; the orchestrator ran a multiline search `grep -rPzoc "no assistant\s+#?\s*record" src/superclaude/cli/sweep` that found 0 hits.)
The test log is /home/coder/workspaces/worktrees/IronClaude/issue-1285/.dev/tasks/to-do/TASK-WF-remediationSourc-20261211-145955/artifacts/t4-test.log (`1105 passed in 9.61s`, `rc=0`); the lint log is ./artifacts/t4-lint.log in the same folder.
Global constraints: Constraints of the plan: (1) Work on a branch based on origin/integration (1ec4832c7); every line number below is from that commit. (2) Follow `.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md` for the stale rule (its Amendment section) and the `coverage_excluded` closing; its relay-job parts (`RELAY_SEND`, `is_relay_job`, net.py, probes.py) are out of scope. (3) The precheck exit rule in `src/superclaude/core/WORKER-CONTRACT.md:157` stays word for word; `TRANSCRIPT_TAIL` stays 4 MiB; Run discovery (`relay.discover_project_run`) is not changed; Orca-joined rows, and transcripts the join code matched to an Orca worker's tab-map key but left unjoined (`joins.left`), are never excluded as stale (F1). (4) Edit only the files named in the tasks: the five source files under `src/superclaude/`, the contract, and the tests under `tests/sweep/` and `tests/asks/`; never stage `.claude/` paths. (5) Python runs through UV only (`uv run pytest ...`, `uv run ruff check ...`).
Start sha: 8a01b62e3f232dc45aba1219d0ae3b71758d0e90
Diff against the start snapshot: The exact `git diff 8a01b62e3f232dc45aba1219d0ae3b71758d0e90 -- src/superclaude/cli/sweep/report.py tests/sweep/test_report.py tests/sweep/test_cli_contract.py` output (the product files this task touched; differences in other files belong to earlier tasks and are in the start snapshot) is saved byte for byte at /home/coder/workspaces/worktrees/IronClaude/issue-1285/.dev/tasks/to-do/TASK-WF-remediationSourc-20261211-145955/artifacts/t4.diff ; Read it.

Codegraph context: index_state: fresh; checked_at: 2026-12-11T15:16:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1285; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1285. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the changed symbols are `_ask_coverage` (src/superclaude/cli/sweep/report.py:899, called by `to_json` for the JSON key `ask_coverage`) and the report text line in `render` (:411-413). Readers of the JSON key: src/superclaude/cli/asks/relay.py (`coverage_unknown` reads `complete` and `unknown_rows`; Task 6 adds the reader of `excluded_rows`), tests/asks/test_asks.py, tests/paid/. `relay.COVERAGE_MARK = "Ask coverage unknown"` (src/superclaude/cli/asks/relay.py:35) still matches the unchanged prefix of the report line. The key is additive: a reader that ignores `excluded_rows` is unaffected.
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
