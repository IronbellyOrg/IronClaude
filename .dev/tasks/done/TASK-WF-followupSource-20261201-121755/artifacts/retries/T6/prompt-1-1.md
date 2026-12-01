bda351589afcc96dd9da585390c331a3969ccb2f
Review one task for spec compliance.

Task brief: ## Task 6: Draft the pull request body for the owner

Depends on: Task 3, Task 5

Write `./artifacts/pr-body-draft.md` in this package. It holds a suggested title and body for the owner to use with `/sc:pr-submit --monitor 3`: what changed in the brief (the `Secrets:` line, the `Issue line:` and `Regression gate:` lines at level `full-submit` only, the round block, the whole pinned order and why it differs from the source's listing order), the finding that item 2 was already built and pinned (name the test and the `settle.sh` branch, no code change), the audit subcommand and its report-only limit, one issue line `Refs IronbellyOrg/IronClaude#790` with no closing word beside the number, and a section `Limits` that lists exactly four numbered limits, which the draft states as "four": the text tests prove that each sentence is present and in order, not that an agent obeys it; the audit needs a model-written verdict, so it runs only inside a closeout session; a `Fixes` line still closes the issue at merge; the audit only reports and reopens nothing. Name the four deferred issues by number: 792 (the `worker_done` gate field), 733 (the unattended brief), 799 (the round loop and launch side) and 802 (text hygiene and a secrets redactor).

Acceptance criteria:
- `./artifacts/pr-body-draft.md` exists, names every delivery file of Tasks 1 to 5, contains `Refs IronbellyOrg/IronClaude#790` exactly once and no closing word on the same line as the number.
- Its `Limits` section holds exactly four items and the draft says "four"; it names issues 792, 733, 799 and 802.
- No commit, push or pull request was made by any task, checked in three separate ways: `git rev-parse HEAD` equals the hash in `./artifacts/baseline-head.txt` and `git rev-list --count @{u}..HEAD` prints 0 (no commit); `git ls-remote --heads origin ironbelly/issue-790-brief` prints nothing (no push); `gh pr list --repo IronbellyOrg/IronClaude --head ironbelly/issue-790-brief --state all --json number` prints an empty list (no pull request, read only). The three outputs are saved in `./artifacts/outward-actions-check.log`.

AC ids:
T6.AC1: `./artifacts/pr-body-draft.md` exists, names every delivery file of Tasks 1 to 5, contains `Refs IronbellyOrg/IronClaude#790` exactly once and no closing word on the same line as the number.
T6.AC2: Its `Limits` section holds exactly four items and the draft says "four"; it names issues 792, 733, 799 and 802.
T6.AC3: No commit, push or pull request was made by any task, checked in three separate ways: `git rev-parse HEAD` equals the hash in `./artifacts/baseline-head.txt` and `git rev-list --count @{u}..HEAD` prints 0 (no commit); `git ls-remote --heads origin ironbelly/issue-790-brief` prints nothing (no push); `gh pr list --repo IronbellyOrg/IronClaude --head ironbelly/issue-790-brief --state all --json number` prints an empty list (no pull request, read only). The three outputs are saved in `./artifacts/outward-actions-check.log`.
Global constraints: ---

# Issue 790 follow-up: coordinator brief rules, closeout already_closed and the post-merge Fixes audit

Source: ./source.md
Goal: The coordinator's own worker brief carries the Secrets line, the Fixes or Refs rule, the regression gate line and a hand-back round block in a test-pinned order; closeout's `already_closed` for an issue that GitHub closed at merge is confirmed and left unchanged; and a read-only audit after merge flags a merged `Fixes` pull request whose issue still has remaining items, whether the issue is open or closed.

## Constraints

- Edit sources under `src/superclaude/` and `tests/` only, then refresh the dev copies with `make sync-dev`; `.claude/` mirrors are never staged and never listed in a task.
- Never hardcode a `src/superclaude/` path in an installed primitive (a skill, command, agent, core file or hook text); name the installed path (`~/.claude/skills/sc-closeout-protocol/...`) when one skill points at another.
- Python runs only through `uv run` (for example `uv run pytest tests/issue_pipeline/test_brief.py -q`).
- No task makes a commit, a push or a pull request; the owner opens the pull request after approving this plan. Nothing touches `SuperClaude-Org`, and no Orca link flag is used.
- Do not change `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` or the `launch` subcommand: they shipped in pull request 1017. The wording this plan reuses is read from them, never edited.
Start sha: bda351589afcc96dd9da585390c331a3969ccb2f
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-followupSource-20261201-121755/artifacts/pr-body-draft.md b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-121755/artifacts/pr-body-draft.md
new file mode 100644
index 000000000..fb96d7904
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-121755/artifacts/pr-body-draft.md
@@ -0,0 +1,55 @@
+# Pull request draft for issue 790 (for the owner; open it with `/sc:pr-submit --monitor 3`)
+
+## Suggested title
+
+feat(issue-pipeline): worker brief gets Secrets, Issue line, Regression gate and round block; closeout audit flags a merged closing PR with items left
+
+## Suggested body
+
+### Summary
+
+The coordinator's own worker brief now carries the rules a launched worker needs when it opens a pull request, and closeout gets a read-only check after merge. Nothing in this pull request writes to GitHub, reopens an issue or edits one.
+
+### What changed in the brief
+
+The brief is built by `brief.build` from `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`.
+
+- `Secrets:` line in the head, word for word the line in section 5 of `src/superclaude/core/WORKER-CONTRACT.md`. Every level gets it, because it is one of the fixed lines copied from the contract.
+- `Issue line:` and `Regression gate:` lines, at level `full-submit` only (the only level that opens a pull request). The Issue line says to name the issue on exactly one line of the pull request body, `Fixes` only when every acceptance criterion is delivered once it merges, otherwise `Refs`. The Regression gate says to run the repository's own checks before any commit or push and, when a check fails or cannot run, to make no commit and no push and end `failed` or `blocked`.
+- A round block (`Round <n> for issue <N>`, the earlier pull requests as `#21, #15`, and the remaining items read from `.dev/issues/<N>/remaining.md` as data), at level `full-submit` and round 2 or more. `brief.build` gets two keyword-only arguments, `round_no` and `prior_prs`, validated like `render_prompt` (refusals `bad-round` and `bad-prs`). Round 1 output is byte-identical to the brief without them.
+- Pinned order of a `full-submit` brief: the head (which holds `Secrets:`), the launch marker, `Issue line:`, `Regression gate:`, the round lines (round 2 or more), `Launch prompt:`, `Report:`. This differs on purpose from the order the source lists the items in (Fixes or Refs, secrets, gate, round): `Secrets:` stays in the head because it is a fixed contract line, and a test compares line indexes to pin the order.
+- The slots stay free of issue text: `{N}`, `{STAGE}`, `{NONCE}`, `{ROUND}` and `{PRS}` are filled only from validated whole numbers, closed words or a 32-hex nonce.
+
+### Item 2 was already built
+
+Closeout already reports `already_closed` for an issue GitHub closed at merge. It is the early closed-state branch of `cmd_issue` in `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` (the `issue_out already_final how=already_closed none "$extra"` line), pinned by `test_issue_closed_is_already_final_and_never_closed_twice` in `tests/skills/test_closeout_protocol.py`. No code change: this pull request leaves that branch, `do_close` and that test alone.
+
+### The post-merge audit
+
+`settle.sh audit <PR> --issue <N> --dir <D> --verdict <file> --match <M>` reports a merged pull request that names an issue with a closing word while the done-check lists criteria not delivered, whether the issue is open or closed. It prints one `AUDIT` line (`clear`, `flagged` with `remaining=<k>`, or `escalated` with a `why` token), calls no `gh` write verb, and never changes an `ISSUE` line. The closeout skill runs it as step (d) of wave 2 and prints it in a new `audit` field of the result block; a flagged result uses a fixed hand-back sentence that names the issue number and the count and says nothing was reopened or edited.
+
+### Files
+
+Brief: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/cli/issue_pipeline/brief.py`, `tests/issue_pipeline/test_brief.py`, `tests/skills/test_launch_prompt_handoff.py`.
+
+Closeout: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `src/superclaude/skills/sc-closeout-protocol/SKILL.md`, `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`, `src/superclaude/skills/sc-closeout-protocol/refs/result.md`, `src/superclaude/skills/sc-closeout-protocol/templates/result.md`, `src/superclaude/commands/closeout.md`, `tests/skills/test_closeout_protocol.py`.
+
+### Limits
+
+There are four limits.
+
+1. The text tests prove that each sentence is present and in order, not that an agent obeys it.
+2. The audit needs a model-written verdict, so it runs only inside a closeout session.
+3. A `Fixes` line still closes the issue at merge; the audit cannot stop that.
+4. The audit only reports and reopens nothing.
+
+### Deferred, not in this pull request
+
+- 792: the `worker_done` gate field.
+- 733: the unattended mode of `/sc:implement` (the unattended brief).
+- 799: the hand-back round loop, its cap and the launch side.
+- 802: text hygiene and a secrets redactor.
+
+### Issue
+
+Refs IronbellyOrg/IronClaude#790
diff --git a/.dev/tasks/to-do/TASK-WF-followupSource-20261201-121755/artifacts/outward-actions-check.log b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-121755/artifacts/outward-actions-check.log
new file mode 100644
index 000000000..fa855fc70
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-121755/artifacts/outward-actions-check.log
@@ -0,0 +1,12 @@
+# T6 outward-action checks (all read only)
+## 1. no commit
+HEAD=27739540c116f1e1fa70fc000e12eda7d8d819c1
+baseline=27739540c116f1e1fa70fc000e12eda7d8d819c1
+HEAD equals baseline: no commit
+upstream: origin/integration
+rev-list --count @{u}..HEAD: 0
+## 2. no push (git ls-remote --heads origin ironbelly/issue-790-brief; empty means none)
+rc=0
+## 3. no pull request (gh pr list --repo IronbellyOrg/IronClaude --head ironbelly/issue-790-brief --state all --json number)
+[]
+rc=0


Codegraph context
index_state: fresh
checked_at: 2026-12-01T13:39:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none (two new Markdown and log files; no symbol changed).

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
