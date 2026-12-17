9b2ca84c12f66edf60d9f8a124c05e5db9ecd069
Review one task for spec compliance.

Task brief: Task 9 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (section "## Task 9: Create the result template and its key-set test", plan lines 144-153; read them). Work asked: create `src/superclaude/skills/sc-release-protocol/templates/result.md` from the shape of `src/superclaude/skills/sc-closeout-protocol/templates/result.md`: one stub comment line, then one fenced yaml block printed last, every key stays and none is added. Keys: `status` (complete, partial, stopped or checked), `stop`, `version`, `record` (parent, commit), `staging_tip`, `release_pr` (number, head), `last_good_pin`, `merge_commit` with its two parents, `shape`, `tag` (name, kind, peel), `release_url`, `merge_back` (pr, state), `coder` (the fixed sentence "Coder: the bump for this release pins <merge-sha> (tag vX.Y.Z); this skill reports it and does not touch or judge the Coder bump PR."), and `next` as the last key. Add the key-set test to `tests/skills/test_release_protocol.py`. The builder put the keys under one top-level key `release:` (the closeout template does the same with `closeout:`) and named the two parents `first_parent` and `second_parent`; judge that against the plan text and the design (`.dev/designs/20261210-release/design.md` section 12, "Evidence", untracked, read-only).
AC ids in bullet order:
T9.AC1: The template has exactly the keys above, with `next` last and the value form `/sc:post-release vX.Y.Z` (issue criterion REQ-1269006, first half).
T9.AC2: The key-set test fails if a key is added or removed by hand.
T9.AC3: The template names no `src/superclaude/` path.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: 9b2ca84c12f66edf60d9f8a124c05e5db9ecd069
Diff against the start snapshot: `src/superclaude/skills/sc-release-protocol/templates/result.md` is a new untracked file; `tests/skills/test_release_protocol.py` is untracked with the Task 8 version in the start snapshot tree 9b2ca84c12f66edf60d9f8a124c05e5db9ecd069: compare with `git show 9b2ca84c12f66edf60d9f8a124c05e5db9ecd069:tests/skills/test_release_protocol.py | diff - tests/skills/test_release_protocol.py`. You may run read-only commands and the tests (no edits, no git writes): `uv run pytest tests/skills/test_release_protocol.py -q -k result_template`, and the full file (about 45 s). Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill.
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
