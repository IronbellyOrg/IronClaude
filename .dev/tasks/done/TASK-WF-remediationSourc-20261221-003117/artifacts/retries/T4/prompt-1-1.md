bdc8bad0da67539d19cd517790f2ff079f19f91c
Review one task for spec compliance.

Task brief: T4 "Add step 10(d) to the conflict publication reference" (Depends on Task 1, Task 2). Edit src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md: add the step 10(d) Open check after step 10(c) (which ends at line 177) and before the paragraph that starts Every step 10 failure (line 179), with the same two reads in a fenced block (gh pr view <N> --repo "$REPO" --json state -q .state and git ls-remote origin "refs/heads/<HEAD_BRANCH>"; the fence holds exactly these two plain command lines, no comment and no mention of push), the helper pr_open_ok, the failure code pr_not_open preceded by the sync_concluded halted record that line 284 requires, and the local merge commit named, and a statement that a Branch B re-drive of kind merge, sync or ci runs this open check before its push; add a pr_not_open row to the halt reason table next to sync_base_moved (line 304); change the wording three deltas head, parent, base ancestry at line 156 to name four deltas: head, parent, base ancestry and, as the fourth, the open check. Leave step 10(a) and its sync_head_mismatch code unchanged. Add a whole-line classification key for the new state read line and for every other new line that matches the write-verb pattern to WRITE_VERB_CLASSIFICATION in tests/skills/test_worker_contract.py (verb gh pr, category never-worker), and create tests/pr_submit/test_pr_open_check.py holding the static pins for step 10(d).
Acceptance criteria:
- T4.AC1: Step 10(d) lies between the --is-ancestor read of step 10(c) and the sentence The deterministic core DECIDES, so the order pinned at tests/pr_submit/test_conflict_sync_protocol.py lines 165-170 still holds, and its fenced block holds exactly the two reads, gh pr view and git ls-remote, as plain command lines while the file contains none of git config, git worktree, git rebase or git stash (lines 629-645 of that test file)
- T4.AC2: The reason table has a pr_not_open row that says it is raised at step 10(d) with the same code as the Wave 6 check and is not renamed with a sync prefix, and the wording at line 156 names four deltas
- T4.AC3: The existing key for the step 10(a) read at tests/skills/test_worker_contract.py lines 3536-3543 stays valid, the new key is present, and tests/skills/test_worker_contract.py, tests/pr_submit/test_conflict_sync_protocol.py, tests/pr_submit/test_conflict_e2e.py and tests/pr_submit/test_pr_open_check.py pass
- T4.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:156
Global constraints: ## Constraints of the plan:
- Edit no sentence that tests pin: the Wave 6 line of src/superclaude/skills/sc-pr-submit-protocol/SKILL.md stays byte-identical (tests/pr_submit/test_merge_guard_protocol.py lines 682-687 and 849-857 and the key at tests/skills/test_worker_contract.py lines 3472-3475); the new SKILL.md text is a new bullet on its own line, and the step 10(a) read of src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md stays unchanged.
- The helper in src/superclaude/pr_submit/fsm.py and every new line of src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md contain no gh or git word (tests/pr_submit/test_static_grep.py lines 136-147); the reads live in protocol prose, the decision in the pure helper.
- Reuse the existing stop code pr_not_open; add no second code. Use neither the deprecated heads option nor the exit-code option of the remote branch read: the exit-code form was measured to report a deleted branch as present when a decoy ref refs/heads/refs/heads/branch exists.
- Every new gh command keeps --repo "$REPO" (tests/pr_submit/test_static_grep.py lines 107-133); a line of SKILL.md that contains merge-guard or merge_guard holds no gh pr or gh api text (tests/pr_submit/test_merge_guard_protocol.py lines 652-666).
- Never push, never merge, and never stage the project mirror folder that make sync-dev fills; no change touches the other readers of ls-remote output (release.sh and promote.sh), which are a follow-up.
- Review the finished change with a reviewer that did not write it (the per-task review of the executor and the post-execution reflect gate); no waiver is recorded.
Start sha: bdc8bad0da67539d19cd517790f2ff079f19f91c
Diff against the start snapshot:
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md
index 5e33fdc37..3fb2818d3 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md
@@ -154,5 +154,5 @@ The impact advisory of VG-1 is not invoked for conflict cycles.
 ## 7. Publish
 
-Steps 10 to 12. This is the Wave 6 pre-push head guard with three deltas, in this order: head, parent, base ancestry (X-009).
+Steps 10 to 12. This is the Wave 6 pre-push head guard with four deltas, in this order: head, parent, base ancestry and, as the fourth, the open check (X-009).
 
 **Step 10(a). Head re-read.** The head re-read compares the stored `pre_push_sha`, never the local HEAD (which is now the merge commit):
@@ -177,4 +177,13 @@ git merge-base --is-ancestor <base_sha> origin/<base>
 ```
 
+**Step 10(d). Open check.** The sync push needs the same open check as the Wave 6 fix push (the Wave 6 open check of `SKILL.md`): the PR must still be open and its head branch must still be on origin.
+
+```bash
+gh pr view <N> --repo "$REPO" --json state -q .state
+git ls-remote origin "refs/heads/<HEAD_BRANCH>"
+```
+
+Require `superclaude.pr_submit.fsm.pr_open_ok(state, HEAD_BRANCH, <the printed output of the second read>)`; a failed, unparsable or empty read counts as False. Failure: `pr_not_open`, the same code as the Wave 6 check and never renamed with a `sync_` prefix. Append `sync_concluded{halted, reason: pr_not_open}` first, then `terminal_halted{reason: pr_not_open, pr_state, remote_branch}`, and name the local merge commit. A Branch B re-drive of kind `merge`, `sync` or `ci` (section 10) runs this open check before its push too.
+
 Every step 10 failure: nothing pushed, no push record, and the local merge commit is named so the operator can push or drop it. Before the first conflict push of the run, read the repository's merge settings once and print one advisory line (for example: merge commits are not allowed, so a squash or rebase merge of this PR flattens the merge commit); never halt on it (OQ-32):
 
@@ -303,4 +312,5 @@ The `merge_preflight_dirty` message: "Your checkout has uncommitted changes to t
 | `sync_range_mismatch` | step 10(b); `FINISH_FAIL parents_mismatch` | The commit's parents are not exactly the PR head and the recorded base tip. |
 | `sync_base_moved` | step 10(c) | The recorded base tip is no longer on `origin/<base>` (the base was rewritten). |
+| `pr_not_open` | step 10(d); the Wave 6 open check of `SKILL.md` (the same code, not renamed with a `sync_` prefix) | PR #N is not open (state <state>), its state could not be read, or its head branch is gone from origin. Nothing was pushed; the local merge commit is named so the operator can publish or drop it. |
 | `sync_tier3` | steps 5 to 6 (Tier 2 escalation: semantic, intent not statable, validator disagreement, evidence failure, unreadable file); step 5 lock trust gate (Tier 1 or Tier 2: the merged `pyproject.toml` names code `uv lock` would run) | The Tier 3 template plus the reason (for the lock trust gate, each finding); the merge was aborted; `resolution.md` kept (Tier 2). |
 | `sync_validation_failed` | step 7 | The red gate; a red base can cause this (the section 6 command shows the checks of `origin/<base>`); the merge was aborted. |
diff --git a/tests/pr_submit/test_pr_open_check.py b/tests/pr_submit/test_pr_open_check.py
new file mode 100644
index 000000000..474ba7e30
--- /dev/null
+++ b/tests/pr_submit/test_pr_open_check.py
@@ -0,0 +1,115 @@
+"""Open check before every remediation push (issue 1153).
+
+Static pins for step 10(d) of the conflict publication reference, and (below them) the
+replay of the written protocol against a real local origin.
+"""
+
+from __future__ import annotations
+
+import re
+from pathlib import Path
+
+from tests.pr_submit.test_static_grep import _repo_scoped
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-pr-submit-protocol"
+MECHANICAL_REF = SKILL_DIR / "refs" / "conflict-mechanical.md"
+
+STEP_10D = "**Step 10(d). Open check.**"
+STEP_10D_END = "Every step 10 failure:"
+READ_STATE = 'gh pr view <N> --repo "$REPO" --json state -q .state'
+READ_BRANCH = 'git ls-remote origin "refs/heads/<HEAD_BRANCH>"'
+
+
+def _ref() -> str:
+    return MECHANICAL_REF.read_text(encoding="utf-8")
+
+
+def _step_10d() -> str:
+    text = _ref()
+    assert text.count(STEP_10D) == 1
+    start = text.index(STEP_10D)
+    return text[start : text.index(STEP_10D_END, start)]
+
+
+def _fenced_lines(section: str) -> list[str]:
+    lines, inside = [], False
+    for line in section.splitlines():
+        if line.startswith("```"):
+            inside = not inside
+        elif inside:
+            lines.append(line)
+    return lines
+
+
+def test_step_10d_sits_between_the_ancestry_read_and_the_core_decision():
+    text = _ref()
+    positions = [
+        text.index("--is-ancestor"),
+        text.index(STEP_10D),
+        text.index(STEP_10D_END),
+        text.index("The deterministic core DECIDES"),
+    ]
+    assert positions == sorted(positions)
+
+
+def test_step_10d_fence_holds_exactly_the_two_plain_reads():
+    section = _step_10d()
+    assert _fenced_lines(section) == [READ_STATE, READ_BRANCH]
+    assert _repo_scoped(READ_STATE)
+    # neither the heads option nor the exit-code option of the branch read
+    assert "--heads" not in section and "--exit-code" not in section
+
+
+def test_step_10d_names_the_helper_the_code_and_the_halted_record_order():
+    section = " ".join(_step_10d().split())
+    assert "superclaude.pr_submit.fsm.pr_open_ok(state, HEAD_BRANCH," in section
+    assert "a failed, unparsable or empty read counts as False" in section
+    assert "Failure: `pr_not_open`" in section
+    assert "never renamed with a `sync_` prefix" in section
+    first = section.index("`sync_concluded{halted, reason: pr_not_open}`")
+    second = section.index(
+        "`terminal_halted{reason: pr_not_open, pr_state, remote_branch}`"
+    )
+    assert first < second
+    assert "name the local merge commit" in section
+    assert "does not push" not in section
+
+
+def test_step_10d_says_a_redrive_of_kind_merge_sync_or_ci_runs_the_check():
+    section = " ".join(_step_10d().split())
+    assert (
+        "A Branch B re-drive of kind `merge`, `sync` or `ci` (section 10) runs this "
+        "open check before its push too."
+    ) in section
+
+
+def test_the_guard_wording_names_four_deltas_with_the_open_check_fourth():
+    text = " ".join(_ref().split())
+    assert (
+        "with four deltas, in this order: head, parent, base ancestry and, as the "
+        "fourth, the open check (X-009)."
+    ) in text
+    assert "three deltas" not in text
+
+
+def test_the_reason_table_has_a_pr_not_open_row_next_to_sync_base_moved():
+    rows = [ln for ln in _ref().splitlines() if re.match(r"\| `[a-z_0-9]+`[ ,]", ln)]
+    names = [re.match(r"\| `([a-z_0-9]+)`", ln).group(1) for ln in rows]
+    assert names.count("pr_not_open") == 1
+    assert names.index("pr_not_open") == names.index("sync_base_moved") + 1
+    row = rows[names.index("pr_not_open")]
+    assert "step 10(d)" in row
+    assert "the Wave 6 open check of `SKILL.md`" in row
+    assert "not renamed with a `sync_` prefix" in row
+
+
+def test_step_10a_is_unchanged_and_the_file_adds_no_forbidden_git_use():
+    text = _ref()
+    assert "Failure: `sync_head_mismatch`." in text
+    a_start = text.index("**Step 10(a). Head re-read.**")
+    assert "pr_not_open" not in text[a_start : text.index("**Step 10(b).", a_start)]
+    # the same words the prohibited-operation scan of test_conflict_sync_protocol.py uses
+    for forbidden in (r"\bgit\s+config\b", r"\bgit\s+worktree\b", r"\bgit\s+rebase\b"):
+        assert not re.search(forbidden, text), forbidden
+    assert not re.search(r"\bgit\s+stash\b", text)
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 5447a5590..f54dbf233 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -3486,4 +3486,12 @@ WRITE_VERB_CLASSIFICATION = {
         "/sc:pr-submit is on the never-as-worker list (decision D3); its PR, poll and reply calls never run in a worker",
     ),
+    (
+        "src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md",
+        "gh pr",
+        'gh pr view <N> --repo "$REPO" --json state -q .state',
+    ): (
+        "never-worker",
+        "/sc:pr-submit is on the never-as-worker list (decision D3); its PR, poll and reply calls never run in a worker",
+    ),
     (
         "src/superclaude/skills/sc-pr-submit-protocol/refs/ci-poll.md",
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
