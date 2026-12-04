8ea60a1a8e28f7b0c61127f4c92411f844023019
Review one task for spec compliance.

Task brief: ## Task 4: Create the command static test with edited expectations (row 15)

Depends on: Task 1, Task 2, Task 3

Create `tests/skills/test_spec_panel_stoprule.py` by copying the archived test (source sha256 `a870bb31f275c8bf365346920f3090f1cc23c75741cd33316edcefd2350b8294`, 286 lines), then edit only the expectations that the hunks of Task 3 change: the allowed-edit line numbers and constants that pin the base text (position constants at about lines 54 to 61), and the drift test `test_variant_equals_the_base_outside_the_replaced_blocks` plus `test_variant_has_no_unattended_mode` at about lines 193 to 201 so that the allowed edits of hunks 1, 2, 3, 5, 6 (FR-10) and 7 are accepted and nothing else is. Do not edit the test that pins the rubric sha256 (`RUBRIC_SHA12 = "dbc4926c7421"`), the base fixture hash `BASE_SHA256`, the 472-line assertion, or the cap-text assertion at about line 167. Read the test and the new command before editing; each edit is the smallest one that makes the test describe the promoted command.

Acceptance criteria:
- `uv run pytest tests/skills/test_spec_panel_stoprule.py -q` passes with no skipped or xfailed test added by this change; the pass count is written to `./artifacts/pr-body.md`.
- Reverting any one adopted hunk in the command (checked once by hand, then restored) makes the drift test fail, which shows the edited expectations are not vacuous.
- The sha256 of the rubric test assertion lines is unchanged from the archive (`diff` of the lines containing `RUBRIC_SHA12` between archive and target prints nothing).


AC ids: Ti.ACk are the bullets under "Acceptance criteria:" of Task 4 in order: T4.AC1 is the first bullet, T4.AC2 the second, and so on.
Global constraints: 
- Scope is the 22 paths of the manifest and nothing else: rows 1 to 16 and mirror rows M1 to M6. Do not edit `src/superclaude/commands/spec-panel.md`, `plugins/superclaude/commands/spec-panel.md`, any Diffgate, Ledger, Ponytail or Armb file, or any other test or doc. A test that fails because of a file outside the rows is a hard blocker: write it to `.dev/issues/877/blocker.md` and stop; never mark a failing check invalid.
- The archive source prefix is `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/` (written below as the archive). The command source is `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/source/spec-panel-stoprule.md`. Every NEW row: compare the source sha256 with the manifest value before copying, copy with `cp` (byte-identical), compare the target sha256 again after. A mismatch before the copy stops the task.
- Owner decisions already taken (findings, "Decisions asked of the owner", recommended answers): keep-and-commit with `stoprule.py` kept whole; the #520 conflict accepted with the #549 plan owner as owner and "stoprule's report maps to `review-ledger/1`" as end condition (write the statement to `./artifacts/pr-body.md` for use as the pull request body, in no frozen file); hard-gate text merged hunk by hunk, with the hard-gate part of hunk 4 not copied; design documents under `docs/designs/`; #877 merges before #734; the inherited `src/superclaude/examples/release-spec-template.md` path in the command stays as it is.
- Do not add `## Unattended mode`, `--unattended` or `--report-dir` anywhere (that is issue 734). The command keeps its one disclaimer line that the variant does not accept `--unattended`.
- Never stage anything under `.claude/` (output of `make sync-dev`, gitignored); stage `.dev/tasks`. Open nothing against the upstream repository; the pull request goes to `IronbellyOrg/IronClaude`, base `integration`.
- Findings in `findings.md` mark the installed copies under `~/.claude` as unreachable and accepted (R-1); the archive is the source for every row.
Start sha: 8ea60a1a8e28f7b0c61127f4c92411f844023019
Diff against the start snapshot: Task T4 created one new untracked file: tests/skills/test_spec_panel_stoprule.py (341 lines). It is the archived test .dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/tests/skills/test_spec_panel_stoprule.py (sha256 a870bb31f275c8bf365346920f3090f1cc23c75741cd33316edcefd2350b8294, 286 lines) plus the edits in the diff below. It tests the command created by task T3, /home/coder/workspaces/worktrees/IronClaude/issue-877/src/superclaude/commands/spec-panel-stoprule.md. The task text lists what may and may not be edited: not RUBRIC_SHA12, not BASE_SHA256, not the 472-line assertion, not the cap-text assertion.
Task-owned evidence, all taken after the work (cite as ./artifacts/<file>:<line>), under /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-promoteStoprules-20261201-203236/artifacts/: t4-checks.log (source hash, protected-line comparisons, full diff archive test -> new test), t4-edited-test.log (the edited test: 24 passed), t4-unedited-vs-archive.log (the copied test unedited against the archived command: 24 passed), t4-unedited-vs-edited.log (unedited against the edited command: one failure, the drift test), t4-revert-check.log (each adopted edit reverted one at a time: the drift test fails each time; the command is restored by hash), pr-body.md (the pass count written for the pull request body).

Diff, archived test -> new test ("<" archived, ">" new):
61a62,86
> # Edits adopted from today's /sc:spec-panel in the promotion (hunks 1, 2, 3, 5, 6 FR-10 and 7 of the
> # stoprule record), again keyed by base line number: the same text anywhere else is drift.
> MCP_LINE = 6  # hunk 1: today's mcp-servers
> USAGE_AFTER = 22  # hunk 2: the restored second usage line follows the first one
> TDD_LINE = 35  # hunk 3: today's --target-release sentence follows step 6a
> ROADMAP_WORDING = {
>     36,
>     38,
> }  # hunk 3: steps 6b and 6d say "roadmap generation", not sc:roadmap
> TEMPLATE_LINE = 311  # hunk 5: today's table-template wording
> FR10 = 328  # hunk 6: today's FR-10 clause (every input class gets a row or a one-line reason)
> ROADMAP_ROWS = {399, 400}  # hunk 7: the two sc:roadmap integration rows are removed
> TARGET_RELEASE_SENTENCE = (
>     "    When `--target-release <release>` is passed (in any run), that value is used as "
>     "the target release and the question above is not asked."
> )
> SECOND_USAGE = (
>     "/sc:spec-panel-stoprule [specification_content|@file] [--target-release <release>] "
>     "[--output <file>] [--improve]"
> )
> TEMPLATE_TODAY = (
>     "**Template** (7 columns, one row per input class that applies to the guard; the six "
>     "classes below are the menu, not a quota, so leave out a class that cannot occur for the "
>     "guard and say why in one line):"
> )
95a121,146
>         elif n == MCP_LINE:
>             out.append(line.replace("[context7]", "[litellm, context7]"))
>         elif n in ROADMAP_WORDING:
>             adopted = line.replace(
>                 "output intended for sc:roadmap)",
>                 "output intended for roadmap generation)",
>             ).replace(
>                 "feed the output into sc:roadmap (",
>                 "feed the output into roadmap generation (",
>             )
>             assert adopted != line, (
>                 f"base line {n} holds no sc:roadmap wording to adopt"
>             )
>             out.append(adopted)
>         elif n == TEMPLATE_LINE:
>             out.append(TEMPLATE_TODAY)
>         elif n == FR10:
>             adopted = line.replace(
>                 "all guards enumerated)",
>                 "all guards enumerated, and every input class either given a row or left out "
>                 "with its one-line reason)",
>             )
>             assert adopted != line, f"base line {n} holds no FR-10 clause to adopt"
>             out.append(adopted)
>         elif n in ROADMAP_ROWS:
>             continue
97a149,152
>         if n == USAGE_AFTER:
>             out.append(SECOND_USAGE)
>         if n == TDD_LINE:
>             out.append(TARGET_RELEASE_SENTENCE)

Codegraph context
index_state: fresh
checked_at: 2026-12-01T20:40:20Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-877
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-877
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: no existing symbol's definition, signature or behaviour changed (new file only); no dependents to list.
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
