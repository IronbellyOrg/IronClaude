dc146f5a9c60c69e4d5504f114ddad3b26dc4353
Review one task for spec compliance.

Task brief: ## Task 2: Delete the asserts that pin the removed lines

Depends on: Task 1

In `tests/skills/test_post_release_contract.py`, in `test_scanners_are_bound_to_a_read_only_profile_from_the_installed_folder_only`, delete the asserts and the two comment blocks that pin the removed text: the asserts for "read its definition before use", "do not substitute an unrestricted agent", "scanner profile unavailable, scanned inline", "before the installed one", "no file is opened", "do not spawn", "scanner profile shadowed by a project agent, scanned inline", "any entry", "any `.claude/agents` folder", "recursively" and "frontmatter". Keep the asserts for "exactly `Read, Grep, Glob`", `audit-scanner`, `~/.claude/agents/<name>.md` and "Never use a project copy" and the PR 1389 comment that explains them.

Acceptance criteria (ids T2.AC1, T2.AC2, ... in bullet order):
- `uv run pytest tests/skills/test_post_release_contract.py -v` passes and the test above still exists with the four kept asserts.
- `tests/skills/test_post_release_contract.py` no longer mentions "shadowed by a project agent" or "scanned inline".
Global constraints: - Build small: no new module, no new script, no new test file, no new rules file. Every removal is one the issue lists; remove nothing else.
- Edit the source of truth under `src/superclaude/skills/sc-post-release-protocol/`. The skill has no copy under `plugins/superclaude/` and no `.claude/` copy is staged.
- The rest of the helper pattern stays: helpers read, one step merges their findings, writers edit after the plan.
- One small test for the new behaviour, added to an existing test file. No test pins the wording of prose that stays.
- Plain English in every changed text, no em or en dashes.
Start sha: dc146f5a9c60c69e4d5504f114ddad3b26dc4353
Diff against the start snapshot: (empty diff: the edit this task asks for was already made in the fix pass of Task 1, before this snapshot; judge the live file)

Codegraph context: index_state: unavailable (graph:unlisted); call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: readers of the ref files outside the touched set are tests/skills/test_post_release_contract.py, tests/skills/test_release_prep_runs_post_release.py and tests/unit/test_cli_install.py (file list only); they are context, not a wider scope.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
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
