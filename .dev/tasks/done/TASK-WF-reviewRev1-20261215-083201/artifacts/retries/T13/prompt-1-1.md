9f87a1a71c735bc1b9abebb9fa98ce7c5515bfc2
Review one task for spec compliance.

Task brief: ## Task 13: Say in the skill, the command, the references and the guides that the freeze is recorded

Depends on: Task 10, Task 12

Covers review finding CR-02 (see ./source.md section 7 row CR-02; section 8 item 7).

Write the pins first. In `tests/pr_submit/test_static_grep.py` and `tests/pr_submit/test_merge_guard_protocol.py` (the existing test `test_the_user_guides_document_the_frozen_head_flag` pins phrases of both user guides; update the pins that name the removed `again with --resume` wording and keep the others) add checks. Defect cases (they fail before the edit):

- the Required Input row for `--frozen-head` in `SKILL.md` no longer contains `Type it again with `--resume`: nothing in the run log records it` and says the freeze is recorded in the run log by the `run_started` event field `frozen_head`
- the Wave 0 frozen head bullet no longer ends with `Type `--frozen-head` again with `--resume`.`
- the Wave 0 frozen head bullet contains `appends `run_started` with `frozen_head: true` as its first event` (the recording instruction)
- the Wave 0 frozen head bullet contains `reads `rebuild_state()["frozen_head"]` before Wave 0` and says the run is frozen when that value or the typed flag says so (the resume instruction)
- the Output Contract table has a `frozen_head` row
- the same removal of the retype instruction holds in `src/superclaude/commands/pr-submit.md`, `docs/user-guide/commands.md` and `docs/user-guide/flags.md`

Preservation case (it passes before and after): the `flags.md` row for `--frozen-head` still contains `--resume`, `--monitor 3` and `no value`, as `test_the_user_guides_document_the_frozen_head_flag` requires. Save the before-run as `./artifacts/t13-before.log`.

Then edit:
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`: in the Wave 0 frozen head bullet add the recording step (when the run log is opened, the run `appends `run_started` with `frozen_head: true` as its first event`; a frozen run at `--monitor 0` opens no log and has nothing to resume) and the resume rule (on `--resume` the run `reads `rebuild_state()["frozen_head"]` before Wave 0` and treats the run as frozen when that value or the typed flag says so); reword the Required Input row for `--frozen-head`; add the Output Contract row `frozen_head` (bool, whether the run was frozen) and update the paragraph that starts `A `--frozen-head` run reports`.
- `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` (the paragraph that starts `**Frozen head (`--frozen-head`, issue 1276).**`): say the freeze adds no state or event type and rides on the `run_started` field read by `rebuild_state`; keep it free of shell tokens (the test `test_tn50` stays green).
- `src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md` (the event list near `run_started`): one sentence that `run_started` may carry `frozen_head: true`.
- `src/superclaude/commands/pr-submit.md` (the Options row for `--resume` and the Activation line for `--frozen-head`), `docs/user-guide/commands.md` (the `--frozen-head` row) and `docs/user-guide/flags.md` (the `--frozen-head` row): remove the instruction to type the flag again with `--resume`; keep the one for `--worktree`, which still has no record. The `flags.md` row keeps the token `--resume` (it now says the freeze survives `--resume`).

Acceptance criteria (ids in source order):
T13.AC1: The defect cases fail before the edit and pass after it; the preservation case passes before and after it; both runs are saved under `./artifacts/`.
T13.AC2: `make sync-dev` and `make verify-sync` pass, and `git status` shows no staged `.claude` path other than `.claude/settings.json`.
T13.AC3: The whole `tests/pr_submit` folder, `tests/skills/test_worker_contract.py` and the guide tests that read `docs/user-guide/commands.md` and `docs/user-guide/flags.md` pass; the line of `test_the_user_guides_document_the_frozen_head_flag` that pins `type `--frozen-head` again with `--resume`` in `docs/user-guide/commands.md` is replaced by a pin of the new sentence.
T13.AC4: No sentence of the six edited non-test files (`SKILL.md`, `state-machine.md`, `loop-guard.md`, `pr-submit.md`, `commands.md`, `flags.md`) still tells a person to retype `--frozen-head` for a resume, and the `--worktree` sentences are unchanged.
Global constraints: ## Constraints
- Add no size, line-count or file-count limit anywhere: no new test, constant or sentence that caps a skill, command, reference, plan or diff. Existing assertions and guidance of that kind are for issue 1379 and pull request 1381 to remove or keep; this plan edits none of them and does not remove the developer guide's real size guidance (group C of the review's section 6). Judge the pr-submit skill against the practice of the eight top skills (issue, brainstorm, workflow, implement, pr-submit, post-release, troubleshoot, reflect) and the developer guide checklist, not against figures.
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and confirm with `make verify-sync`. Stage no path of the project's `.claude` mirror except `.claude/settings.json`. Do not edit `CLAUDE.md` (guard tests tied to issue 769 refuse it); any patch it needs goes under `./artifacts/` and is listed in the pull request body as waiting for the issue 769 owner.
- Use `uv run` for every Python and test command. Use no `rm` command: scratch folders come from `mktemp -d` and stay; a test may remove its own temporary files with Python code inside `tmp_path`.
- Shared files (`tests/skills/test_worker_contract.py`, `src/superclaude/core/HOW-WE-WORK.md`, `CHANGELOG.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`) are edited by other workers at the same time: keep every addition on a conflict and merge `origin/integration` before each push.
- Phases 1, 2 and 5 touch the runbook, the parity script, their tests and the disposition records. Phases 3 and 4 touch the pr-submit skill, command, references, user guides and `tests/pr_submit`. The two groups share no file, so they may go out as separate pull requests, each cut from `origin/integration` and never stacked on another pull request's branch, each opened through `/sc:pr-submit --monitor 3`. Nothing is merged. The only writes to GitHub that the tasks make themselves are the one issue filed in Task 14 and the one comment posted in Task 15; every other GitHub write goes through the pull requests.
- Create nothing on GitHub for OI-1: the staging branch, its ruleset, the hook install, the vendor bot settings and the parity run are owner-run admin work and stay OWNER-GATED. Issue 1268 stays open and no text says staging is ready.
- Owner choices taken without asking, on the authority of the launch prompt of issue 1388 and rule 4 of the brief (take the review's recommendation, or the safer option, and record it with what flipping it would change): they are recorded under "Answered by the builder" in `.dev/issues/1388/progress.md`. CR-02 records the freeze by reusing the existing `run_started` event (a lost flag fails open to level 3, so recording is the safer option); CR-03 gives the fallback review the level `L1+` and a frozen run passes `--no-remediation-offer`; CR-04 appends one clause to the Wave 4 bullet and leaves the plan gate line and its registry key alone; CR-05 rejects an empty reference instead of picking another merged pull request; CR-09 adds the pattern test and leaves the three loaders as they are.
- Tests are split by what they guard. A defect case guards a behaviour that is wrong today: it fails before the change and passes after it. A preservation case guards a behaviour that already works and must keep working: it passes before and after the change. Each task that adds tests names its preservation cases in its acceptance criteria and saves the run taken before the fix as `./artifacts/t<N>-before.log` (N is the task number; the log shows the defect cases failing and the preservation cases passing); the fix saves the passing run as `./artifacts/t<N>-after.log`. A task whose tests are all preservation cases says so and gives its own proof that the tests can fail.
- The final whole-plan checks belong to the executor: the full repository suite, lint (`make lint`), the format check and `make verify-sync`, with the actual command output saved under `./artifacts/`. They also include a search of `./artifacts/` and of the pull request body text written at the pull request step, which must find no sentence that calls the reference-model tests a live run (P1).
Start sha: 9f87a1a71c735bc1b9abebb9fa98ce7c5515bfc2
Diff against the start snapshot: diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index addf8d616..66f07920d 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -632,7 +632,7 @@ Tier 3 conflicts need human resolution: for example protected/migration paths, b
 
 **Merge guard:** `--merge-guard` defaults to `draft` and acts only at monitor `3`. The PR is a draft from the moment the run creates it or attaches to it until the final decision, so nobody can merge it by mistake while reviews, fixes, pushes and replies are in progress. It becomes ready once, at the final decision, after the reviewers and the CI checks on the final head are all answered; no fix cycle makes it ready. After that call the run watches for late reviews and puts the PR back to a draft when a late review finds something, a check on the final head fails, or the head moves; a check that is not proven green by the end of the window also leaves the PR a draft. A PR that was already a draft is never made ready by the run. If the run ends before the final decision, the final decision holds, or the run cannot read the PR's draft and ready history, the PR stays a draft and the output reports `merge_guard: held` with the reason and the clear command, `gh pr ready <N> --repo <REPO>`, which marks it ready by hand. `--merge-guard off` leaves the PR untouched and prints "Remediation is unprotected: --merge-guard off." once. Limits: the guard has no compare-and-set (a push that lands between its read and the ready call is detected afterwards, not prevented); a same-direction toggle by a person during an uncertain call looks like the run's own; concurrent guard writers are unsupported; and a repository whose workflows skip drafts never reaches a CI proof and always holds, so `--merge-guard off` is its supported path. A draft is a workflow barrier, not a universal lock. Drafts and ready transitions change which reviews run. The owner's run of 2026-12-14 on a disposable PR observed, on this fork: Codex reviews a draft only when asked with `@codex review` and starts no new review at the ready call; CI runs on a draft and starts nothing at the ready call. Augment is not settled: of two draft PRs, one answered an `auggie review` comment within about 3 minutes and the other did not within 10 minutes and reviewed after the ready call. These are two PRs on one day. Not verified: Augment's draft behaviour, that a draft blocks a merge through the web button, the API, auto-merge or a merge queue, and what happens to an armed auto-merge when the PR is turned into a draft. Read `isDraft` to tell a draft from a ready PR: where a review is required the merge state reads `BLOCKED` for both.
 
-**Frozen head:** `--frozen-head` is for a pull request whose head must not change, such as a promotion or release pull request. Type it with `--monitor 3`, as the repo rule requires: `/sc:pr-submit --monitor 3 --frozen-head --head <branch> --base <branch>`. Before any step it caps the effective monitor at 1 (0 stays 0), forces `--conflict-max-tier` to 0 and skips the plan gate. The run still waits for the Augment and Codex reviews, verifies findings and records them in the run log (`finding_verified` and `route_decision`), and waits for CI only when the review outcome arms the CI wait (a run that ends proposed with verified findings does not), but it never edits, commits, pushes, replies, resolves, re-triggers a reviewer or toggles draft state. Its report says the head is frozen instead of asking "fix these? y/n". A fix goes in a separate pull request, or the candidate is dropped and a new commit is promoted. This is a rule the model follows, not a mechanical push block, and nothing records the flag for a resumed run, so type `--frozen-head` again with `--resume`. When Augment declines a very large pull request, one fallback review comment may still be posted; the head does not change.
+**Frozen head:** `--frozen-head` is for a pull request whose head must not change, such as a promotion or release pull request. Type it with `--monitor 3`, as the repo rule requires: `/sc:pr-submit --monitor 3 --frozen-head --head <branch> --base <branch>`. Before any step it caps the effective monitor at 1 (0 stays 0), forces `--conflict-max-tier` to 0 and skips the plan gate. The run still waits for the Augment and Codex reviews, verifies findings and records them in the run log (`finding_verified` and `route_decision`), and waits for CI only when the review outcome arms the CI wait (a run that ends proposed with verified findings does not), but it never edits, commits, pushes, replies, resolves, re-triggers a reviewer or toggles draft state. Its report says the head is frozen instead of asking "fix these? y/n". A fix goes in a separate pull request, or the candidate is dropped and a new commit is promoted. This is a rule the model follows, not a mechanical push block; the run log records the freeze, so `--resume` keeps it. When Augment declines a very large pull request, one fallback review comment may still be posted; the head does not change.
 
 **Examples (run in Claude Code, not a shell):**
 
diff --git a/docs/user-guide/flags.md b/docs/user-guide/flags.md
index 0123ce180..dc148c78e 100644
--- a/docs/user-guide/flags.md
+++ b/docs/user-guide/flags.md
@@ -219,7 +219,7 @@ Operations: `status`, `add <path>...`, `commit [<path>...]`, `branch [list | cre
 | `--max-rounds` | Remediation cycles | Number (default `4`, hard cap `6`) |
 | `--conflict-max-tier` | Highest merge-conflict tier permitted, subject to the monitor ceiling | `0` (default: detect and report only), `1` (also root `uv.lock` regeneration, opt-in), `2` (also initial intent-based text/tree resolution at monitor `3`) |
 | `--merge-guard` | Hold the PR as a draft from create or attach until the final decision, at monitor `3` only | `draft` (default), `off` |
-| `--frozen-head` | Review a PR whose head must not change: caps the effective monitor at `1` (`0` stays `0`), forces the conflict tier to `0` and skips the plan gate; no edit, commit, push, reply, resolve, re-trigger or draft change | Switch with no value (default off); type it with `--monitor 3`, and again with `--resume` |
+| `--frozen-head` | Review a PR whose head must not change: caps the effective monitor at `1` (`0` stays `0`), forces the conflict tier to `0` and skips the plan gate; no edit, commit, push, reply, resolve, re-trigger or draft change | Switch with no value (default off); type it with `--monitor 3`; the run log records the freeze, so `--resume` keeps it |
 | `--head` / `--base` / `--title` / `--body` | PR details | Branch names, text |
 
 The monitor ceiling and conflict cap are independent: monitor defaults to `3`, conflict cap to `0`. Raising the cap does not authorize Tier 3 resolution or bypass monitor limits; monitor `0` skips conflict handling entirely. Eligible Tier 1 cases at monitor `1` propose, at `2` leave a validated uncommitted merge, and at `3` may push. Tier 2 requires monitor `3`, cap `2`, at least two remaining rounds and at most eight text-conflict files, and runs only before the first review. Thus `--max-rounds 1` cannot fund Tier 2 resolution. Only one conflict cycle is allowed per run; late text conflicts halt. A conflict that first appears while the CI wait is running gets one more Tier 1 sync only when no conflict cycle started earlier in the run; it needs `--conflict-max-tier` of at least 1 at every monitor level (with the default cap of 0 it ends with `tier_above_cap`), and with a cap of at least 1 monitor 1 only proposes and monitor 2 only leaves a validated uncommitted merge, both only after a `clean` or `report_only` review, and only monitor 3 pushes; a late text (Tier 2) conflict halts.
diff --git a/src/superclaude/commands/pr-submit.md b/src/superclaude/commands/pr-submit.md
index 1087a6bbc..b4d9208f9 100644
--- a/src/superclaude/commands/pr-submit.md
+++ b/src/superclaude/commands/pr-submit.md
@@ -55,7 +55,7 @@ Explicit only — two activation paths:
 | `--pr <N>` | — | Attach to an existing PR instead of opening one. |
 | `--conflict-max-tier {0,1,2}` | 0 | Highest merge-conflict tier to act on: 0 (default) detect and report only; 1 also regenerate a conflicted root `uv.lock` (Tier 1, opt-in because `uv lock` can run the PR's build code); 2 also resolve text conflicts by stated intent (Tier 2, off by default). Tier 3 always halts at L3. Tier 1 halts before `uv lock` when the merged `pyproject.toml` declares `build-system.backend-path`, a non-empty `project.dynamic`, or a path or editable `[tool.uv.sources]` entry. Conflict resolution and validation run the project's build and test code, so run pr-submit only on PRs from collaborators you trust with your credentials. |
 | `--merge-guard {draft,off}` | draft | Effective only at `--monitor 3`. `draft` holds the PR as a draft from create or attach until the verified final decision, then marks it ready once (see "Merge guard"); `off` leaves the PR untouched and prints "Remediation is unprotected: --merge-guard off." once. |
-| `--frozen-head` | off | For a PR whose head must not change (a promotion or release PR). Takes no value. Before any wave it caps the effective `--monitor` at 1 (0 stays 0) and forces `--conflict-max-tier` to 0, and it skips the Wave 0 plan gate. The run still polls both reviewers, verifies and diagnoses findings, and waits for CI only when the review outcome arms the CI wait (a run that ends proposed with verified findings does not), but never edits, commits, pushes, replies, resolves, re-triggers a reviewer or toggles draft state; the report says the head is frozen and replaces "fix these? y/n". Type it with `--monitor 3` (the repo rule) and again with `--resume`. |
+| `--frozen-head` | off | For a PR whose head must not change (a promotion or release PR). Takes no value. Before any wave it caps the effective `--monitor` at 1 (0 stays 0) and forces `--conflict-max-tier` to 0, and it skips the Wave 0 plan gate. The run still polls both reviewers, verifies and diagnoses findings, and waits for CI only when the review outcome arms the CI wait (a run that ends proposed with verified findings does not), but never edits, commits, pushes, replies, resolves, re-triggers a reviewer or toggles draft state; the report says the head is frozen and replaces "fix these? y/n". Type it with `--monitor 3` (the repo rule); the run log records the freeze, so `--resume` keeps it. |
 | `--worktree <path>` | current folder | For a coordinator running for a branch that is checked out in another worktree of the same repository. The whole run (every git step, the validation commands, the plan gate and the script starts) acts on that folder. The head binding compares that folder's branch and commit with the pull request head and still halts with `pr_head_mismatch`. The run log and the output directory stay in the folder the command was started from. A path that is not a worktree of the same repository halts with `worktree_invalid`. Type it again with `--resume`. |
 | `--title` / `--body` | — | PR title / body. |
 | `--output-dir <dir>` | `.dev/pr-monitor/pr-<N>-<ts>/` | Run-log + artifacts dir. |
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
index 22cf47665..d4d53c2c8 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
@@ -239,7 +239,7 @@ Existing grounding rejects a null current line; it cannot authorize an automatic
 | `--resume <abs-run-log-path>` | No | Reconstruct state from JSONL (§12). |
 | `--conflict-max-tier {0,1,2}` | No (default 0) | Highest merge-conflict tier the skill may act on: 0 (default) detect and report only, 1 also regenerate a conflicted root `uv.lock` (Tier 1, opt-in because `uv lock` can run the PR's build code), 2 also resolve text conflicts by stated intent (Tier 2, off by default). Tier 3 never resolves. |
 | `--merge-guard {draft,off}` | No (default `draft`) | At L3, hold the PR as a draft from create or attach until the verified final checkpoint, then mark it ready once (`draft`); `off` leaves the PR untouched and prints "Remediation is unprotected: --merge-guard off." once. No effect below L3. |
-| `--frozen-head` | No (default off, takes no value) | The PR head must not change. It applies before Wave 0: the requested `--monitor` is capped at 1 and `--conflict-max-tier` is forced to 0, and the Wave 0 plan gate is skipped (see the Wave 0 frozen head bullet). The run never edits, commits, pushes, replies, resolves, re-triggers a reviewer or toggles draft state, and its end report says the head is frozen. Type it again with `--resume`: nothing in the run log records it. `--monitor 0` stays 0 (its create path is unchanged). |
+| `--frozen-head` | No (default off, takes no value) | The PR head must not change. It applies before Wave 0: the requested `--monitor` is capped at 1 and `--conflict-max-tier` is forced to 0, and the Wave 0 plan gate is skipped (see the Wave 0 frozen head bullet). The run never edits, commits, pushes, replies, resolves, re-triggers a reviewer or toggles draft state, and its end report says the head is frozen; the freeze is recorded in the run log by the `run_started` event field `frozen_head`, so `--resume` keeps it. `--monitor 0` stays 0 (its create path is unchanged). |
 | `--worktree <path>` | No (default: the current folder) | Run every git, make and uv step, the plan gate and the script starts in that linked worktree of the same repository, for a branch that is checked out there and not in the folder the command was started from. The head binding still compares that folder with the PR head. The run log and the output directory stay in the starting folder. Rules in `## Worktree binding (--worktree <path>)` below. Type it again with `--resume`: nothing in the run log records it. |
 
 **STOP** if `--monitor >= 1` and the PR cannot be confirmed on the resolved target repo (origin's
@@ -293,10 +293,11 @@ This section applies only when `--worktree <path>` is given. Without it, `WT` is
 | `auggie_review_invoked` | bool | Whether `/sc:auggie-review` was actually invoked (INV-R2 strict-once; at most once per PR). |
 | `fallback_round_counter` | int | The SEPARATE single-shot fallback counter (cap 1, independent of `round_counter`). |
 | `run_log_path` | string | The authoritative `monitor-run-<PR>.jsonl`. |
+| `frozen_head` | bool | Whether the run was frozen: typed this run, or recorded by an earlier run on the `run_started` event (the `rebuild_state` key of the same name). |
 
 The `status` enum is unchanged: `terminal_augment_no_response` means no configured reviewer (Augment, Codex) responded. When CI wait follows Augment `HALT_MAX_ROUNDS` or `TERMINAL_AUGMENT_NO_RESPONSE`, preserve that Augment status and report CI's observed outcome (including timeout or human-gate) alongside it in the summary. CI clean is not an Augment clean re-review.
 
-A `--frozen-head` run reports `status` and `run_log_path` like any other run. With verified findings it ends `proposed`, and the report says the head is frozen and the fixes belong elsewhere, never "fix these? y/n". `push_count`, `reply_count` and `applied_edits` are 0. The findings are read from the run log events `finding_verified` and `route_decision` at `run_log_path`, not from this block.
+A `--frozen-head` run reports `status` and `run_log_path` like any other run, and `frozen_head` is `true`. With verified findings it ends `proposed`, and the report says the head is frozen and the fixes belong elsewhere, never "fix these? y/n". `push_count`, `reply_count` and `applied_edits` are 0. The findings are read from the run log events `finding_verified` and `route_decision` at `run_log_path`, not from this block.
 
 ## Wave / Phase Structure (refs are LAZY-loaded per wave, never pre-loaded)
 
@@ -325,7 +326,7 @@ Wave 8b: (L3, guard on) disposition replies + final release + post-ready window
 - **Wave 0 head binding (L1+ only; L0 skips it):** after `gh pr create`, or on `--pr <N>` attach, read the PR head with `gh pr view <N> --repo "$REPO" --json headRefName,headRefOid,isCrossRepository` (a failed or unparsable read → HALT) and the checkout with `git branch --show-current` and `git rev-parse HEAD`. Require `superclaude.pr_submit.fsm.pr_head_ok(local_branch, local_sha, headRefName, headRefOid, isCrossRepository, allow_cross_repo=(ordinal < 3))`; a head on a fork is allowed only below L3, where nothing is pushed. False → HALT before Wave 1 with status `terminal_halted`, reason `pr_head_mismatch` (appended to the run-log when one exists), and tell the operator: "PR #<N>'s head `<headRefName>`@<headRefOid> does not match your checkout `<local_branch>`@<local_sha>. Do not close the PR. Check out `<headRefName>` and make it equal the PR head (push if you are ahead; `git pull --ff-only` if you are behind; this skill never rewrites a published branch), then re-run with `--pr <N>`." True → bind `HEAD_BRANCH := headRefName` and `pre_push_sha := headRefOid` for the whole run; every push targets `HEAD_BRANCH`, never the checkout's branch name. `--resume` repeats this binding against the live PR: when crash recovery finds a dangling `push_initiated`, check only the branch (`pr_branch_ok(local_branch, headRefName, isCrossRepository, allow_cross_repo=(ordinal < 3))` and `pr_branch_ok(<the record's target_branch>, headRefName, False)`), leave the SHA to `resolve_crash_window` (local HEAD may already be the fix commit), and set `pre_push_sha` from that record: its `target_sha` when the push landed (Branch A), its `pre_push_sha` when the push is re-driven (Branch B: skip the Wave 6 fix commit, set `target_sha` from the record, and the re-driven push first runs the Wave 6 pre-push head guard with the record's `pre_push_sha`; after Branch A, the guard's parent check stops the next push if local commits were made since the landed push); otherwise require the full `pr_head_ok` and set `pre_push_sha := headRefOid`. With `--worktree`, take the two checkout reads from `$WT` instead: `git -C "$WT" branch --show-current` and `git -C "$WT" rev-parse HEAD` (`## Worktree binding (--worktree <path>)`); the HALT message then names `$WT` where it names your checkout.
 - **Wave 0 conflict check (L1+ only; L0 skips it):** after the head binding, read `gh pr view <N> --repo "$REPO" --json baseRefName,mergeable,mergeStateStatus` (re-read an `UNKNOWN` up to 3 times, 10 s apart) and normalise it with `superclaude.pr_submit.conflicts.mergeability_hint`. Only `conflicting` or a persistent `unknown` loads `refs/conflict-mechanical.md` and runs `scripts/probe-merge.sh`; follow that ref to classify, print the plan before any edit, and route with `conflict_action(hook="wave0")` (Tier 3 at L3 halts here: `terminal_halted`, reason `conflict_tier3`, nothing touched). Any other hint is Tier 0: report "<N> commits behind, no conflicts" (or the `BLOCKED` reason) and continue; no ref is loaded.
 - **Wave 0 merge-guard hook (every ordinal, both modes):** on `--resume`, or when the run log already holds guard events (`draft_guard_requested` or `draft_guard_settled`), load `refs/merge-guard.md` (Exit report and Resume) before Wave 1 and before any edit, release or re-trigger, and follow its Resume rows, so a PR left held by an earlier run is reported, or its post-ready window reopened, first. At L3 with `--merge-guard off`, print "Remediation is unprotected: --merge-guard off." once and make no draft-state call.
-- **Wave 0 frozen head (`--frozen-head`; the clamp applies before any wave, so apply it before the Wave 0 bullets above run):** when the flag is set, cap the requested ordinal at 1 and force `--conflict-max-tier` to 0 first (level 0 stays 0), and use those clamped values for every ordinal and conflict-tier test in this skill and its refs. The plan gate bullet above is skipped, because the commits of a promotion were gated when they entered the development branch; without this skip a refusal would stop the run with `plan_gate_refused` for a person to decide. At the clamped level 1 the run arms, polls both reviewers, classifies, verifies, diagnoses with `/sc:troubleshoot` and reports. It waits for CI only when the review outcome arms Wave 8 (`should_arm_ci_wait`), so a run that ends `proposed` with verified findings does not wait for CI, and a pull request that still conflicts skips the wait with `pr_conflicting`. A requested `--monitor 0` stays 0: it opens the PR and returns, with no arming, polling or CI wait. The run makes no edit, commit, push, reply, resolve, re-trigger, draft change or conflict merge. Its end report says the head is frozen and the fixes belong in a separate pull request or a new commit on the source branch; it replaces the level-1 "fix these? y/n" offer of Wave 4, and the findings stay in the run log (`finding_verified`, `route_decision`). When Augment declines a very large pull request, the Wave 6b fallback review (L1+) still runs at the clamped level, passes `--no-remediation-offer` and posts one review comment; the head does not change, and this run acts on no remediation offer. Type `--frozen-head` again with `--resume`.
+- **Wave 0 frozen head (`--frozen-head`; the clamp applies before any wave, so apply it before the Wave 0 bullets above run):** when the flag is set, cap the requested ordinal at 1 and force `--conflict-max-tier` to 0 first (level 0 stays 0), and use those clamped values for every ordinal and conflict-tier test in this skill and its refs. The plan gate bullet above is skipped, because the commits of a promotion were gated when they entered the development branch; without this skip a refusal would stop the run with `plan_gate_refused` for a person to decide. At the clamped level 1 the run arms, polls both reviewers, classifies, verifies, diagnoses with `/sc:troubleshoot` and reports. It waits for CI only when the review outcome arms Wave 8 (`should_arm_ci_wait`), so a run that ends `proposed` with verified findings does not wait for CI, and a pull request that still conflicts skips the wait with `pr_conflicting`. A requested `--monitor 0` stays 0: it opens the PR and returns, with no arming, polling or CI wait. The run makes no edit, commit, push, reply, resolve, re-trigger, draft change or conflict merge. Its end report says the head is frozen and the fixes belong in a separate pull request or a new commit on the source branch; it replaces the level-1 "fix these? y/n" offer of Wave 4, and the findings stay in the run log (`finding_verified`, `route_decision`). When Augment declines a very large pull request, the Wave 6b fallback review (L1+) still runs at the clamped level, passes `--no-remediation-offer` and posts one review comment; the head does not change, and this run acts on no remediation offer. Recording: when the run log is opened, the run appends `run_started` with `frozen_head: true` as its first event (a frozen run at `--monitor 0` opens no log and has nothing to resume). Resume: on `--resume` the run reads `rebuild_state()["frozen_head"]` before Wave 0 and treats the run as frozen when that value or the typed flag says so.
 - **Wave 1 (L1+):** load the contract via `superclaude.pr_submit.DetectionContract.for_arming()` — prefers an optional operator-local override (gitignored `.dev/pr-monitor/detection-contract.locked.md`) and falls back to the SHIPPED `refs/detection-contract.md` (baked `augmentcode[bot]` / `augmentcode` defaults). A missing or unlocked override is not a halt; the contract also carries the Codex identities (`codex_bot_login`, `codex_app_slug`) and `codex_retrigger_phrase`, and Codex is disabled only when both Codex identities are blank (it stays on while either remains). Initialize the output-dir and the baseline and open the run log (at L3 with the guard on it is already open from Wave 0: continue that log, never create or truncate it), then enter the **attended poll loop** (above) with `scripts/poll-augment-review.sh` (interval ≥30s, timeout default 600s; the one snapshot serves both reviewers); each JSON line passes the snapshot gate before any FSM outcome; incomplete evidence keeps polling. Record `reviewer_absent{reviewer}` for a reviewer the merge settles as absent, and `reviewer_incomplete{reviewer, phase: "initial"}` for a present reviewer that did not complete by `--timeout` while the other's result was used. Every event that concerns one reviewer carries a `reviewer` field (`"augment"` or `"codex"`; a missing field means `augment`): `poll_result` (with the per-reviewer wait outcomes), `review_detected`, `findings_normalized`, `finding_verified`, `finding_unverified`, `route_decision`, `reply_posted`, `thread_resolved`, `rereview_requested`. On `--resume`, read `rebuild_state()["absent_reviewers"]` and keep those reviewers absent. Arm exactly once at L1+ (T-109); never at L0 (T-110). `--monitor 0` remains no-monitor. **C-initial (L3, Tier 2, only when Wave 0 planned it under `--conflict-max-tier 2`):** after arming and before the first review poll, load `refs/conflict-intent.md` and run the Tier 2 merge cycle of `refs/conflict-mechanical.md` through `transition(S2_CLASSIFY, "conflicting")`; its S5 wait is the run's first review wait.
 - **Wave 1 initial triggers (L3 with `--merge-guard draft` only):** load `refs/merge-guard.md` (Engage). Right after `baseline_captured`, post one trigger per configured reviewer stream whose probe row allows it, each with `scripts/retrigger-review.sh` and the stream's trigger phrase, and right after each successful post append `rereview_requested{cycle_id:"run", reviewer, timestamp}`. The `rebuild_state` count skips cycle `run`, so `rereview_request_count` is unchanged; a recorded trigger is not posted again on a second pass.
 - **Wave 2:** load `refs/severity-routing.md`; use only the snapshot gate's `actionable_finding_comments` → `finding_from_comment` → `remap_severity(finding)` → `route(finding)` results from `superclaude.pr_submit` (Augment's and, for Codex, `codex_finding_comments` → the same three calls; a Codex P0/P1/P2/P3 badge is its severity hint, a missing or malformed badge is the Medium fail-safe), then map the remapped tier to its troubleshoot route (Medium → `--fix`; High/Critical → `--depth deep --fix`; Low/Nit → report-only). NEVER emit `--depth quick --fix`. Group the merged findings with `dedup_groups(findings)` (same path and line, `original_line` when the line is null): a **dedup group routes at its members' highest remapped tier**; every member keeps its own finding, verdict and thread.
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md
index 8e455f133..4c8afc1f6 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md
@@ -105,6 +105,8 @@ merge-guard events (`draft_guard_requested`, `draft_guard_settled`):
 `reviewer_incomplete`, `sync_started`, `sync_concluded`, `draft_guard_requested`,
 `draft_guard_settled`.
 
+`run_started` may carry `frozen_head: true` (a frozen run, issue 1388); `rebuild_state` folds it one way into its `frozen_head` key.
+
 Each line carries `schema_version`, a unique+monotonic `event_id`, `event_type`, `timestamp`,
 `run_id`, `pr{repo,number,url,base,head}`, `state_before`, `state_after`,
 `round_index`/`round_counter`, and `payload`.
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
index 1551f51cd..d29e2463c 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
@@ -98,6 +98,8 @@ is capped at 1 (0 stays 0) and the conflict tier is forced to 0, so the table is
 arms, verifies and diagnoses, and makes no edit, commit, push, reply, resolve, re-trigger or draft
 change. The plan gate is skipped. At the L1 ceiling the frozen report replaces the "fix these? y/n"
 offer of `PROPOSED`: it says the head is frozen and that the fixes belong in a separate pull request.
+The freeze adds no state or event type: it rides on the `run_started` field `frozen_head`, which
+`rebuild_state` reads, so a resumed run stays frozen.
 
 ### 5.2a L2 ceiling behavior — `S3_FIXING → S7_VALIDATING → S4'_HALT_BEFORE_PUSH`
 
diff --git a/tests/pr_submit/test_merge_guard_protocol.py b/tests/pr_submit/test_merge_guard_protocol.py
index 865f32c33..5a22b962a 100644
--- a/tests/pr_submit/test_merge_guard_protocol.py
+++ b/tests/pr_submit/test_merge_guard_protocol.py
@@ -1078,7 +1078,7 @@ def test_the_user_guides_document_the_frozen_head_flag():
     assert "Its report says the head is frozen" in commands
     assert "A fix goes in a separate pull request" in commands
     assert "a rule the model follows, not a mechanical push block" in commands
-    assert "type `--frozen-head` again with `--resume`" in commands
+    assert "the run log records the freeze, so `--resume` keeps it" in commands
     row = next(
         line for line in flags.splitlines() if line.startswith("| `--frozen-head`")
     )
@@ -1094,6 +1094,16 @@ def test_the_user_guides_document_the_frozen_head_flag():
     assert names.index("`--frozen-head`") == names.index("`--merge-guard`") + 1
 
 
+def test_the_flags_row_for_frozen_head_keeps_its_resume_monitor_and_no_value_tokens():
+    """Issue 1388: the row still names `--resume`, `--monitor 3` and `no value` (it now says the freeze
+    survives `--resume`)."""
+    flags = (GUIDES / "flags.md").read_text(encoding="utf-8")
+    row = next(
+        line for line in flags.splitlines() if line.startswith("| `--frozen-head`")
+    )
+    assert "no value" in row and "`--monitor 3`" in row and "`--resume`" in row
+
+
 # --- resume row 4 branches on the held cycle's push kind (review finding) ----------
 
 
diff --git a/tests/pr_submit/test_static_grep.py b/tests/pr_submit/test_static_grep.py
index ab81ee633..01622fb69 100644
--- a/tests/pr_submit/test_static_grep.py
+++ b/tests/pr_submit/test_static_grep.py
@@ -1030,3 +1030,59 @@ def test_the_frozen_will_not_line_says_the_checkout_may_be_rebased_at_level_0():
         "the local checkout may be rebased at level 0; the pull request head is not"
         in line
     )
+
+
+# Issue 1388 (CR-02): the freeze is recorded on `run_started`, so a resumed run stays frozen and no text
+# tells a person to type the flag again for `--resume` (the `--worktree` flag still has no record).
+def test_the_required_input_row_says_the_freeze_is_recorded_in_the_run_log():
+    row = _skill_line("| `--frozen-head` |")
+    assert (
+        "the freeze is recorded in the run log by the `run_started` event field "
+        "`frozen_head`"
+    ) in row
+    assert "Type it again with `--resume`: nothing in the run log records it" not in row
+
+
+def test_the_frozen_bullet_records_the_freeze_and_reads_it_back_on_resume():
+    bullet = _skill_line("- **Wave 0 frozen head")
+    assert not bullet.endswith("Type `--frozen-head` again with `--resume`.")
+    assert "appends `run_started` with `frozen_head: true` as its first event" in bullet
+    assert 'reads `rebuild_state()["frozen_head"]` before Wave 0' in bullet
+    assert (
+        "treats the run as frozen when that value or the typed flag says so" in bullet
+    )
+
+
+def test_the_output_contract_has_a_frozen_head_row():
+    assert _skill_line("| `frozen_head` |").count("|") >= 4
+
+
+def test_no_command_or_guide_text_tells_a_person_to_retype_the_flag_for_resume():
+    command = (REPO_ROOT / "src/superclaude/commands/pr-submit.md").read_text(
+        encoding="utf-8"
+    )
+    row = next(
+        ln for ln in command.splitlines() if ln.startswith("| `--frozen-head` |")
+    )
+    assert "again with `--resume`" not in row
+    guides = REPO_ROOT / "docs" / "user-guide"
+    commands = " ".join((guides / "commands.md").read_text(encoding="utf-8").split())
+    assert "type `--frozen-head` again with `--resume`" not in commands
+    flags = (guides / "flags.md").read_text(encoding="utf-8")
+    flags_row = next(
+        ln for ln in flags.splitlines() if ln.startswith("| `--frozen-head`")
+    )
+    assert "and again with `--resume`" not in flags_row
+
+
+def test_the_worktree_flag_still_tells_a_person_to_type_it_again_with_resume():
+    # Preservation: `--worktree` has no record, so its resume instruction stays.
+    command = (REPO_ROOT / "src/superclaude/commands/pr-submit.md").read_text(
+        encoding="utf-8"
+    )
+    assert (
+        "- `--worktree <path>`, when typed (type it again with `--resume`)." in command
+    )
+    assert "Type it again with `--resume`: nothing in the run log records it" in (
+        _skill_line("| `--worktree <path>` |")
+    )

--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t13-before.log
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.3.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.3.0
collected 124 items

tests/pr_submit/test_static_grep.py .................................... [ 29%]
.FFFF.                                                                   [ 33%]
tests/pr_submit/test_merge_guard_protocol.py ........................... [ 55%]
..........................................F............                  [100%]

=================================== FAILURES ===================================
E   AssertionError: assert 'the freeze is recorded in the run log by the `run_started` event field `frozen_head`' in '| `--frozen-head` | No (default off, takes no value) | The PR head must not change. It applies before Wave 0: the req...e it again with `--resume`: nothing in the run log records it. `--monitor 0` stays 0 (its create path is unchanged). |'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_static_grep.py:1039: AssertionError: assert 'the freeze is recorded in the run log by the `run_started` event field `frozen_head`' in '| `--frozen-head` | No (default off, takes no value) | The PR head must not change. It applies before Wave 0: the req...e it again with `--resume`: nothing in the run log records it. `--monitor 0` stays 0 (its create path is unchanged). |'
E   AssertionError: assert not True
     +  where True = <built-in method endswith of str object at 0x5a4ca811cbe0>('Type `--frozen-head` again with `--resume`.')
     +    where <built-in method endswith of str object at 0x5a4ca811cbe0> = '- **Wave 0 frozen head (`--frozen-head`; the clamp applies before any wave, so apply it before the Wave 0 bullets abo...ment; the head does not change, and this run acts on no remediation offer. Type `--frozen-head` again with `--resume`.'.endswith
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_static_grep.py:1048: AssertionError: assert not True
E   StopIteration
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_static_grep.py:964: StopIteration
E   AssertionError: assert 'again with `--resume`' not in '| `--frozen...--resume`. |'
      
      'again with `--resume`' is contained here:
        rule) and again with `--resume`. |
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_static_grep.py:1067: AssertionError: assert 'again with `--resume`' not in '| `--frozen...--resume`. |'
E   AssertionError: assert 'the run log records the freeze, so `--resume` keeps it' in '# SC Commands Reference <!-- markdownlint-disable MD040 MD051 --> **IronClaude command reference** > This file serves...x state machine): see `docs/guides/reflect-cli-tools-guide.md`. --- *This document is updated as the project evolves.*'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_merge_guard_protocol.py:1081: AssertionError: assert 'the run log records the freeze, so `--resume` keeps it' in '# SC Commands Reference <!-- markdownlint-disable MD040 MD051 --> **IronClaude command reference** > This file serves...x state machine): see `docs/guides/reflect-cli-tools-guide.md`. --- *This document is updated as the project evolves.*'
=========================== short test summary info ============================
FAILED tests/pr_submit/test_static_grep.py::test_the_required_input_row_says_the_freeze_is_recorded_in_the_run_log
FAILED tests/pr_submit/test_static_grep.py::test_the_frozen_bullet_records_the_freeze_and_reads_it_back_on_resume
FAILED tests/pr_submit/test_static_grep.py::test_the_output_contract_has_a_frozen_head_row
FAILED tests/pr_submit/test_static_grep.py::test_no_command_or_guide_text_tells_a_person_to_retype_the_flag_for_resume
FAILED tests/pr_submit/test_merge_guard_protocol.py::test_the_user_guides_document_the_frozen_head_flag
======================== 5 failed, 119 passed in 1.12s =========================


--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t13-after.log
tests/docs/test_retired_docs_absent.py ..                                [ 99%]
tests/docs/test_tavily_doc_alignment.py .....                            [ 99%]
tests/docs/test_watcher_docs_wording.py .......                          [ 99%]
tests/docs/test_watcher_runbook_unified.py ........                      [100%]

================= 4267 passed, 27 skipped in 78.20s (0:01:18) ==================
✅ All components in sync.

Codegraph context
index_state: fresh
checked_at: 2026-12-15T08:37:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep floor): text-only task. Tests that read the edited files: tests/pr_submit/test_static_grep.py (new pins; test_tn50 bans git/gh tokens in state-machine.md and loop-guard.md, which the new sentences respect), tests/pr_submit/test_merge_guard_protocol.py (test_the_user_guides_document_the_frozen_head_flag, pin of the removed commands.md wording replaced by the new sentence; the flags.md row tokens `--resume`, `--monitor 3`, `no value` are kept and pinned by a new preservation test), tests/skills/test_worker_contract.py. `make sync-dev` and `make verify-sync` ran: "All components in sync"; the .claude mirror is gitignored and no .claude path is staged. t13-after.log is the run of tests/pr_submit, tests/skills/test_worker_contract.py and tests/docs plus verify-sync: 4267 passed, 27 skipped; neighbouring suites that mention the user guides (710 tests) also pass. The --worktree sentences are unchanged and a preservation test pins them. The recording and resume instructions describe the run_log.py key and RunConfig.recorded_frozen_head added by Tasks 11 and 12.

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
