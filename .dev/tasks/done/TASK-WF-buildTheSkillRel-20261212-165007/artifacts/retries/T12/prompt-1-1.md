8a2c863ff9a08debabf7adb5f6733503b399e77d
Review one task for spec compliance.

Task brief: Task 12 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (section "## Task 12: Add /sc:release to the never-as-worker list and the write-verb audit", plan lines 185-194; read them). Work asked: add `/sc:release` to the never-as-worker list at `src/superclaude/core/WORKER-CONTRACT.md` (line 24), to its mirror in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (line 991), and in `tests/skills/test_worker_contract.py` to the pinned sentence and the `NEVER_AS_WORKER` tuple; do not reorder any list (the list and the pinned sentence order their commands differently from the tuple); keep `/sc:release-prep` where it is. Then add the write-verb audit rows (pattern `WRITE_VERB_RE`; a stale row fails) for every matching line of `SKILL.md`, `release.sh` and the command, each classified `read-only` or `never-worker` with a reason that names the never-as-worker list; no row is `wc9-allowed`. The builder generated the rows from the live scan (`_scan_write_verbs`) of the three release files; 16 rows were needed (4 for SKILL.md, 12 for release.sh, none for the command). Judge the classifications: the typed merge-back `gh pr merge` line of SKILL.md, the pinned `gh pr merge` of `do_merge`, `git push` of `do_tag` and the two `git worktree add`/`remove` lines of `open` are `never-worker` (writes); the `gh pr list`/`gh pr view`/`gh api` GET lines and one comment line that describes the worktree writes are `read-only`. Design: `.dev/designs/20261210-release/design.md` section 11 (untracked, read-only).
AC ids in bullet order:
T12.AC1: `uv run pytest tests/skills/test_worker_contract.py` passes with `/sc:release` in all four places and no stale or missing audit row (expect 12 to 28 rows).
T12.AC2: The list in `WORKER-CONTRACT.md`, the mirror line, the pinned sentence and the tuple each name `/sc:release`, and each names the same set of commands as the tuple; their order is not compared.
T12.AC3: No row classifies a write line as `wc9-allowed`.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: 8a2c863ff9a08debabf7adb5f6733503b399e77d
Diff against the start snapshot: These tracked files changed: `src/superclaude/core/WORKER-CONTRACT.md`, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, `tests/skills/test_worker_contract.py`. Start snapshot tree 8a2c863ff9a08debabf7adb5f6733503b399e77d (the Task 11 state): `git diff 8a2c863ff9a08debabf7adb5f6733503b399e77d -- src/superclaude/core/WORKER-CONTRACT.md docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md tests/skills/test_worker_contract.py` (these three are tracked, so the diff works). You may run read-only commands and the tests (no edits, no git writes): `uv run pytest tests/skills/test_worker_contract.py -q` (about 10 s), `uv run ruff check tests/skills/test_worker_contract.py`, and `git grep -n 'sc:release-prep' -- ':!src/superclaude/skills/sc-release-prep-protocol' | head -40` to look for any other place that lists the never-as-worker set. Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill. Codegraph context: index_state=fresh checked_at=2026-12-14T19:48:09Z; graph rows are leads only.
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
