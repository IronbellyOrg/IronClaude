388df8237724614217d9572b513db6a30cac61cf
Review one task for spec compliance.

Task brief: Task 17 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (section "## Task 17: Write the CLAUDE.md patch, update CONTRIBUTING.md and the changelog rule file", plan lines 263-272; read them). Work asked: do NOT edit `CLAUDE.md` (it is pinned by sha256 in `tests/core/test_project_claude_md_absolute_rules.py` and is 3 bytes under its size ceiling, so both edits need the issue 769 owner's yes); instead write the patch to `./artifacts/claude-md-patch.md` in the package as exact before and after text: (1) the release sentence at line 135, (2) `release.sh open` in the paragraph on internal temporary checkouts at line 152 (the count becomes the number of cases listed after the edit); the patch file states it waits for the issue 769 owner, that the pin and the byte ceiling need refreshing with it, and that pull request A's body must list it as waiting. In `CONTRIBUTING.md` replace the sentence at line 74. In `src/superclaude/rules/core/changelog_maintenance.md` add one sentence under each of Step 4 (tagging) and Step 5 (GitHub release): "In the IronClaude repository, run `/sc:release X.Y.Z` (or Steps 4 and 5 of `docs/developer-guide/release-procedure.md`) instead of tagging from this rule." Re-read `docs/developer-guide/documentation-index.md`, `docs/developer-guide/README.md` (line 58) and `docs/developer-guide/git-standards-protocols.md` (line 595) and edit one only if it restates the old integration-to-master model. The builder edited `documentation-index.md` (three lines) and `README.md` (one line) because they still said "G1-G9" or "go/no-go checks", words the new page no longer uses; `git-standards-protocols.md` line 595 only links the page and was not edited. Judge whether those four doc edits are in scope of "edit one only if it restates the old model".
AC ids in bullet order:
T17.AC1: `CLAUDE.md` is unchanged (`git diff --stat -- CLAUDE.md` prints nothing), `uv run pytest tests/core/test_project_claude_md_absolute_rules.py` passes, and `./artifacts/claude-md-patch.md` holds the before and after text of both edits (line 135 and the line 152 paragraph, with the case count matching the cases listed) and the words "waiting for the issue 769 owner".
T17.AC2: `CONTRIBUTING.md` no longer says a maintainer promotes `integration` to `master` without naming staging.
T17.AC3: The rule file carries the IronClaude-only sentence under both steps and no other change; `grep -rn 'release-procedure' docs CLAUDE.md CONTRIBUTING.md` before and after shows no link that breaks.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: 388df8237724614217d9572b513db6a30cac61cf
Diff against the start snapshot: Tracked files changed: `CONTRIBUTING.md`, `src/superclaude/rules/core/changelog_maintenance.md`, `docs/developer-guide/documentation-index.md`, `docs/developer-guide/README.md`; start snapshot tree 388df8237724614217d9572b513db6a30cac61cf (the Task 16 state): `git diff 388df8237724614217d9572b513db6a30cac61cf -- CONTRIBUTING.md src/superclaude/rules/core/changelog_maintenance.md docs/developer-guide/documentation-index.md docs/developer-guide/README.md`. The patch file is `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/artifacts/claude-md-patch.md` (new, staged with the package). You may run read-only commands and tests (no edits, no git writes): `git diff --stat -- CLAUDE.md`, `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q`, `make verify-sync`, `grep -rn 'release-procedure' docs CLAUDE.md CONTRIBUTING.md`; compare the patch's "before" text with `sed -n '135p;152p' CLAUDE.md` byte for byte. Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill. Codegraph context: index_state=fresh checked_at=2026-12-14T19:48:09Z; graph rows are leads only.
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
