ef767cc2ad5842dfb799780b5d7bd0a735585191
Review one task for spec compliance.

Task brief: 
## Task 8: Document the flag in both user guides and pin it

Depends on: Task 5

Covers D19.6 row for the two guides and issue 1276 criterion 6, second half. In `docs/user-guide/commands.md` add `[--frozen-head]` to the syntax line (line 537) and one short paragraph after the "Merge guard" paragraph (line 550) saying what the flag does, how to type it (`/sc:pr-submit --monitor 3 --frozen-head --head <branch> --base <branch> ...`), that the clamp is a protocol rule the model follows and not a mechanical push block, that findings are recorded in the run log and any fix goes in a separate pull request, and that the plan gate is skipped. In `docs/user-guide/flags.md` add one table row for `--frozen-head` in the PR Submit table after the `--merge-guard` row (line 221), keeping `--merge-guard` as the row directly after `--conflict-max-tier`. Add `test_the_user_guides_document_the_frozen_head_flag` to `tests/pr_submit/test_merge_guard_protocol.py`, modelled on the test at line 768 and using its `GUIDES` constant.

Acceptance criteria:
- T8.AC1: The test asserts the syntax line holds `[--frozen-head]`, the commands guide mentions the typed command, "frozen" and the separate-pull-request fix path, and the flags guide has a row starting ``| `--frozen-head` ``; it passes with the guides as edited and fails if either guide drops the flag.
- T8.AC2: `uv run pytest tests/pr_submit/test_merge_guard_protocol.py -k test_the_user_guides_document_the_frozen_head_flag` passes, and `test_the_user_guides_document_the_flag_the_clear_command_and_the_open_gate` still passes unchanged.
- T8.AC3: The delivery gates pass from the repository root: `uv run pytest tests/pr_submit -k 'frozen_head or test_the_user_guides_document_the_frozen_head_flag'` shows all 10 named tests (parameterized cases may add more), `uv run pytest tests/pr_submit` is green, `uv run pytest` shows no new failure against the base (a pre-existing failure is reported with its name, not hidden), `make lint` passes, `make sync-dev` then `make verify-sync` pass, and `git status --short` shows no `.claude/` path except an unchanged `.claude/settings.json` as staged content.
Global constraints: 
## Constraints

- Scope is design section 19 (D19.1 to D19.6, with separable item PS-1b) and nothing else. Sources, in the order they were read: the closed design `.dev/designs/20261210-release-testing/design.md` section 19, section 12 items PS-1 and PS-1b, section 15 rows 26 and 27 (what was cut) and `summary.md` section 4, all in the release-testing-skill worktree; the brainstorm `.dev/brainstorms/20261210-release-testing/merged-requirements.md`; the pr-submit research `.dev/designs/20261210-release-testing/research/pr-submit.md` section 8 candidate A; the issue 1276 body, whose acceptance criteria name the 10 tests. Line numbers in the research are from 10 Dec and have moved; this plan uses the lines read in this checkout on 11 Dec.
- Do not re-add cut items: no hook that blocks a push, no replies or resolves on a frozen pull request, no rule keyed on a branch name, no new state or event that records a finding and opens a fix pull request. The clamp is a protocol rule the model follows, not a mechanical block.
- Do not reword the existing Wave 4, Wave 6 or Wave 6b bullets of the pr-submit skill, the existing Wave 0 plan gate bullet or the Wave 0 merge-guard bullet: tests pin them. New text goes in new bullets, rows and lines.
- `src/superclaude/pr_submit/fsm.py` is the reference model that tests call; the model-run waves live in the skill prose. `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` must stay free of shell and version-control tokens (`test_tn50_core_pure_no_gh_git_tokens` stays green unchanged).
- No edit to `CLAUDE.md`, `docs/developer-guide/release-procedure.md` or any release-testing file. No run-log event, state or persisted field is added, so nothing records the flag for a resumed run.
- Edit only under `src/superclaude/`, `docs/user-guide/` and `tests/pr_submit/`. `.claude/` copies come from `make sync-dev` only and are never staged.
- The pull request is opened later by `/sc:pr-submit --monitor 3` (not frozen), targeting integration and naming issue 1276 in the body; no gate or validator file is touched, so no Generator-Constraint section is expected.
Start sha: ef767cc2ad5842dfb799780b5d7bd0a735585191
Diff against the start snapshot: 
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 0eec8ebcf..da437998d 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -534,7 +534,7 @@ PM Agent:
 **Syntax:**
 
 ```
-/sc:pr-submit [--monitor {0,1,2,3}] [--max-rounds N≤6] [--poll-interval ≥30] [--timeout 600] [--silence-timeout 300] [--base <branch>] [--head <branch>] [--title ...] [--body ...] [--pr <N>] [--conflict-max-tier {0,1,2}] [--merge-guard {draft,off}] [--output-dir <dir>] [--resume <run-log.jsonl>]
+/sc:pr-submit [--monitor {0,1,2,3}] [--max-rounds N≤6] [--poll-interval ≥30] [--timeout 600] [--silence-timeout 300] [--base <branch>] [--head <branch>] [--title ...] [--body ...] [--pr <N>] [--conflict-max-tier {0,1,2}] [--merge-guard {draft,off}] [--frozen-head] [--output-dir <dir>] [--resume <run-log.jsonl>]
 ```
 
 **Merge conflicts:** `--monitor` defaults to `3`, but `--conflict-max-tier` defaults to `0` (detect and report only). These are independent ceilings: raising the conflict cap does not grant more monitor authority. Monitor 0 skips conflict handling; monitor 1 and above detect conflicts before the first review and report a per-file plan before editing. A branch that is merely behind the base is reported, not automatically rebased.
@@ -549,6 +549,8 @@ Tier 3 conflicts need human resolution: for example protected/migration paths, b
 
 **Merge guard:** `--merge-guard` defaults to `draft` and acts only at monitor `3`. When a verified finding of Medium severity or higher is routed to a fix, the PR becomes a draft before any edit, so nobody merges it while the fix exists only locally; it becomes ready again only after the fix push is confirmed on the PR head, before the replies and the re-review request. A PR that was already a draft is never made ready by the run. If the run ends with unpublished or uncertain work, or cannot read the PR's draft and ready history, the PR stays a draft and the output reports `merge_guard: held` with the reason and the clear command, `gh pr ready <N> --repo <REPO>`, which marks it ready by hand. `--merge-guard off` leaves the PR untouched and prints "Remediation is unprotected: --merge-guard off." once. Drafts and ready transitions can change which reviews and workflows run; this behaviour is unverified until the owner runs the disposable-PR gate, so treat the guard as untested until then.
 
+**Frozen head:** `--frozen-head` is for a pull request whose head must not change, such as a promotion or release pull request. Type it with `--monitor 3`, as the repo rule requires: `/sc:pr-submit --monitor 3 --frozen-head --head <branch> --base <branch>`. Before any step it caps the effective monitor at 1 (0 stays 0), forces `--conflict-max-tier` to 0 and skips the plan gate. The run still waits for the Augment and Codex reviews and for CI, verifies findings and records them in the run log (`finding_verified` and `route_decision`), but it never edits, commits, pushes, replies, resolves, re-triggers a reviewer or toggles draft state. Its report says the head is frozen instead of asking "fix these? y/n". A fix goes in a separate pull request, or the candidate is dropped and a new commit is promoted. This is a rule the model follows, not a mechanical push block, and nothing records the flag for a resumed run, so type `--frozen-head` again with `--resume`. When Augment declines a very large pull request, one fallback review comment may still be posted; the head does not change.
+
 **Examples (run in Claude Code, not a shell):**
 
 ```text
diff --git a/docs/user-guide/flags.md b/docs/user-guide/flags.md
index 596b19776..25e84ab3d 100644
--- a/docs/user-guide/flags.md
+++ b/docs/user-guide/flags.md
@@ -219,6 +219,7 @@ Operations: `status`, `add <path>...`, `commit [<path>...]`, `branch [list | cre
 | `--max-rounds` | Remediation cycles | Number (default `4`, hard cap `6`) |
 | `--conflict-max-tier` | Highest merge-conflict tier permitted, subject to the monitor ceiling | `0` (default: detect and report only), `1` (also root `uv.lock` regeneration, opt-in), `2` (also initial intent-based text/tree resolution at monitor `3`) |
 | `--merge-guard` | Hold the PR as a draft while a fix cycle runs, at monitor `3` only | `draft` (default), `off` |
+| `--frozen-head` | Review a PR whose head must not change: caps the effective monitor at `1` (`0` stays `0`), forces the conflict tier to `0` and skips the plan gate; no edit, commit, push, reply, resolve, re-trigger or draft change | Switch with no value (default off); type it with `--monitor 3`, and again with `--resume` |
 | `--head` / `--base` / `--title` / `--body` | PR details | Branch names, text |
 
 The monitor ceiling and conflict cap are independent: monitor defaults to `3`, conflict cap to `0`. Raising the cap does not authorize Tier 3 resolution or bypass monitor limits; monitor `0` skips conflict handling entirely. Eligible Tier 1 cases at monitor `1` propose, at `2` leave a validated uncommitted merge, and at `3` may push. Tier 2 requires monitor `3`, cap `2`, at least two remaining rounds and at most eight text-conflict files, and runs only before the first review. Thus `--max-rounds 1` cannot fund Tier 2 resolution. Only one conflict cycle is allowed per run; late text conflicts halt. A conflict that first appears while the CI wait is running gets one more Tier 1 sync only when no conflict cycle started earlier in the run; it needs `--conflict-max-tier` of at least 1 at every monitor level (with the default cap of 0 it ends with `tier_above_cap`), and with a cap of at least 1 monitor 1 only proposes and monitor 2 only leaves a validated uncommitted merge, both only after a `clean` or `report_only` review, and only monitor 3 pushes; a late text (Tier 2) conflict halts.
diff --git a/tests/pr_submit/test_merge_guard_protocol.py b/tests/pr_submit/test_merge_guard_protocol.py
index 23c547b8c..17c929a6b 100644
--- a/tests/pr_submit/test_merge_guard_protocol.py
+++ b/tests/pr_submit/test_merge_guard_protocol.py
@@ -787,6 +787,38 @@ def test_the_user_guides_document_the_flag_the_clear_command_and_the_open_gate()
     assert names.index("`--merge-guard`") == names.index("`--conflict-max-tier`") + 1
 
 
+def test_the_user_guides_document_the_frozen_head_flag():
+    """Issue 1276: both user guides document `--frozen-head`: the syntax line, the typed
+    command, what it clamps and skips, that fixes go elsewhere, and the resume caveat."""
+    commands = " ".join((GUIDES / "commands.md").read_text(encoding="utf-8").split())
+    flags = (GUIDES / "flags.md").read_text(encoding="utf-8")
+    assert "[--frozen-head]" in commands
+    assert "**Frozen head:**" in commands
+    assert (
+        "/sc:pr-submit --monitor 3 --frozen-head --head <branch> --base <branch>"
+        in commands
+    )
+    assert "caps the effective monitor at 1 (0 stays 0)" in commands
+    assert "forces `--conflict-max-tier` to 0 and skips the plan gate" in commands
+    assert "Its report says the head is frozen" in commands
+    assert "A fix goes in a separate pull request" in commands
+    assert "a rule the model follows, not a mechanical push block" in commands
+    assert "type `--frozen-head` again with `--resume`" in commands
+    row = next(
+        line for line in flags.splitlines() if line.startswith("| `--frozen-head`")
+    )
+    assert "caps the effective monitor at `1`" in row
+    assert "skips the plan gate" in row
+    assert "no value" in row and "`--monitor 3`" in row and "`--resume`" in row
+    names = [
+        line.split("|")[1].strip()
+        for line in flags.splitlines()
+        if line.startswith("| `--")
+    ]
+    # the new row follows `--merge-guard`, which keeps its place after the conflict cap
+    assert names.index("`--frozen-head`") == names.index("`--merge-guard`") + 1
+
+
 # --- resume row 4 branches on the held cycle's push kind (review finding) ----------
 
 

Codegraph context
index_state: fresh (graph:unresolved: dependents below come from Grep and Read)
checked_at: 2026-12-11T20:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
projectPath: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: the existing guide test test_the_user_guides_document_the_flag_the_clear_command_and_the_open_gate (tests/pr_submit/test_merge_guard_protocol.py:768) requires `--merge-guard` to be the row right after `--conflict-max-tier` in flags.md; the new row sits after `--merge-guard`, and that test passes (the whole tests/pr_submit folder: 2268 passed, ./artifacts/t8-test.log:22). make sync-dev copies the edited sources into .claude/, which git ignores (.gitignore:127 `.claude/*`); no .claude path is staged. The plan gate command of this task also lists `uv run pytest`, `make lint`, `make sync-dev` and `make verify-sync`; their results are in ./artifacts/t8-test.log and ./artifacts/t8-full-test.log. The three full-suite failures are explained at the end of ./artifacts/t8-test.log (one workspace git-ignore rule, two timing tests that pass alone).
Evidence log (package artifact, cite as ./artifacts/t8-test.log:<line>): /home/coder/workspaces/worktrees/IronClaude/release-frozen-head/.dev/tasks/to-do/TASK-WF-implementIssue12-20261211-192428/artifacts/t8-test.log
Full suite log: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head/.dev/tasks/to-do/TASK-WF-implementIssue12-20261211-192428/artifacts/t8-full-test.log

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
