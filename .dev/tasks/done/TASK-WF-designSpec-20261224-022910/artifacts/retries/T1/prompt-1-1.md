a73eef36148ffb2a019bf0801cbb2aefc88f4ee0
Review one task for spec compliance.

Task brief: T1. Plan file (read "## Task 1" for the full text and the four question texts): /home/coder/workspaces/worktrees/IronClaude/issue-1728/.dev/tasks/to-do/TASK-WF-designSpec-20261224-022910/TASK-WF-designSpec-20261224-022910.md ; design: source.md in the same folder (sections 4, 6, 7). Task: create `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` with the constants of source.md section 4 and `repo_records(draft)`, `filing_id(text)`, `build_requests(new_issue, lines)`, `over_limit(bodies)`; add the SKILL.md table row of source.md section 7. T1.AC1: each issue's index line appears exactly once in the request bodies, in its request's state, all four of its questions point to it; bodies hold at most 32 issues, in number order; zero issues give zero bodies. T1.AC2: a test pins the sha256 of `QUESTIONS`. T1.AC3: `over_limit` is true one unit above each of the three limits (1,000,000 a filing, 60,000 a request, 28,000 state plus longest question) and false at the limit, estimate `ceil(bytes / 3.5)`; no text is ever cut. T1.AC4: a line with secret-like text (`kinds_found`) is left out and its number returned as withheld; every other line is unchanged. T1.AC5: `repo_records` returns `None` for another or a missing `origin`, or for any candidate `url` outside `https://github.com/IronbellyOrg/IronClaude/issues/`; case of owner and repository is ignored. T1.AC6: `filing_id` is unchanged by a different template heading line or blank lines. T1.AC7: `uv run pytest tests/skills/test_issue_jev_trial.py tests/skills/test_issue_protocol.py tests/skills/test_issue_fetch_candidates.py -v` passes.
Global constraints: Change only these files: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` (new), `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `src/superclaude/skills/sc-issue-protocol/refs/create.md` and `tests/skills/test_issue_jev_trial.py` (new). Existing tests are not edited; if one breaks, stop and ask. / `jev_trial.py` uses the standard library only and reuses, unchanged, `index_line`, `read_origin`, `kinds_found` and `parse` and `_cells`; it adds its own folder to `sys.path` to import them. / No command takes a repository, a key, an address or a limit as an argument. / No task makes a real call to Jev or any outside service, and none runs `superclaude install`. Tests use a fake server on 127.0.0.1, run in a temporary git repository, so no real trial folder is read or written, and never hold more issues than this repository has. / A key, a reply body or an exception message is never printed, stored or logged. / `src/superclaude/` is the source of truth; `.claude/` copies come from `make sync-dev` and are never staged.
Start sha: a73eef36148ffb2a019bf0801cbb2aefc88f4ee0
Diff against the start snapshot: read the file /home/coder/workspaces/worktrees/IronClaude/issue-1728/.dev/tasks/to-do/TASK-WF-designSpec-20261224-022910/artifacts/diffs/T1-r1-1.diff (all changes outside .dev/, new files in full). Parent-run check on this tree: the three test files of T1.AC7 gave 492 passed.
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
