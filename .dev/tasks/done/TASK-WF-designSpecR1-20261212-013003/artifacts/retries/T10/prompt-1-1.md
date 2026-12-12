67bcfed3279ddb66213a1ef5e5f8cd3697d53980
Review one task for spec compliance.

Task brief: ## Task 10: Update the other refs, the command file and the user guides

Depends on: Task 9

Edit `src/superclaude/skills/sc-pr-submit-protocol/refs/review-retrigger.md`, `src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md`, `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md`, `src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md`, `src/superclaude/commands/pr-submit.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`, and the command and user-guide tests of `tests/pr_submit/test_merge_guard_protocol.py`. Source section 7.

In `refs/review-retrigger.md` (the INV-R1 paragraph) and `refs/loop-guard.md` (near its lines 40 and 127) state that cycle `run` is excluded from `rereview_request_count`, and in `refs/review-retrigger.md` add the initial triggers posted while the PR is a draft. In `refs/state-machine.md` (the merge guard overlay) add one sentence: the post-ready window is SKILL-owned like the CI phase and adds no state or transition. `refs/state-machine.md` and `refs/loop-guard.md` are in the zero-token purity set of `tests/pr_submit/test_static_grep.py`: the sentences added there contain neither the word `gh` nor the word `git`. In `refs/thread-reply.md` add the disposition replies of source section 5.4 step 1 (fixed: cite the fix SHA; Low or Nit: "not changed: Low/Nit, report-only"; unverified: "not established: <what was checked>" and never "fixed"; resolve except a verified Medium-or-higher finding that was not fixed; threads written by people never gate). Rewrite the `--merge-guard` row of the Options table of `src/superclaude/commands/pr-submit.md` (near line 55, which still says the guard holds the PR as a draft while a fix cycle runs and marks it ready again once the fix push is confirmed) and its "Merge guard" section to the whole-run contract: when the PR becomes a draft (at create or attach), when it becomes ready (only the final decision), the held outcomes, the unreadable-timeline rule, the post-ready window, and keep the sentence that release gates G4 and G5 stay unverified until the owner's disposable-PR run. In `docs/user-guide/commands.md` (the `--merge-guard` paragraph) and `docs/user-guide/flags.md` (the flag row) state the same contract plus the limits of source section 7: no compare-and-set, a same-direction toggle during an uncertain call looks like the run's own, concurrent guard writers unsupported, and a repository whose workflows skip drafts always holds so `--merge-guard off` is its supported path. Read the long `commands.md` line before editing it. Keep the zero-token purity of `refs/state-machine.md` and `refs/loop-guard.md`. For every edited line in these seven files that carries a `gh` or `git` write verb, swap its key in the classification table of `tests/skills/test_worker_contract.py`, and add a row for every new such line.

Update the tests (re-locate by name) `test_the_command_argument_hint_names_the_flag_after_the_conflict_flag`, `test_the_command_options_row_has_the_flag_default_and_off_line`, `test_the_command_flag_appears_in_the_hint_the_row_and_the_section_heading`, `test_the_command_section_states_default_on_clear_command_and_unverified_gates`, `test_the_command_clear_command_is_one_repo_scoped_fenced_line`, `test_the_user_guides_document_the_flag_the_clear_command_and_the_open_gate`, `test_the_state_machine_overlay_says_guard_phases_are_folded_values`.

Covers: REQ-1047003, REQ-1047004, REQ-1047007

Acceptance criteria:
- T10.AC1: `uv run pytest tests/pr_submit/test_merge_guard_protocol.py tests/pr_submit/test_static_grep.py tests/pr_submit/test_conflict_sync_protocol.py tests/pr_submit/test_pre_pr_checks.py tests/pr_submit/test_cosmos_protocol.py tests/skills/test_worker_contract.py -v` passes in full.
- T10.AC2: The words "once per fix cycle" and the Medium-or-higher routed-finding trigger as a first-engage condition appear in none of the seven files edited here.
- T10.AC3: `src/superclaude/commands/pr-submit.md` still states that release gates G4 and G5 are unverified, and the clear command `gh pr ready <N> --repo "$REPO"` appears as one repo-scoped fenced line.
- T10.AC4: `docs/user-guide/commands.md` and `docs/user-guide/flags.md` describe the hold as lasting from create or attach to the final decision, and list the limits.
Global constraints: ## Constraints
- Python work uses UV only: `uv run pytest <path> -v`, never bare `python`, `python -m` or `pip`.
- Edit primitives under `src/superclaude/` (commands, skills, refs) and docs under `docs/`, then run `make sync-dev`. At the commit step stage `src/`, `docs/`, `tests/` and `.dev/tasks`; never stage anything under `.claude/` (only `.claude/settings.json` is tracked), never use `git add -f` on a `.claude/` path, and never stage `.dev/issues/`.
- `src/superclaude/pr_submit/merge_guard.py` stays a pure decision core: no I/O, imports only `__future__`, `re`, `dataclasses`, `enum` and `.conflicts`, and no line may contain the words `gh` or `git` (tests `test_module_has_no_version_control_or_hosting_command_word` and `test_module_imports_only_the_allowed_modules` in `tests/pr_submit/test_merge_guard.py`). No docstring line may start with `from ` or `import ` at column 0.
- `tests/pr_submit/test_static_grep.py` holds a second purity set: `merge_guard.py`, `refs/state-machine.md` and `refs/loop-guard.md` contain zero `gh` or `git` tokens, so any sentence added to those files avoids both words. `refs/review-retrigger.md`, `refs/merge-guard.md` and `refs/thread-reply.md` are outside that set, but every `gh` line in them stays repo-scoped.
- No new run-log event type (the enum in `src/superclaude/pr_submit/models.py` stays at 45 members), no new `MonitorState`, no FSM transition, no change to `src/superclaude/pr_submit/fsm.py` other than a comment-only edit of the stale merge-guard sentence near its lines 41 to 42, no change to `src/superclaude/pr_submit/loop_guard.py`, and one round counter only.
- The skill never merges and never enables auto-merge. The merge command, its auto flag and its admin flag appear nowhere under `src/superclaude/skills/sc-pr-submit-protocol/`, and the prose says "never merges, never enables auto-merge" without those literals.
- Levels 0 to 2 and `--merge-guard off` make no draft or ready call, post no initial trigger and add no `--draft`; a draft a person owned before the run is never marked ready by the run.
- Installed primitives (the skill, its refs, the command file) never tell an agent to read or verify another primitive through a `src/superclaude/...` path; maintainer notes about editing this repository are the only exception.
- The disposable-pull-request probe (rows D1 to D8 of the source) is the owner's step and is not run by this plan. Every probe cell of the three reviewer rows ships as `unknown`, the CI row's two cells are `not applicable`, and the pull request body states that release gates G4 and G5 (reviewer and CI behaviour on a draft and on a ready transition) stay unverified.
- Issues 1153 (shared pull-request state read), 956 and 618 were all open on 2026-12-11. Task 1 records their state in `./artifacts/preflight.md`. If 1153 has not landed, the plan builds on the existing `--read` and `GuardRead` as the source says. The preflight artifact ends with a "PR body notes" section (the state of 1153, the note that its author must wrap or equal `GuardRead`, and the sentence that gates G4 and G5 stay unverified) for the later pull request step to paste. Never rebase in the middle of this plan: any merge of `origin/integration` happens at the commit step.
- Line numbers quoted in a task come from reads made while the design and the plan were written and drift: re-locate each by its quoted text before editing.
- Pull requests target `IronbellyOrg/IronClaude` only, through `/sc:pr-submit --monitor 3`; this plan opens none.
Start sha: 67bcfed3279ddb66213a1ef5e5f8cd3697d53980
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t10-grep.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t10-grep.log
new file mode 100644
index 000000000..e69de29bb
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t10-lint.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t10-lint.log
new file mode 100644
index 000000000..f3cb02cda
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t10-lint.log
@@ -0,0 +1,2 @@
+All checks passed!
+72 files already formatted
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t10-tests.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t10-tests.log
new file mode 100644
index 000000000..85df73d5b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t10-tests.log
@@ -0,0 +1,6 @@
+..............................................                           [100%]
+
+============================= 1488 passed in 5.56s =============================
+tests/docs/test_watcher_runbook_unified.py ........                      [100%]
+
+============ 7764 passed, 4 skipped, 2 xfailed in 403.22s (0:06:43) ============
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 2a349f221..110da3772 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -514,7 +514,7 @@ PM Agent:
 
 Tier 3 conflicts need human resolution: for example protected/migration paths, binary files, symlinks, mode changes, unsupported lock/generated files or unclear intent. They are reported at monitor 1 or 2 and halt at monitor 3. There is at most one conflict cycle per run; late text conflicts halt rather than triggering continuous repair. A conflict that first appears while the CI wait is running gets one more Tier 1 sync only when no conflict cycle started earlier in the run; it needs `--conflict-max-tier` of at least 1 at every monitor level (with the default cap of 0 it ends with `tier_above_cap`), and with a cap of at least 1 monitor 1 only proposes and monitor 2 only leaves a validated uncommitted merge, both only after a `clean` or `report_only` review, and only monitor 3 pushes; a late text (Tier 2) conflict halts. A Tier 1 sync push uses no review round and sends no reviewer re-trigger, reply or thread resolution; it does not clear a non-clean review outcome. After a merge push, CI follows the new head: expected-but-missing checks keep polling and may time out as `ci_not_started`; unresolved conflicts skip CI as `pr_conflicting`.
 
-**Merge guard:** `--merge-guard` defaults to `draft` and acts only at monitor `3`. When a verified finding of Medium severity or higher is routed to a fix, the PR becomes a draft before any edit, so nobody merges it while the fix exists only locally; it becomes ready again only after the fix push is confirmed on the PR head, before the replies and the re-review request. A PR that was already a draft is never made ready by the run. If the run ends with unpublished or uncertain work, or cannot read the PR's draft and ready history, the PR stays a draft and the output reports `merge_guard: held` with the reason and the clear command, `gh pr ready <N> --repo <REPO>`, which marks it ready by hand. `--merge-guard off` leaves the PR untouched and prints "Remediation is unprotected: --merge-guard off." once. Drafts and ready transitions can change which reviews and workflows run; this behaviour is unverified until the owner runs the disposable-PR gate, so treat the guard as untested until then.
+**Merge guard:** `--merge-guard` defaults to `draft` and acts only at monitor `3`. The PR is a draft from the moment the run creates it or attaches to it until the final decision, so nobody can merge it by mistake while reviews, fixes, pushes and replies are in progress. It becomes ready once, at the final decision, after the reviewers and the CI checks on the final head are all answered; no fix cycle makes it ready. After that call the run watches for late reviews and puts the PR back to a draft when one finds something or the head moves. A PR that was already a draft is never made ready by the run. If the run ends before the final decision, the final decision holds, or the run cannot read the PR's draft and ready history, the PR stays a draft and the output reports `merge_guard: held` with the reason and the clear command, `gh pr ready <N> --repo <REPO>`, which marks it ready by hand. `--merge-guard off` leaves the PR untouched and prints "Remediation is unprotected: --merge-guard off." once. Limits: the guard has no compare-and-set (a push that lands between its read and the ready call is detected afterwards, not prevented); a same-direction toggle by a person during an uncertain call looks like the run's own; concurrent guard writers are unsupported; and a repository whose workflows skip drafts never reaches a CI proof and always holds, so `--merge-guard off` is its supported path. A draft is a workflow barrier, not a universal lock. Drafts and ready transitions can change which reviews and workflows run; this behaviour is unverified until the owner runs the disposable-PR gate, so treat the guard as untested until then.
 
 **Examples (run in Claude Code, not a shell):**
 
diff --git a/docs/user-guide/flags.md b/docs/user-guide/flags.md
index ab7b89fe5..85a2d577b 100644
--- a/docs/user-guide/flags.md
+++ b/docs/user-guide/flags.md
@@ -181,11 +181,13 @@ Operations: `status`, `add <path>...`, `commit [<path>...]`, `branch [list | cre
 | `--resume` | Rebuild state from a run log | Path to `monitor-run-<N>.jsonl` |
 | `--max-rounds` | Remediation cycles | Number (default `4`, hard cap `6`) |
 | `--conflict-max-tier` | Highest merge-conflict tier permitted, subject to the monitor ceiling | `0` (default: detect and report only), `1` (also root `uv.lock` regeneration, opt-in), `2` (also initial intent-based text/tree resolution at monitor `3`) |
-| `--merge-guard` | Hold the PR as a draft while a fix cycle runs, at monitor `3` only | `draft` (default), `off` |
+| `--merge-guard` | Hold the PR as a draft from create or attach until the final decision, at monitor `3` only | `draft` (default), `off` |
 | `--head` / `--base` / `--title` / `--body` | PR details | Branch names, text |
 
 The monitor ceiling and conflict cap are independent: monitor defaults to `3`, conflict cap to `0`. Raising the cap does not authorize Tier 3 resolution or bypass monitor limits; monitor `0` skips conflict handling entirely. Eligible Tier 1 cases at monitor `1` propose, at `2` leave a validated uncommitted merge, and at `3` may push. Tier 2 requires monitor `3`, cap `2`, at least two remaining rounds and at most eight text-conflict files, and runs only before the first review. Thus `--max-rounds 1` cannot fund Tier 2 resolution. Only one conflict cycle is allowed per run; late text conflicts halt. A conflict that first appears while the CI wait is running gets one more Tier 1 sync only when no conflict cycle started earlier in the run; it needs `--conflict-max-tier` of at least 1 at every monitor level (with the default cap of 0 it ends with `tier_above_cap`), and with a cap of at least 1 monitor 1 only proposes and monitor 2 only leaves a validated uncommitted merge, both only after a `clean` or `report_only` review, and only monitor 3 pushes; a late text (Tier 2) conflict halts.
 
+The merge guard keeps the PR a draft from the moment the run creates or attaches to it until one final decision, which marks it ready once after every review and check on the final head is answered; every other exit leaves it a draft. Its limits: no compare-and-set (a push that lands between the read and the ready call is detected afterwards, not prevented); a same-direction toggle by a person during an uncertain call looks like the run's own; concurrent guard writers are unsupported; and a repository whose workflows skip drafts always holds, so `--merge-guard off` is its supported path.
+
 Opt in only for PRs from collaborators trusted with your credentials: lock regeneration, validation and commit hooks execute project code. The lock trust gate is not a sandbox and does not cover Git/URL dependency sources; without a TOML parser (including Python 3.10) it fails closed. See [the command guide](commands.md#scpr-submit---pr-review-auto-remediation-monitor) for examples, review/CI behavior, safety and recovery.
 
 `--yes` was removed from `/sc:pr-submit` in 5.0.0 (it was accepted but never read).
diff --git a/src/superclaude/commands/pr-submit.md b/src/superclaude/commands/pr-submit.md
index 329071848..28975d479 100644
--- a/src/superclaude/commands/pr-submit.md
+++ b/src/superclaude/commands/pr-submit.md
@@ -52,7 +52,7 @@ Explicit only — two activation paths:
 | `--head <branch>` | — | PR head branch. |
 | `--pr <N>` | — | Attach to an existing PR instead of opening one. |
 | `--conflict-max-tier {0,1,2}` | 0 | Highest merge-conflict tier to act on: 0 (default) detect and report only; 1 also regenerate a conflicted root `uv.lock` (Tier 1, opt-in because `uv lock` can run the PR's build code); 2 also resolve text conflicts by stated intent (Tier 2, off by default). Tier 3 always halts at L3. Tier 1 halts before `uv lock` when the merged `pyproject.toml` declares `build-system.backend-path`, a non-empty `project.dynamic`, or a path or editable `[tool.uv.sources]` entry. Conflict resolution and validation run the project's build and test code, so run pr-submit only on PRs from collaborators you trust with your credentials. |
-| `--merge-guard {draft,off}` | draft | Effective only at `--monitor 3`. `draft` holds the PR as a draft while a fix cycle runs and marks it ready again once the fix push is confirmed (see "Merge guard"); `off` leaves the PR untouched and prints "Remediation is unprotected: --merge-guard off." once. |
+| `--merge-guard {draft,off}` | draft | Effective only at `--monitor 3`. `draft` holds the PR as a draft from create or attach until the verified final decision, then marks it ready once (see "Merge guard"); `off` leaves the PR untouched and prints "Remediation is unprotected: --merge-guard off." once. |
 | `--title` / `--body` | — | PR title / body. |
 | `--output-dir <dir>` | `.dev/pr-monitor/pr-<N>-<ts>/` | Run-log + artifacts dir. |
 | `--resume <jsonl>` | — | Reconstruct state from a write-ahead run-log. |
@@ -82,16 +82,16 @@ The protocol's `refs/conflict-mechanical.md` owns detection, validation and reco
 
 `--merge-guard {draft,off}` is on by default (`draft`) and acts only at `--monitor 3`. Below that, and with `off`, the skill makes no draft or ready change. A run at `--monitor 2` that applies fixes and halts before the push reports that the PR is still mergeable and the fixes are local only.
 
-- **When the PR becomes a draft:** at the end of Wave 3, when at least one verified finding of Medium severity or higher is routed to a fix, once per fix cycle (a CI-fix cycle counts as its own cycle). The PR becomes a draft before any edit, so nobody merges it while the fix exists only locally. A PR that was already a draft is left alone and this run never makes it ready.
-- **When it becomes ready:** only after the cycle's fix push is confirmed on the PR head (or a cycle that applied no edit is proven), and before any reply, resolve or re-trigger comment, so the reviewers see a ready PR.
-- **Held outcome:** an exit with unpublished or uncertain work (a validation failure, a halt before the push, a rejected or failed push, a push whose landing is unknown, a release that could not be confirmed, a PR that was merged or closed) leaves the PR a draft. The output then reports `merge_guard: held` with the reason and the clear command, which marks the PR ready by hand once you have checked it:
+- **When the PR becomes a draft:** at create or attach, before anything else can fail. A PR this run creates is opened as a draft; a PR it attaches to with `--pr <N>` is made a draft first, before the plan gate. It stays a draft through every review, fix, push, reply and the CI wait, so nobody merges it by mistake. A PR that was already a draft is left alone, is treated as human-owned, and this run never makes it ready.
+- **When it becomes ready:** only at the final decision, once, after every review and every check on the final head is answered: the reviewers are clean, CI is clean, the head is the one the run pushed and no review thread is left unanswered. No fix cycle, push, reply or re-trigger makes the PR ready. After that call the run keeps watching for late reviews: a new finding, a moved head or an armed auto-merge puts the PR back to a draft, and when it cannot the run says "ready, not clean".
+- **Held outcome:** every other exit (a validation failure, a halt before the push, a rejected or failed push, a push whose landing is unknown, a final decision that holds, a ready call that could not be confirmed, a PR that was merged or closed) leaves the PR a draft. The output then reports `merge_guard: held` with the reason and the clear command, which marks the PR ready by hand once you have checked it:
 
 ```text
 gh pr ready <N> --repo "$REPO"
 ```
 
-- **Unreadable timeline:** the guard decides from the PR's draft and ready history. If that history cannot be read, the guard never marks the PR ready: at the start of a cycle the run halts with reason `draft_guard_unavailable` before any edit, and at a later checkpoint it keeps the PR a draft and reports `held`. If someone else changes the draft state, the guard stands down and reports `user_override`.
-- **Effects on reviewers and workflows:** drafts and ready transitions may change which reviews and workflows run. Whether the Augment and Codex reviews and the CI workflows behave as expected on a draft or on a ready transition (release gates G4 and G5 of the design) is unverified until the owner's run on a disposable PR; do not rely on it, and the PR body states this release gate. Pass `--merge-guard off` to run without the guard.
+- **Unreadable timeline:** the guard decides from the PR's draft and ready history. If that history cannot be read, the guard never marks the PR ready: at create or attach the run halts with reason `draft_guard_unavailable` before any edit, at a later checkpoint it keeps the PR a draft and reports `held`, and in the window after the ready call it retries the read with backoff and then ends with the PR ready, not re-drafted, and says so. If someone else changes the draft state, the guard stands down and reports `user_override`.
+- **Effects on reviewers and workflows:** drafts and ready transitions may change which reviews and workflows run. Whether the Augment and Codex reviews and the CI workflows behave as expected on a draft or on a ready transition (release gates G4 and G5 of the design) is unverified until the owner's run on a disposable PR; do not rely on it, and the PR body states this release gate. A draft is a workflow barrier, not a universal lock. Pass `--merge-guard off` to run without the guard; it is also the supported path for a repository whose workflows skip drafts, which the guard can never prove green.
 
 ## Behavioral Flow
 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md
index 77b57cd9c..8e455f133 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md
@@ -39,7 +39,8 @@ AFTER the S5a re-trigger). The two counters below are INDEPENDENT and neither ca
 > `RESOLVING → S5a_RETRIGGER_REVIEW` edge, and only when `applied_edits > 0`.
 > `rereview_request_count` counts re-triggered push cycles (distinct `cycle_id`), is monotonic and
 > `rereview_request_count <= max_rounds`. The re-trigger does **not** itself increment
-> `round_counter`; INV-001's edge and gate are unchanged.
+> `round_counter`; INV-001's edge and gate are unchanged. The initial review triggers of the
+> draft guard carry the reserved cycle `run`, which is excluded from `rereview_request_count`.
 >
 > **INV-R2 (auggie strict-once + total-push bound).** `/sc:auggie-review` is invoked **at
 > most once per PR**, guarded by the durable `auggie_review_invoked` idempotency set
@@ -126,7 +127,8 @@ a fix cycle's `cycle_id` never starts with either.
 
 **Folds.** `rebuild_state()` folds `rereview_requested` into `rereview_request_count` by **distinct
 `cycle_id`**: one push cycle counts once however many reviewers were re-triggered in it (an event
-without `cycle_id` still counts once each, so older logs rebuild to the same number). It folds
+without `cycle_id` still counts once each, so older logs rebuild to the same number; an event whose
+`cycle_id` is the reserved cycle `run` is skipped). It folds
 `reviewer_absent` into `absent_reviewers`, the sorted set of reviewers named by those events; a
 resumed run reads that list and keeps those reviewers absent.
 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/review-retrigger.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/review-retrigger.md
index 71712e07d..676edb080 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/review-retrigger.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/review-retrigger.md
@@ -103,6 +103,12 @@ filters older unresolved root findings; outdated roots still need independent ev
 > `rereview_request_count <= max_rounds`. The re-trigger does **not** itself increment
 > `round_counter`; INV-001's edge and gate are unchanged.
 
+The initial review triggers of the draft guard are not push cycles: they carry the reserved cycle `run`
+and are excluded from `rereview_request_count`. They are posted while the PR is still a draft, right
+after the poll baseline is captured, so a review that answers them is never older than the baseline
+(`refs/merge-guard.md`, Engage). The re-trigger comments of later push cycles also go out while the PR
+is a draft, because the guard stays held until its final decision.
+
 The `round_counter` ticks ONLY when the subsequent poll attributes the re-review to our pushed SHA (the
 relocated INV-001 increment at `S5_AWAITING_REREVIEW → S2_CLASSIFY`), once per cycle however many
 reviewers were re-triggered. A timed-out re-trigger (no re-triggered reviewer's re-review attributed
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
index e2811ada2..a3fda00cd 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
@@ -186,7 +186,7 @@ a non-halted CI-clean path sends `clean` to `transition()`. L0 never enters this
 
 ### 5.2e Merge guard overlay (issue #375)
 
-The merge guard's phases (`ENGAGE_PENDING`, `HELD`, `RELEASE_PENDING`, `RELEASED` and `DISABLED`) are folded values of the run log's `draft_guard` state, read by `fold_draft_guard`. They are not `MonitorState` members: the guard adds no state and no transition, and a guard decision never changes the FSM state. The procedure is `refs/merge-guard.md`.
+The merge guard's phases (`ENGAGE_PENDING`, `HELD`, `RELEASE_PENDING`, `RELEASED` and `DISABLED`) are folded values of the run log's `draft_guard` state, read by `fold_draft_guard`. They are not `MonitorState` members: the guard adds no state and no transition, and a guard decision never changes the FSM state. The post-ready window after the final ready call is SKILL-owned like the CI phase and adds no state or transition. The procedure is `refs/merge-guard.md`.
 
 ## 5.3 G-push — the 5-predicate runtime conjunction (INV-016, verbatim)
 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md
index 099056724..d2a74a848 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md
@@ -103,3 +103,19 @@ surface summarizing:
 
 This is still `sc:pr-submit`'s reply responsibility. `/sc:auggie-review` only produces/posts the fallback
 review report; it does not reply to Augment threads and does not push fixes.
+
+## 6. Disposition replies (final disposition, Wave 8b)
+
+When the draft guard is held, the run posts one disposition reply for every monitored bot finding
+thread of this run that has no reply yet, before the final release decision, and resolves the thread
+afterwards. The wording is fixed so that no reply claims more than was done:
+
+- A verified finding that was fixed: cite the fix SHA, as in section 1.
+- A Low or Nit finding: "not changed: Low/Nit, report-only".
+- An unverified finding: "not established: <what was checked>" and never "fixed".
+- Resolve every one of these threads, except a verified Medium-or-higher finding that was not fixed:
+  it keeps its reply, stays open and counts as a blocking thread for the final decision.
+
+Threads written by people are never findings and never gate; they are listed in the report. Replies
+and resolves are idempotent through the replied and resolved ids of the run log (section 4); a second
+pass posts nothing new.
diff --git a/tests/pr_submit/test_merge_guard_protocol.py b/tests/pr_submit/test_merge_guard_protocol.py
index bc3a5c350..0fed4a565 100644
--- a/tests/pr_submit/test_merge_guard_protocol.py
+++ b/tests/pr_submit/test_merge_guard_protocol.py
@@ -822,6 +822,8 @@ def test_the_state_machine_overlay_says_guard_phases_are_folded_values():
     assert "are not `MonitorState` members" in prose
     assert "folded values" in prose and "`refs/merge-guard.md`" in prose
     assert "never changes the FSM state" in prose
+    assert "post-ready window" in prose and "SKILL-owned like the CI phase" in prose
+    assert "adds no state or transition" in prose
     for phase in mg.Phase:
         assert f"`{phase.name}`" in prose, phase
         assert phase.name not in MonitorState.__members__
@@ -886,8 +888,11 @@ def test_the_command_section_states_default_on_clear_command_and_unverified_gate
     assert section.startswith("## Merge guard (`--merge-guard`)")
     assert "on by default (`draft`) and acts only at `--monitor 3`" in section
     assert CLEAR_COMMAND in _command()
-    assert "Medium severity or higher" in section and "once per fix cycle" in section
-    assert "only after the cycle's fix push is confirmed" in section
+    assert "at create or attach" in section and "only at the final decision" in section
+    assert "once per fix cycle" not in section
+    assert "routed to a fix" not in section
+    assert "No fix cycle, push, reply or re-trigger makes the PR ready" in section
+    assert "ready, not clean" in section
     assert "`merge_guard: held`" in section
     assert (
         "never marks the PR ready" in section and "`draft_guard_unavailable`" in section
@@ -924,6 +929,20 @@ def test_the_user_guides_document_the_flag_the_clear_command_and_the_open_gate()
         line for line in flags.splitlines() if line.startswith("| `--merge-guard`")
     )
     assert "`draft` (default)" in row and "`off`" in row
+    assert "from create or attach until the final decision" in row
+    prose = " ".join(flags.split())
+    for limit in (
+        "no compare-and-set",
+        "a same-direction toggle by a person during an uncertain call looks like the run's own",
+        "concurrent guard writers are unsupported",
+        "`--merge-guard off` is its supported path",
+    ):
+        assert limit in prose and limit in commands, limit
+    assert (
+        "from the moment the run creates it or attaches to it until the final decision"
+        in commands
+    )
+    assert "once per fix cycle" not in commands + prose
     names = [
         line.split("|")[1].strip()
         for line in flags.splitlines()
@@ -932,6 +951,58 @@ def test_the_user_guides_document_the_flag_the_clear_command_and_the_open_gate()
     assert names.index("`--merge-guard`") == names.index("`--conflict-max-tier`") + 1
 
 
+def test_the_other_refs_state_the_run_cycle_the_window_and_the_disposition_replies():
+    refs = SKILL_DIR / "refs"
+    retrigger = " ".join((refs / "review-retrigger.md").read_text("utf-8").split())
+    loop = " ".join((refs / "loop-guard.md").read_text("utf-8").split())
+    machine = " ".join((refs / "state-machine.md").read_text("utf-8").split())
+    replies = " ".join((refs / "thread-reply.md").read_text("utf-8").split())
+    assert (
+        "reserved cycle `run` and are excluded from `rereview_request_count`"
+        in retrigger
+    )
+    assert "posted while the PR is still a draft" in retrigger
+    assert (
+        "reserved cycle `run`, which is excluded from `rereview_request_count`" in loop
+    )
+    assert "an event whose `cycle_id` is the reserved cycle `run` is skipped" in loop
+    assert (
+        "post-ready window after the final ready call is SKILL-owned like the CI phase"
+        in machine
+    )
+    assert "adds no state or transition" in machine
+    for text in (
+        "not changed: Low/Nit, report-only",
+        "not established: <what was checked>",
+        'never "fixed"',
+        "except a verified Medium-or-higher finding that was not fixed",
+        "Threads written by people are never findings and never gate",
+        "cite the fix SHA",
+    ):
+        assert text in replies, text
+    for zero_token in (refs / "state-machine.md", refs / "loop-guard.md"):
+        assert re.search(r"\bgh\b|\bgit\b", zero_token.read_text("utf-8")) is None, (
+            zero_token.name
+        )
+
+
+def test_no_edited_file_keeps_the_per_cycle_trigger_wording():
+    files = [
+        SKILL_DIR / "refs" / name
+        for name in (
+            "review-retrigger.md",
+            "loop-guard.md",
+            "state-machine.md",
+            "thread-reply.md",
+            "merge-guard.md",
+        )
+    ] + [COMMAND, GUIDES / "commands.md", GUIDES / "flags.md", SKILL]
+    for path in files:
+        text = " ".join(path.read_text("utf-8").split())
+        assert "once per fix cycle" not in text, path.name
+        assert "routed-finding trigger" not in text, path.name
+
+
 # --- resume row 4 branches on the held cycle's push kind (review finding) ----------

Codegraph context
index_state: fresh  checked_at: 2026-12-12T01:42:30Z  worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1047  projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1047
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (not in the diff), codegraph rows are leads confirmed by Grep:
- The seven edited primitives and docs are read by agents and people only; their pins are tests/pr_submit/test_merge_guard_protocol.py (updated in the diff), tests/pr_submit/test_static_grep.py (zero-token set: state-machine.md and loop-guard.md still pass), tests/skills/test_worker_contract.py (no key needed: the added lines carry no write verb) and tests/docs (run in t10-tests.log line 5).
- refs/merge-guard.md and SKILL.md are unchanged here (Tasks 8 and 9).
- The installed copies under ~/.claude and the .claude mirror come from make sync-dev in Task 11.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
