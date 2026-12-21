70b91f2fb3a2b20e3fa2fe758344c537d11b9898
Review one task for spec compliance.

Task brief: T3 "Add the Wave 6 open check bullet to SKILL.md" (Depends on Task 1). Edit src/superclaude/skills/sc-pr-submit-protocol/SKILL.md: add one new bullet on its own line directly after the line that starts with the Wave 6 L3 only heading (line 338) and before the Wave 6 merge guard bullet or the Wave 6b bullet that follows, titled for example Wave 6 open check (L3 only; runs with the draft guard on or off), whose title and body contain none of merge-guard, merge_guard or merge guard. The bullet states that it runs immediately before push_decision, after the head and parent checks, for the Wave 6 fix push, the Branch B crash re-drive and the Wave 8 CI repair push; it reads the PR state with gh pr view <N> --repo "$REPO" --json state -q .state and the head branch with git ls-remote origin "refs/heads/$HEAD_BRANCH" (git -C "$WT" ls-remote origin "refs/heads/$HEAD_BRANCH" under --worktree), using neither the heads option nor the exit-code option; it requires superclaude.pr_submit.fsm.pr_open_ok(state, HEAD_BRANCH, output) and counts a failed or empty read as False; on False it appends terminal_halted with reason pr_not_open plus pr_state and remote_branch, pushes nothing, writes no push record, and tells the operator that the pull request is not open or its branch is gone, that nothing was pushed and that the cycle fixes are in the named local commit; a zero-edit cycle skips it like the parent check. Add one row for pr_not_open to the Error Handling table (it starts at line 384) without the text gh pr or git push. Add two tests: a whole-line classification key for the new bullet and for every other new line that matches the write-verb pattern in WRITE_VERB_CLASSIFICATION of tests/skills/test_worker_contract.py (verb gh pr, category never-worker, with the standard pr-submit reason used by its neighbours), and static pins for the bullet in tests/pr_submit/test_static_grep.py.
Acceptance criteria:
- T3.AC1: The new bullet is the only line starting with its title, sits after the Wave 6 L3 only line and before the Wave 6b line, contains pr_open_ok(, --json state -q .state, ls-remote origin "refs/heads/$HEAD_BRANCH", pr_not_open, before push_decision, Wave 8, Branch B, zero-edit, git -C "$WT", the local commit marker and --repo "$REPO", and contains none of --heads, --exit-code, merge-guard, merge_guard, merge guard, src/superclaude, git push, git add, git commit, git merge, gh api or the phrase the fixes are still in your working tree
- T3.AC2: The Wave 6 line itself is byte-identical: tests/pr_submit/test_merge_guard_protocol.py (including the tests at lines 849-857 and 652-666) and tests/pr_submit/test_static_grep.py pass, and the new key makes tests/skills/test_worker_contract.py pass with no unclassified or stale key
- T3.AC3: The Error Handling table of SKILL.md has a pr_not_open row naming the three causes (not OPEN, unreadable state, head branch not on origin) and the stop with nothing pushed
- T3.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338
Global constraints: ## Constraints of the plan:
- Edit no sentence that tests pin: the Wave 6 line of src/superclaude/skills/sc-pr-submit-protocol/SKILL.md stays byte-identical (tests/pr_submit/test_merge_guard_protocol.py lines 682-687 and 849-857 and the key at tests/skills/test_worker_contract.py lines 3472-3475); the new SKILL.md text is a new bullet on its own line, and the step 10(a) read of src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md stays unchanged.
- The helper in src/superclaude/pr_submit/fsm.py and every new line of src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md contain no gh or git word (tests/pr_submit/test_static_grep.py lines 136-147); the reads live in protocol prose, the decision in the pure helper.
- Reuse the existing stop code pr_not_open; add no second code. Use neither the deprecated heads option nor the exit-code option of the remote branch read: the exit-code form was measured to report a deleted branch as present when a decoy ref refs/heads/refs/heads/branch exists.
- Every new gh command keeps --repo "$REPO" (tests/pr_submit/test_static_grep.py lines 107-133); a line of SKILL.md that contains merge-guard or merge_guard holds no gh pr or gh api text (tests/pr_submit/test_merge_guard_protocol.py lines 652-666).
- Never push, never merge, and never stage the project mirror folder that make sync-dev fills; no change touches the other readers of ls-remote output (release.sh and promote.sh), which are a follow-up.
- Review the finished change with a reviewer that did not write it (the per-task review of the executor and the post-execution reflect gate); no waiver is recorded.
Start sha: 70b91f2fb3a2b20e3fa2fe758344c537d11b9898
Diff against the start snapshot:
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
index e6fb80b07..ec80abe94 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
@@ -337,4 +337,5 @@ Wave 8b: (L3, guard on) disposition replies + final release + post-ready window
 - **Wave 5:** run the VAL validator (below). **At L2 the ceiling stops here:** after applying the edits in `S3_FIXING` and validating in `S7_VALIDATING`, the FSM HALTs at `S4'_HALT_BEFORE_PUSH` — changes are left in the working tree with NO commit, NO push, NO reply (`S3_FIXING → S7_VALIDATING → S4'_HALT_BEFORE_PUSH`, matching `state-machine.md` §5.2a). Only L3 proceeds to Wave 6.
 - **Wave 6 (L3 only):** load `refs/thread-reply.md`. **Fix commit:** when the cycle applied edits (`applied_edits > 0`) and VAL is green, commit all of them as exactly one commit (one per cycle, never one per finding; VAL has already passed, so a validation retry never adds a second commit), staging only the files those edits changed (`git add -- <paths>`, never `git add -A` or `git add .`, which would sweep in run artifacts and other untracked files) and committing with `git commit --only -- <paths>` so nothing else already in the index is committed, and set `target_sha := git rev-parse HEAD`; every thread replied to in this cycle cites that one SHA. Before staging anything (before the `git add` above), if a path to commit is in `OPERATOR_PENDING`, append `terminal_halted` (reason `fix_commit_failed`), HALT with nothing committed or pushed, and tell the operator: "The fix touched files that had your own uncommitted changes: <paths>. Nothing was committed or pushed. Those files now hold both your changes and the fix: separate them by hand (do not discard the files), then re-run with `--pr <N>`." Otherwise, if the commit fails (for example a pre-commit hook rejects it) or HEAD did not advance, append `terminal_halted` (reason `fix_commit_failed`), HALT with nothing pushed, and tell the operator: "The fix commit failed (<error>). Nothing was pushed; the edits, and any changes a hook made, are in your working tree. Fix the cause, then either commit and push the fix yourself or discard it, and re-run with `--pr <N>`." A halted cycle replies to and resolves no thread. A crash re-drive (Branch B) skips this step and pushes the record's `target_sha`. **Pre-push head guard, before `push_decision`:** re-read `gh pr view <N> --repo "$REPO" --json headRefName,headRefOid,isCrossRepository` and require `pr_head_ok(<local branch>, pre_push_sha, headRefName, headRefOid, isCrossRepository)` and `headRefName == HEAD_BRANCH`. Compare the stored `pre_push_sha`, never local HEAD (local HEAD is the new fix commit). False → append `terminal_halted` (reason `pr_head_mismatch`), HALT with nothing pushed, write no push record, and tell the operator: "PR #<N>'s head moved from <pre_push_sha> to <headRefOid> (or its branch is no longer `<HEAD_BRANCH>`) during the run. Nothing was pushed. Review the new PR commits, make your checkout equal the new PR head, then re-run with `--pr <N>`." When this cycle made a fix commit, the message adds: "This cycle's fixes are in local commit <target_sha>: drop it, or rebase it onto the new head and push it yourself." Next, when the cycle applied edits (a zero-edit cycle has no fix commit; INV-016 predicate 5 blocks its push and still records `push_decision`), read the parents of the commit to push (`git rev-list --parents -n 1 <target_sha>`, dropping the first id) and require `superclaude.pr_submit.fsm.push_parent_ok(<parents>, pre_push_sha)`: a fast-forward push publishes every commit between the PR head and `target_sha`, so the push may carry only this cycle's fix commit. False → append `terminal_halted` (reason `push_range_mismatch`), HALT with nothing pushed and no push record, and tell the operator: "Nothing was pushed. The fix commit <target_sha> sits on top of local commits that are not on PR #<N>: <`git log --oneline <pre_push_sha>..<target_sha>^`>. Publish those commits yourself if you want them on the PR, otherwise drop them; make your checkout equal the PR head, then re-run with `--pr <N>` (the open review threads are fixed again)." Then set `target_branch := HEAD_BRANCH`. The deterministic core DECIDES (evaluates the INV-016 conjunction, records the write-ahead push triad `push_decision` → `push_initiated` (fsynced BEFORE the push) → `push_completed`, keyed on the PRE-push idempotency key `push:<run_id>:<cycle_id>:<pre_push_sha>:<target_branch>`); the SKILL performs the actual `git push origin <target_sha>:<target_branch>` (never an upstream parent remote, never the repo's default/protected branch, never a force push) ONLY when the conjunction holds, then set `pre_push_sha := target_sha`, then reply (citing `applied_edits` status — `applied_edits==0` says "no code change applied", never "resolved") and resolve via `scripts/reply-resolve-thread.sh` (reply FIRST, then resolve; the script finds the thread by its root comment id, so an Augment or a Codex root works the same). In a dedup group, **every verified member's thread** is replied to and resolved, all citing the cycle's one fix SHA; an unverified or Low/Nit member gets no reply here (its disposition reply and resolve come in the Wave 8b final disposition step), and the report lists the group once with "flagged by: augment, codex". **S5a re-trigger (FR-8):** load `refs/review-retrigger.md`; a push does NOT auto-trigger a re-review by either bot — AFTER resolve, and ONLY when this cycle applied edits (`applied_edits > 0`) or is a Tier 2 merge cycle (push kind `merge`; `superclaude.pr_submit.fsm.should_retrigger`), post **one re-trigger comment per present reviewer** BEFORE re-entering the S5 poll: for each reviewer in `pending_retriggers(<run-log events>, cycle_id, <present reviewers>)` (the present reviewers that have no `rereview_requested` for this `cycle_id` yet), run `scripts/retrigger-review.sh --pr <N> --repo "$REPO" --body "<retrigger_phrase(contract, reviewer)>"` (`auggie review` for Augment, `@codex review` for Codex). The core decides whether/when to re-trigger (`do_retrigger` seam, INV-R1: at most once per push cycle, `rereview_request_count <= max_rounds`, counted per cycle, not per comment); the script does the `gh api` issue-comment POST (NFR-6). Right after each reviewer's successful POST, take that reviewer's UTC watermark and append a **`rereview_requested{cycle_id, reviewer, timestamp}`** run-log event with that time (the INV-R1 producer — folded into `rereview_request_count` by distinct `cycle_id` in `rebuild_state`, and consumed by crash recovery's OQ-1 resume decision: a landed-push crash with NO `rereview_requested` for its cycle resumes at `S5a_RETRIGGER_REVIEW` to re-post; one WITH it resumes at `S5_AWAITING_REREVIEW`). **Resume of a re-triggered cycle:** reuse the `cycle_id` of the dangling push record (never a new one); on every resume at `S5a_RETRIGGER_REVIEW` or `S5_AWAITING_REREVIEW`, first call `pending_retriggers` and post the reviewers still missing (a crash between the Augment and the Codex post neither skips Codex nor re-posts Augment), then take each reviewer's watermark from the `timestamp` of its latest `rereview_requested` for the cycle before the S5 poll. The `round_counter` ticks only when the subsequent poll attributes the re-review to our pushed SHA (the relocated INV-001 increment) — a timed-out re-trigger does NOT advance the counter.
+- **Wave 6 open check (L3 only; runs with the draft guard on or off):** it runs immediately before push_decision, after the pre-push head guard and its parent check, for the Wave 6 fix push, the Branch B crash re-drive and the Wave 8 CI repair push; the Tier 1 sync and Tier 2 merge push run the same check at step 10(d) of `refs/conflict-mechanical.md`. Read the PR state with `gh pr view <N> --repo "$REPO" --json state -q .state` and the head branch with `git ls-remote origin "refs/heads/$HEAD_BRANCH"` (`git -C "$WT" ls-remote origin "refs/heads/$HEAD_BRANCH"` under `--worktree`); use neither the heads option nor the exit-code option of that read, because the exit-code form reports a deleted branch as present when a decoy ref `refs/heads/refs/heads/<branch>` exists. Require `superclaude.pr_submit.fsm.pr_open_ok(state, HEAD_BRANCH, output)`, where `output` is the printed text of the branch read; a failed, unparsable or empty read counts as False. False → append `terminal_halted` (reason `pr_not_open`, plus `pr_state` and `remote_branch`, true or false), HALT with nothing pushed, write no `push_decision`, `push_initiated` or `push_completed` record, and tell the operator: "PR #<N> is not open (state <state>) or its branch `<HEAD_BRANCH>` is gone from origin. Nothing was pushed. Check the PR on GitHub, and re-run with `--pr <N>` only if it is open and its branch exists." When this cycle made a fix commit, the message adds: "This cycle's fixes are in local commit <target_sha>: drop it, or rebase it onto the branch you want and publish it yourself." A zero-edit cycle has no fix commit and skips this check, like the parent check.
 - **Wave 6 merge guard (L3 with `--merge-guard draft` only):** load `refs/merge-guard.md` (Pre-push and Checkpoint). Pre-push runs at the pre-push head guard step before `push_decision`: the guard's read must show the PR `OPEN`, otherwise append `terminal_halted` with reason `pr_not_open`, push nothing and report the local commit. After `push_completed` (a sync push included) run the checkpoint, and only then reply, resolve and the S5a re-trigger; nothing in Wave 6 marks the PR ready, so the re-trigger comments go out while the PR is a draft. The cycle id is the one the Wave 3 guard bullet minted; when the PR stays a draft, print the clear command from the ref.
 - **Wave 6b (L1+ decline fallback, FR-9/FR-10):** load `refs/auggie-fallback.md`. When the classifier returns `declined` (an Augment "abnormally large" decline observed at the initial S2 poll OR the S5 re-trigger poll), append a **`decline_detected`** run-log event, then engage the single-shot fallback: gate **strict-once** on the durable `auggie_review_invoked` idempotency record (comment-independent, survives resume — INV-R2; on engage, append an **`auggie_fallback_invoked{pr_number}`** event, the producer folded into that set), clamp the effective budget `effective_max_rounds := min(effective_max_rounds, 1)` (the `clamp_max_rounds` helper, recorded once via the **`max_rounds_clamped{effective_max_rounds}`** event — INV-R3 monotone-min fold), then invoke `> Skill sc:auggie-review-protocol --depth quick --remediation-offer` (a frozen run passes `--no-remediation-offer` instead of `--remediation-offer`) and re-enter Waves 2-6 ONCE under the clamp, with the fallback's findings plus any merged Codex `findings` of the same round (verify-before-remediate still applies — fallback findings are NOT trusted verbatim, FR-9.4). At L1 the fallback review's verified findings are only proposed and no edit is applied. At L2 this can apply and validate local fixes but still halts before push/reply per Wave 5; only L3 performs push, reply, resolve, and re-trigger side effects. NO second invoke, NO second re-trigger (for either reviewer), NO loop-back; `push_count <= max_rounds + 1` for the whole run. This is `sc:pr-submit` invoking its OWN review — do **NOT** "take the App's bait" by treating the App's `augment review` decline comment as our operator re-trigger. (`--depth quick` here targets `/sc:auggie-review` — a review, no `--fix` — so it does NOT conflict with the severity-routing STOP on `--depth quick --fix`.)
@@ -393,4 +394,5 @@ A validation retry does NOT increment `round_counter`.
 | A conflict cycle stops (dirty tree, foreign merge, guard, finish gate, VAL, rejected or failed push) | `terminal_halted` with the reason from `refs/conflict-mechanical.md` (`merge_preflight_dirty`, `sync_*`, `push_rejected`, `push_failed`); nothing pushed unless the message says the push landed; never stash, never discard your files. |
 | Checkout is not the PR head (Wave 0 head binding) or the PR head moved before a push (pre-push head guard) | `terminal_halted`, reason `pr_head_mismatch`; nothing pushed; do NOT close the PR; give the recovery steps from the HALT message. |
+| The PR is not `OPEN`, its state cannot be read, or its head branch is not on origin, before a Wave 6 fix push, a Branch B re-drive, a CI repair push or a sync push (the open check) | `terminal_halted`, reason `pr_not_open`, with `pr_state` and `remote_branch`; nothing pushed and no push record written; the cycle's fixes stay in the named local commit; give the recovery steps from the HALT message. |
 | The commit to push is not exactly one commit on top of the PR head (the pre-push head guard's parent check) | `terminal_halted`, reason `push_range_mismatch`; nothing pushed; do NOT close the PR; list the other local commits and tell the operator to make the checkout equal the PR head, then re-run with `--pr <N>`. |
 | The fix touched a file with the operator's own pending changes, the fix commit fails, or HEAD does not advance (Wave 6 fix commit) | `terminal_halted`, reason `fix_commit_failed`; nothing pushed; do NOT close the PR; edits (and any hook changes) left in the working tree; never tell the operator to discard a file that holds their own changes; give the recovery steps from the HALT message. |
diff --git a/tests/pr_submit/test_static_grep.py b/tests/pr_submit/test_static_grep.py
index b6d157613..022878db1 100644
--- a/tests/pr_submit/test_static_grep.py
+++ b/tests/pr_submit/test_static_grep.py
@@ -1095,2 +1095,80 @@ def test_the_worktree_flag_still_tells_a_person_to_type_it_again_with_resume():
         _skill_line("| `--worktree <path>` |")
     )
+
+
+# --- Open check before every remediation push (issue 1153)
+
+
+def test_wave6_open_check_bullet_sits_right_after_the_wave6_line():
+    lines = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8").splitlines()
+    starts = [i for i, ln in enumerate(lines) if ln.startswith("- **Wave 6 open check")]
+    assert len(starts) == 1
+    wave6 = next(
+        i for i, ln in enumerate(lines) if ln.startswith("- **Wave 6 (L3 only)")
+    )
+    wave6b = next(i for i, ln in enumerate(lines) if ln.startswith("- **Wave 6b"))
+    assert starts[0] == wave6 + 1 < wave6b
+    assert lines[wave6 + 2].startswith("- **Wave 6 merge guard")
+
+
+def test_wave6_open_check_bullet_names_the_reads_the_helper_and_the_stop():
+    bullet = _skill_line("- **Wave 6 open check")
+    for token in (
+        "pr_open_ok(",
+        '--repo "$REPO" --json state -q .state',
+        'ls-remote origin "refs/heads/$HEAD_BRANCH"',
+        'git -C "$WT" ls-remote origin "refs/heads/$HEAD_BRANCH"',
+        "`pr_not_open`",
+        "`pr_state`",
+        "`remote_branch`",
+        "before push_decision",
+        "Wave 6 fix push",
+        "Branch B",
+        "Wave 8 CI repair push",
+        "step 10(d) of `refs/conflict-mechanical.md`",
+        "zero-edit",
+        "local commit <target_sha>",
+        "no `push_decision`, `push_initiated` or `push_completed` record",
+    ):
+        assert token in bullet, token
+
+
+def test_wave6_open_check_bullet_uses_no_banned_text():
+    bullet = _skill_line("- **Wave 6 open check")
+    for banned in (
+        "--heads",
+        "--exit-code",
+        "merge-guard",
+        "merge_guard",
+        "merge guard",
+        "src/superclaude",
+        "git push",
+        "git add",
+        "git commit",
+        "git merge",
+        "gh api",
+        "the fixes are still in your working tree",
+    ):
+        assert banned not in bullet, banned
+    # every gh command of the bullet keeps the repo pin
+    for cmd in re.findall(r"`(gh [^`]*)`", bullet):
+        assert _repo_scoped(cmd), cmd
+
+
+def test_error_handling_has_a_pr_not_open_row_with_the_three_causes():
+    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
+    table = skill.split("## Error Handling", 1)[1]
+    row = next(
+        ln
+        for ln in table.splitlines()
+        if ln.startswith("|") and "reason `pr_not_open`" in ln
+    )
+    for token in (
+        "not `OPEN`",
+        "state cannot be read",
+        "head branch is not on origin",
+        "nothing pushed",
+        "no push record written",
+    ):
+        assert token in row, token
+    assert "gh pr" not in row and "git push" not in row
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 535500b6a..5447a5590 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -3478,4 +3478,12 @@ WRITE_VERB_CLASSIFICATION = {
         "/sc:pr-submit is on the never-as-worker list (decision D3); its PR, poll and reply calls never run in a worker",
     ),
+    (
+        "src/superclaude/skills/sc-pr-submit-protocol/SKILL.md",
+        "gh pr",
+        '- **Wave 6 open check (L3 only; runs with the draft guard on or off):** it runs immediately before push_decision, after the pre-push head guard and its parent check, for the Wave 6 fix push, the Branch B crash re-drive and the Wave 8 CI repair push; the Tier 1 sync and Tier 2 merge push run the same check at step 10(d) of `refs/conflict-mechanical.md`. Read the PR state with `gh pr view <N> --repo "$REPO" --json state -q .state` and the head branch with `git ls-remote origin "refs/heads/$HEAD_BRANCH"` (`git -C "$WT" ls-remote origin "refs/heads/$HEAD_BRANCH"` under `--worktree`); use neither the heads option nor the exit-code option of that read, because the exit-code form reports a deleted branch as present when a decoy ref `refs/heads/refs/heads/<branch>` exists. Require `superclaude.pr_submit.fsm.pr_open_ok(state, HEAD_BRANCH, output)`, where `output` is the printed text of the branch read; a failed, unparsable or empty read counts as False. False → append `terminal_halted` (reason `pr_not_open`, plus `pr_state` and `remote_branch`, true or false), HALT with nothing pushed, write no `push_decision`, `push_initiated` or `push_completed` record, and tell the operator: "PR #<N> is not open (state <state>) or its branch `<HEAD_BRANCH>` is gone from origin. Nothing was pushed. Check the PR on GitHub, and re-run with `--pr <N>` only if it is open and its branch exists." When this cycle made a fix commit, the message adds: "This cycle\'s fixes are in local commit <target_sha>: drop it, or rebase it onto the branch you want and publish it yourself." A zero-edit cycle has no fix commit and skips this check, like the parent check.',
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
