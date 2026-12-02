101571345a45adc732ccf7f1c982bb8a80a17c73
Review one task for spec compliance.

Task brief: ## Task 2: Copy the design document, five fixtures and the script test (rows 2, 10, 11, 12, 13, 14, 16)

Create these files as byte-identical copies from the archive with the same before and after hash check:
- `docs/designs/spec-panel-stoprule.md`, sha256 `512c8f322959abe9a6c82c126accf457651221a5e965e2b2e420c0a4d9c2eb5d` (design documents land under `docs/designs/`)
- `tests/skills/fixtures/stoprule/ctl-r1/review3-claims.jsonl`, sha256 `46b1dc0673d138ddd35f86ffe024e49abe31bb28352ea959307fb3d747df0097`
- `tests/skills/fixtures/stoprule/ctl-r1/review3-expected.json`, sha256 `3e2618edf14720ebdfa9edcf0fb63e4f3f0e543fd8d130c91f26f2e0de2d356a`
- `tests/skills/fixtures/stoprule/ctl-r1/spec-v2.md`, sha256 `85ac96b46cebba0f9a2d16f0d5632e25c91ec251fcf800738c3f358d3a163f15`
- `tests/skills/fixtures/stoprule/ctl-r1/spec-v3.md`, sha256 `fbe196a7033275eace865af8fe1f4d5aa8534c83514be49876fd76da3e84cb03`
- `tests/skills/fixtures/stoprule/spec-panel-armb-base.md`, sha256 `c8d80346a96cb528fce6cff3bcadfed5bc95d1eee48dea0ac275404314b8df2f` (472 lines; pinned by the command test)
- `tests/skills/test_stoprule_script.py`, sha256 `f82c64b75232ffd7c10d46abe46943ab2b80f9465d65af6cc1ce11bb8409457f`

Acceptance criteria:
- `sha256sum` of each target equals the value above; `wc -l tests/skills/fixtures/stoprule/spec-panel-armb-base.md` prints 472.
- Run `uv run pytest tests/skills/test_stoprule_script.py -q` after Task 1 and this task. If it passes, write the pass count to `./artifacts/pr-body.md`; if any test fails, write the failing test names and output to `.dev/issues/877/blocker.md` and stop (findings OQ-12: a failing copied test stops this promotion and returns the record to the owner).
- The fixture folder `tests/skills/fixtures/stoprule/` contains exactly the five fixture files above.


AC ids: Ti.ACk are the bullets under "Acceptance criteria:" of Task 2 in order: T2.AC1 is the first bullet, T2.AC2 the second, and so on.
Global constraints: 
- Scope is the 22 paths of the manifest and nothing else: rows 1 to 16 and mirror rows M1 to M6. Do not edit `src/superclaude/commands/spec-panel.md`, `plugins/superclaude/commands/spec-panel.md`, any Diffgate, Ledger, Ponytail or Armb file, or any other test or doc. A test that fails because of a file outside the rows is a hard blocker: write it to `.dev/issues/877/blocker.md` and stop; never mark a failing check invalid.
- The archive source prefix is `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/` (written below as the archive). The command source is `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/source/spec-panel-stoprule.md`. Every NEW row: compare the source sha256 with the manifest value before copying, copy with `cp` (byte-identical), compare the target sha256 again after. A mismatch before the copy stops the task.
- Owner decisions already taken (findings, "Decisions asked of the owner", recommended answers): keep-and-commit with `stoprule.py` kept whole; the #520 conflict accepted with the #549 plan owner as owner and "stoprule's report maps to `review-ledger/1`" as end condition (write the statement to `./artifacts/pr-body.md` for use as the pull request body, in no frozen file); hard-gate text merged hunk by hunk, with the hard-gate part of hunk 4 not copied; design documents under `docs/designs/`; #877 merges before #734; the inherited `src/superclaude/examples/release-spec-template.md` path in the command stays as it is.
- Do not add `## Unattended mode`, `--unattended` or `--report-dir` anywhere (that is issue 734). The command keeps its one disclaimer line that the variant does not accept `--unattended`.
- Never stage anything under `.claude/` (output of `make sync-dev`, gitignored); stage `.dev/tasks`. Open nothing against the upstream repository; the pull request goes to `IronbellyOrg/IronClaude`, base `integration`.
- Findings in `findings.md` mark the installed copies under `~/.claude` as unreachable and accepted (R-1); the archive is the source for every row.
Start sha: 101571345a45adc732ccf7f1c982bb8a80a17c73
Diff against the start snapshot: Task T2 created seven new untracked files (no existing file was changed). Their full contents are the diff; read them at these repo-relative paths under /home/coder/workspaces/worktrees/IronClaude/issue-877:
- docs/designs/spec-panel-stoprule.md
- tests/skills/fixtures/stoprule/ctl-r1/review3-claims.jsonl
- tests/skills/fixtures/stoprule/ctl-r1/review3-expected.json
- tests/skills/fixtures/stoprule/ctl-r1/spec-v2.md
- tests/skills/fixtures/stoprule/ctl-r1/spec-v3.md
- tests/skills/fixtures/stoprule/spec-panel-armb-base.md
- tests/skills/test_stoprule_script.py
Their sources are under /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/ (same relative paths).
Task-owned evidence (taken after the copy): /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-promoteStoprules-20261201-203236/artifacts/t2-checks.log (sha256 values, cmp results, 472-line count, fixture folder listing; cite as ./artifacts/t2-checks.log:<line>); the copied script test run: /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-promoteStoprules-20261201-203236/artifacts/t2-script-test.log (cite as ./artifacts/t2-script-test.log:<line>); the pass count written for the pull request body: /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-promoteStoprules-20261201-203236/artifacts/pr-body.md (cite as ./artifacts/pr-body.md:<line>).
The task text says the pass count goes to ./artifacts/pr-body.md on pass; on a failure it says to write the failing test names to .dev/issues/877/blocker.md and stop. The run passed, so no blocker file exists.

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
