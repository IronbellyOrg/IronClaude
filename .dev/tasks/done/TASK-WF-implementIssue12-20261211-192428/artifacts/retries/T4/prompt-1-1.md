d1db65e417359f826c4e127cfd20334a09928e2f
Review one task for spec compliance.

Task brief: 
## Task 4: Document the flag in the pr-submit skill and add the Wave 0 clamp bullet

Depends on: Task 1

Covers D19.6 row for `SKILL.md` and PS-1 and PS-1b. In `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` make four additions and no rewording of existing text. Add a Required Input table row after the `--merge-guard` row (line 241) for `--frozen-head` (no value, off by default; caps the effective monitor at 1 and the conflict tier at 0; never edits, commits, pushes, replies, resolves, re-triggers or toggles draft state). Add exactly one new Wave 0 bullet after the existing Wave 0 merge-guard hook bullet (line 302) and before the Wave 1 bullet (line 303), beginning `- **Wave 0 frozen head`, saying that the clamp applies before any wave, that the Wave 0 plan gate is skipped when frozen because promotion commits were gated when they entered development (PS-1b, separable), that the end report says the head is frozen and fixes belong elsewhere, and that a large-pull-request fallback review may still post one review comment without changing the head. Add an Output Contract note under the table (after line 277) that a frozen run reports `status` and `run_log_path`, finds findings in the run log events `finding_verified` and `route_decision`, and never offers "fix these? y/n". Add one Will Not Do line (after line 349) that nothing is edited or pushed when `--frozen-head` is set. Add `test_frozen_head_wave0_bullet_says_the_plan_gate_is_skipped` to `tests/pr_submit/test_static_grep.py`, modelled on `test_wave0_plan_gate_bullet_is_in_the_skill_and_says_what_it_is` in `tests/pr_submit/test_pre_pr_checks.py` (line 271): find the line starting `- **Wave 0 frozen head`, assert it says the clamp applies before any wave and that the plan gate is skipped, and assert it sits after the Wave 0 merge-guard bullet and before the Wave 1 bullet.

Acceptance criteria:
- T4.AC1: The new Wave 0 bullet exists once, between the Wave 0 merge-guard hook bullet and the Wave 1 bullet; the Wave 0, Wave 4, Wave 6 and Wave 6b bullets and the Wave 0 plan gate bullet are byte-identical to before (`git diff` on SKILL.md shows only added lines).
- T4.AC2: `uv run pytest tests/pr_submit/test_static_grep.py -k test_frozen_head_wave0_bullet_says_the_plan_gate_is_skipped` passes, and fails when the bullet is deleted. If the owner drops PS-1b, this test and the plan-gate sentence are revised together, never only one of them.
- T4.AC3: `uv run pytest tests/pr_submit/test_pre_pr_checks.py tests/pr_submit/test_merge_guard_protocol.py` still passes, including `test_wave0_plan_gate_bullet_is_in_the_skill_and_says_what_it_is`, `test_the_wave0_bullet_is_flat_early_and_ungated` and the head-guard tests.
Global constraints: 
## Constraints

- Scope is design section 19 (D19.1 to D19.6, with separable item PS-1b) and nothing else. Sources, in the order they were read: the closed design `.dev/designs/20261210-release-testing/design.md` section 19, section 12 items PS-1 and PS-1b, section 15 rows 26 and 27 (what was cut) and `summary.md` section 4, all in the release-testing-skill worktree; the brainstorm `.dev/brainstorms/20261210-release-testing/merged-requirements.md`; the pr-submit research `.dev/designs/20261210-release-testing/research/pr-submit.md` section 8 candidate A; the issue 1276 body, whose acceptance criteria name the 10 tests. Line numbers in the research are from 10 Dec and have moved; this plan uses the lines read in this checkout on 11 Dec.
- Do not re-add cut items: no hook that blocks a push, no replies or resolves on a frozen pull request, no rule keyed on a branch name, no new state or event that records a finding and opens a fix pull request. The clamp is a protocol rule the model follows, not a mechanical block.
- Do not reword the existing Wave 4, Wave 6 or Wave 6b bullets of the pr-submit skill, the existing Wave 0 plan gate bullet or the Wave 0 merge-guard bullet: tests pin them. New text goes in new bullets, rows and lines.
- `src/superclaude/pr_submit/fsm.py` is the reference model that tests call; the model-run waves live in the skill prose. `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` must stay free of shell and version-control tokens (`test_tn50_core_pure_no_gh_git_tokens` stays green unchanged).
- No edit to `CLAUDE.md`, `docs/developer-guide/release-procedure.md` or any release-testing file. No run-log event, state or persisted field is added, so nothing records the flag for a resumed run.
- Edit only under `src/superclaude/`, `docs/user-guide/` and `tests/pr_submit/`. `.claude/` copies come from `make sync-dev` only and are never staged.
- The pull request is opened later by `/sc:pr-submit --monitor 3` (not frozen), targeting integration and naming issue 1276 in the body; no gate or validator file is touched, so no Generator-Constraint section is expected.
Start sha: d1db65e417359f826c4e127cfd20334a09928e2f
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
index 9e0330b8d..400057b5c 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
@@ -239,6 +239,7 @@ Existing grounding rejects a null current line; it cannot authorize an automatic
 | `--resume <abs-run-log-path>` | No | Reconstruct state from JSONL (§12). |
 | `--conflict-max-tier {0,1,2}` | No (default 0) | Highest merge-conflict tier the skill may act on: 0 (default) detect and report only, 1 also regenerate a conflicted root `uv.lock` (Tier 1, opt-in because `uv lock` can run the PR's build code), 2 also resolve text conflicts by stated intent (Tier 2, off by default). Tier 3 never resolves. |
 | `--merge-guard {draft,off}` | No (default `draft`) | At L3, hold the PR as a draft while a fix cycle runs and mark it ready again once the fix push is confirmed (`draft`); `off` leaves the PR untouched and prints "Remediation is unprotected: --merge-guard off." once. No effect below L3. |
+| `--frozen-head` | No (default off, takes no value) | The PR head must not change. It applies before Wave 0: the requested `--monitor` is capped at 1 and `--conflict-max-tier` is forced to 0, and the Wave 0 plan gate is skipped (see the Wave 0 frozen head bullet). The run never edits, commits, pushes, replies, resolves, re-triggers a reviewer or toggles draft state, and its end report says the head is frozen. Type it again with `--resume`: nothing in the run log records it. `--monitor 0` stays 0 (its create path is unchanged). |
 
 **STOP** if `--monitor >= 1` and the PR cannot be confirmed on the resolved target repo (origin's
 `owner/repo`, parsed from `git remote get-url origin`): a wrong origin, or a returned URL whose `owner/repo` ≠ the resolved target → HALT,
@@ -276,6 +277,8 @@ monitor that could only ever report `polling`. `--monitor 0` skips this prefligh
 
 The `status` enum is unchanged: `terminal_augment_no_response` means no configured reviewer (Augment, Codex) responded. When CI wait follows Augment `HALT_MAX_ROUNDS` or `TERMINAL_AUGMENT_NO_RESPONSE`, preserve that Augment status and report CI's observed outcome (including timeout or human-gate) alongside it in the summary. CI clean is not an Augment clean re-review.
 
+A `--frozen-head` run reports `status` and `run_log_path` like any other run. With verified findings it ends `proposed`, and the report says the head is frozen and the fixes belong elsewhere, never "fix these? y/n". `push_count`, `reply_count` and `applied_edits` are 0. The findings are read from the run log events `finding_verified` and `route_decision` at `run_log_path`, not from this block.
+
 ## Wave / Phase Structure (refs are LAZY-loaded per wave, never pre-loaded)
 
 ```text
@@ -300,6 +303,7 @@ Wave 8a: (L1+) act on a conflict before the CI wait ← loads refs/conflict-mech
 - **Wave 0 head binding (L1+ only; L0 skips it):** after `gh pr create`, or on `--pr <N>` attach, read the PR head with `gh pr view <N> --repo "$REPO" --json headRefName,headRefOid,isCrossRepository` (a failed or unparsable read → HALT) and the checkout with `git branch --show-current` and `git rev-parse HEAD`. Require `superclaude.pr_submit.fsm.pr_head_ok(local_branch, local_sha, headRefName, headRefOid, isCrossRepository, allow_cross_repo=(ordinal < 3))`; a head on a fork is allowed only below L3, where nothing is pushed. False → HALT before Wave 1 with status `terminal_halted`, reason `pr_head_mismatch` (appended to the run-log when one exists), and tell the operator: "PR #<N>'s head `<headRefName>`@<headRefOid> does not match your checkout `<local_branch>`@<local_sha>. Do not close the PR. Check out `<headRefName>` and make it equal the PR head (push if you are ahead; `git pull --ff-only` if you are behind; this skill never rewrites a published branch), then re-run with `--pr <N>`." True → bind `HEAD_BRANCH := headRefName` and `pre_push_sha := headRefOid` for the whole run; every push targets `HEAD_BRANCH`, never the checkout's branch name. `--resume` repeats this binding against the live PR: when crash recovery finds a dangling `push_initiated`, check only the branch (`pr_branch_ok(local_branch, headRefName, isCrossRepository, allow_cross_repo=(ordinal < 3))` and `pr_branch_ok(<the record's target_branch>, headRefName, False)`), leave the SHA to `resolve_crash_window` (local HEAD may already be the fix commit), and set `pre_push_sha` from that record: its `target_sha` when the push landed (Branch A), its `pre_push_sha` when the push is re-driven (Branch B: skip the Wave 6 fix commit, set `target_sha` from the record, and the re-driven push first runs the Wave 6 pre-push head guard with the record's `pre_push_sha`; after Branch A, the guard's parent check stops the next push if local commits were made since the landed push); otherwise require the full `pr_head_ok` and set `pre_push_sha := headRefOid`.
 - **Wave 0 conflict check (L1+ only; L0 skips it):** after the head binding, read `gh pr view <N> --repo "$REPO" --json baseRefName,mergeable,mergeStateStatus` (re-read an `UNKNOWN` up to 3 times, 10 s apart) and normalise it with `superclaude.pr_submit.conflicts.mergeability_hint`. Only `conflicting` or a persistent `unknown` loads `refs/conflict-mechanical.md` and runs `scripts/probe-merge.sh`; follow that ref to classify, print the plan before any edit, and route with `conflict_action(hook="wave0")` (Tier 3 at L3 halts here: `terminal_halted`, reason `conflict_tier3`, nothing touched). Any other hint is Tier 0: report "<N> commits behind, no conflicts" (or the `BLOCKED` reason) and continue; no ref is loaded.
 - **Wave 0 merge-guard hook (every ordinal, both modes):** on `--resume`, or when the run log already holds guard events (`draft_guard_requested` or `draft_guard_settled`), load `refs/merge-guard.md` (Exit report and Resume) before Wave 1 and before any edit, release or re-trigger, and follow its Resume rows with the held cycle's `target_sha`, so a PR left held by an earlier run is reported or released first. At L3 with `--merge-guard off`, print "Remediation is unprotected: --merge-guard off." once and make no draft-state call.
+- **Wave 0 frozen head (`--frozen-head`; the clamp applies before any wave, so apply it before the Wave 0 bullets above run):** when the flag is set, cap the requested ordinal at 1 and force `--conflict-max-tier` to 0 first (level 0 stays 0), and use those clamped values for every ordinal and conflict-tier test in this skill and its refs. The plan gate bullet above is skipped, because the commits of a promotion were gated when they entered the development branch (item PS-1b of the design, separable); without this skip a refusal would stop the run with `plan_gate_refused` for a person to decide. The run still arms, polls both reviewers, classifies, verifies, diagnoses with `/sc:troubleshoot`, waits for CI and reports, and makes no edit, commit, push, reply, resolve, re-trigger, draft change or conflict merge. Its end report says the head is frozen and the fixes belong in a separate pull request or a new commit on the source branch; it replaces the level-1 "fix these? y/n" offer of Wave 4, and the findings stay in the run log (`finding_verified`, `route_decision`). When Augment declines a very large pull request, the Wave 6b fallback review may still run at the clamped level and post one review comment, without the remediation offer; the head does not change. Type `--frozen-head` again with `--resume`.
 - **Wave 1 (L1+):** load the contract via `superclaude.pr_submit.DetectionContract.for_arming()` — prefers an optional operator-local override (gitignored `.dev/pr-monitor/detection-contract.locked.md`) and falls back to the SHIPPED `refs/detection-contract.md` (baked `augmentcode[bot]` / `augmentcode` defaults). A missing or unlocked override is not a halt; the contract also carries the Codex identities (`codex_bot_login`, `codex_app_slug`) and `codex_retrigger_phrase`, and Codex is disabled only when both Codex identities are blank (it stays on while either remains). Initialize the output-dir + run-log + baseline, then enter the **attended poll loop** (above) with `scripts/poll-augment-review.sh` (interval ≥30s, timeout default 600s; the one snapshot serves both reviewers); each JSON line passes the snapshot gate before any FSM outcome; incomplete evidence keeps polling. Record `reviewer_absent{reviewer}` for a reviewer the merge settles as absent, and `reviewer_incomplete{reviewer, phase: "initial"}` for a present reviewer that did not complete by `--timeout` while the other's result was used. Every event that concerns one reviewer carries a `reviewer` field (`"augment"` or `"codex"`; a missing field means `augment`): `poll_result` (with the per-reviewer wait outcomes), `review_detected`, `findings_normalized`, `finding_verified`, `finding_unverified`, `route_decision`, `reply_posted`, `thread_resolved`, `rereview_requested`. On `--resume`, read `rebuild_state()["absent_reviewers"]` and keep those reviewers absent. Arm exactly once at L1+ (T-109); never at L0 (T-110). `--monitor 0` remains no-monitor. **C-initial (L3, Tier 2, only when Wave 0 planned it under `--conflict-max-tier 2`):** after arming and before the first review poll, load `refs/conflict-intent.md` and run the Tier 2 merge cycle of `refs/conflict-mechanical.md` through `transition(S2_CLASSIFY, "conflicting")`; its S5 wait is the run's first review wait.
 - **Wave 2:** load `refs/severity-routing.md`; use only the snapshot gate's `actionable_finding_comments` → `finding_from_comment` → `remap_severity(finding)` → `route(finding)` results from `superclaude.pr_submit` (Augment's and, for Codex, `codex_finding_comments` → the same three calls; a Codex P0/P1/P2/P3 badge is its severity hint, a missing or malformed badge is the Medium fail-safe), then map the remapped tier to its troubleshoot route (Medium → `--fix`; High/Critical → `--depth deep --fix`; Low/Nit → report-only). NEVER emit `--depth quick --fix`. Group the merged findings with `dedup_groups(findings)` (same path and line, `original_line` when the line is null): a **dedup group routes at its members' highest remapped tier**; every member keeps its own finding, verdict and thread.
 - **Wave 3:** load `refs/finding-verify.md`; spawn the `evidence-validator` agent (read-only) to confirm each finding's cited file:line exists and the defect reproduces (one verdict per finding, Augment and Codex in one batch). `unverified` → REPORT_ONLY, consuming NO round. A dedup group is dispatched only when at least one member is verified. Context only, once per cycle before verification: invoke `> Skill sc:impact-protocol` with `--diff origin/<baseRefName> --depth 1 --output-dir <output-dir>/impact/wave3 --caller sc-pr-submit-protocol` and read only `status`, `degraded`, `dependents[].caller`, `dependents[].file` and `unmapped_files` from its `return-contract.yaml`; the dependent names and files are background for the verifier, never a reason to verify, drop or re-tier a finding. Copy its `degraded` tokens into the run-log; `status: blocked|failed` counts as `graph:absent`.
@@ -345,6 +349,7 @@ A validation retry does NOT increment `round_counter`.
 - Require a local lock file or R1 probe before arming.
 - Emit `--depth quick --fix` to troubleshoot (a STOP conflict).
 - Apply any edit at L1, or push/reply at L2.
+- With `--frozen-head`, at any `--monitor` value: edit, commit, push, reply, resolve, re-trigger a reviewer, toggle draft state or merge the base into the PR head.
 - `git add` any `.claude/` path except `.claude/settings.json`.
 - Rebase a published PR head (at L1+ the create path no longer rebases), stash, take one side for a whole tree, commit a merge without `scripts/finish-merge.sh`, or push a merge commit whose parents are not exactly the PR head and the recorded base tip (`merge_parent_ok`).
 - Run `uv lock` for any `uv.lock` regeneration when the merged `pyproject.toml` declares one of the fields `lock_trust_findings` checks (`refs/conflict-mechanical.md` step 5: it halts `sync_tier3` instead), or run plain `uv run` between a conflict cycle's merge (step 4) and that gate's pass: it syncs the merged project. Evaluate the core in that window with the installed package's interpreter or, in a development checkout, `uv run --no-sync python`. Trust limit: conflict resolution and VAL still run the project's build and test code, so use conflict resolution only on PRs from collaborators you trust with your credentials.
diff --git a/tests/pr_submit/test_static_grep.py b/tests/pr_submit/test_static_grep.py
index a9d21ed50..8b59c51d4 100644
--- a/tests/pr_submit/test_static_grep.py
+++ b/tests/pr_submit/test_static_grep.py
@@ -895,3 +895,33 @@ def test_s5a_retrigger_widened_for_merge_cycles_only():
     )
     machine = _prose(SKILL_DIR / "refs" / "state-machine.md")
     assert "The parent check applies only when the cycle applied edits" in machine
+
+
+def test_frozen_head_wave0_bullet_says_the_plan_gate_is_skipped():
+    """Issue 1276 (item PS-1b): the new Wave 0 bullet says the clamp applies before any
+    wave and that the plan gate is skipped when the head is frozen."""
+    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
+    bullets = [
+        ln for ln in skill.splitlines() if ln.startswith("- **Wave 0 frozen head")
+    ]
+    assert len(bullets) == 1
+    bullet = bullets[0]
+    assert "`--frozen-head`" in bullet
+    assert "the clamp applies before any wave" in bullet
+    assert (
+        "cap the requested ordinal at 1 and force `--conflict-max-tier` to 0" in bullet
+    )
+    assert "The plan gate bullet above is skipped" in bullet
+    assert "`plan_gate_refused`" in bullet
+    # the end report replaces the level-1 offer, and the head never changes
+    assert 'replaces the level-1 "fix these? y/n" offer' in bullet
+    assert "the head does not change" in bullet
+    # it sits after the Wave 0 plan gate and merge-guard bullets and before Wave 1
+    assert skill.index("- **Wave 0 plan gate") < skill.index(bullet)
+    assert skill.index("- **Wave 0 merge-guard hook") < skill.index(bullet)
+    assert skill.index(bullet) < skill.index("- **Wave 1 (L1+):**")
+    # the pinned plan gate bullet is unchanged by the new bullet
+    gate = next(
+        ln for ln in skill.splitlines() if ln.startswith("- **Wave 0 plan gate")
+    )
+    assert "a convergence point, not a deterministic layer" in gate

Codegraph context
index_state: fresh (graph:unresolved: dependents below come from Grep and Read)
checked_at: 2026-12-11T20:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
projectPath: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: tests that read SKILL.md text and pin Wave 0, Wave 4, Wave 6 and Wave 8 bullets are tests/pr_submit/test_pre_pr_checks.py:271 (plan gate bullet and its order), tests/pr_submit/test_merge_guard_protocol.py:375-404 (Wave 0 merge-guard hook bullet, pinned text, must stay before the Wave 1 bullet) and the Wave 4 and Wave 6 pin tests in tests/pr_submit/test_static_grep.py. The whole tests/pr_submit folder passed with the edit: ./artifacts/t4-test.log:7. git diff --numstat of SKILL.md shows 5 lines added and 0 deleted: ./artifacts/t4-test.log:12. Wave 6b is the bullet headed "(L2+ decline fallback, FR-9/FR-10)" at SKILL.md:311 and is not in the diff. The reference model runs the fallback at any armed level (src/superclaude/pr_submit/fsm.py:1145-1150 region).
Evidence log (package artifact, cite as ./artifacts/t4-test.log:<line>): /home/coder/workspaces/worktrees/IronClaude/release-frozen-head/.dev/tasks/to-do/TASK-WF-implementIssue12-20261211-192428/artifacts/t4-test.log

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
