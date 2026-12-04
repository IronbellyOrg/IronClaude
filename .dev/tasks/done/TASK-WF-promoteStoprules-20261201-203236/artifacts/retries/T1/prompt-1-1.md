58386e4ef60315e766b9c50d198b9555cd5df5d1
Review one task for spec compliance.

Task brief: ## Task 1: Copy the grader agent, skill, rubric, canaries and script (rows 3, 5, 6, 7, 8)

Create these five files as byte-identical copies from the archive, checking the source sha256 first and the target sha256 after:
- `src/superclaude/agents/finding-grader.md` from `src/superclaude/agents/finding-grader.md` in the archive, sha256 `6e2ec898e7566b443be12fbe0927e55f7112f24eac445bd58d416ab0ed7d0b36`
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, sha256 `d4abb5a231287c8ca5cde17170a1cb055fcc3262e12b3150e03eabfec6c38017`
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json`, sha256 `13bdd1ff4c749e8c1c91ca60959272e6d028990d6543c412c2d8dc3a86bca2c4`
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`, sha256 `dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61`
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, sha256 `0d006cf596b7f43f8632aac5dcb4316101a65d3f24d012a345cefa0cfcf867e2` (2,050 lines, kept whole)

None of the five paths exists before the task (`git ls-files` prints nothing for them). Do not copy `__pycache__` or any other file from the archive skill folder.

Acceptance criteria:
- `sha256sum` of each of the five targets equals the value above, and `wc -l` of `stoprule.py` prints 2050.
- `git status --short --untracked-files=all` shows exactly these five new paths under `src/superclaude/` and nothing else changed under `src/`.
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/` holds exactly the files `SKILL.md`, `refs/canaries.json`, `refs/rubric.md` and `scripts/stoprule.py`.


AC ids: Ti.ACk are the bullets under "Acceptance criteria:" of Task 1 in order: T1.AC1 is the first bullet, T1.AC2 the second, and so on.
Global constraints: 
- Scope is the 22 paths of the manifest and nothing else: rows 1 to 16 and mirror rows M1 to M6. Do not edit `src/superclaude/commands/spec-panel.md`, `plugins/superclaude/commands/spec-panel.md`, any Diffgate, Ledger, Ponytail or Armb file, or any other test or doc. A test that fails because of a file outside the rows is a hard blocker: write it to `.dev/issues/877/blocker.md` and stop; never mark a failing check invalid.
- The archive source prefix is `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/` (written below as the archive). The command source is `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/source/spec-panel-stoprule.md`. Every NEW row: compare the source sha256 with the manifest value before copying, copy with `cp` (byte-identical), compare the target sha256 again after. A mismatch before the copy stops the task.
- Owner decisions already taken (findings, "Decisions asked of the owner", recommended answers): keep-and-commit with `stoprule.py` kept whole; the #520 conflict accepted with the #549 plan owner as owner and "stoprule's report maps to `review-ledger/1`" as end condition (write the statement to `./artifacts/pr-body.md` for use as the pull request body, in no frozen file); hard-gate text merged hunk by hunk, with the hard-gate part of hunk 4 not copied; design documents under `docs/designs/`; #877 merges before #734; the inherited `src/superclaude/examples/release-spec-template.md` path in the command stays as it is.
- Do not add `## Unattended mode`, `--unattended` or `--report-dir` anywhere (that is issue 734). The command keeps its one disclaimer line that the variant does not accept `--unattended`.
- Never stage anything under `.claude/` (output of `make sync-dev`, gitignored); stage `.dev/tasks`. Open nothing against the upstream repository; the pull request goes to `IronbellyOrg/IronClaude`, base `integration`.
- Findings in `findings.md` mark the installed copies under `~/.claude` as unreachable and accepted (R-1); the archive is the source for every row.
Start sha: 58386e4ef60315e766b9c50d198b9555cd5df5d1
Diff against the start snapshot: Task T1 created five new untracked files (no existing file was changed). Their full contents are the diff; read them at these repo-relative paths under /home/coder/workspaces/worktrees/IronClaude/issue-877:
- src/superclaude/agents/finding-grader.md
- src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md
- src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json
- src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md
- src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py
The sources they were copied from are under /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/ (same relative paths).
Task-owned evidence (sha256 values, cmp results, line count, folder listing, git status with --untracked-files=all, all taken after the copy): /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-promoteStoprules-20261201-203236/artifacts/t1-checks.log. Cite it as ./artifacts/t1-checks.log:<line>. Scoped lint of stoprule.py: "uv run ruff check" reported "All checks passed!".

Codegraph context
index_state: fresh
checked_at: 2026-12-01T20:40:20Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-877
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-877
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: no existing symbol's definition, signature or behaviour changed (new files only); no dependents to list.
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
