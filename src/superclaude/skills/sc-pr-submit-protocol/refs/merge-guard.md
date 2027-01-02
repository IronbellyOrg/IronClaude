# Merge Guard (MG) — hold the PR as a draft from create or attach until the verified final checkpoint (issues #375, #1047)

> Every shell call that names the repository starts with the Repository lines of `SKILL.md`, section Branch name commands.

This ref is the protocol for the **merge guard**. At `--monitor 3` the PR is a draft from the moment the run creates it (or attaches to it) until one final decision marks it ready. The main
conditions are: auto-merge is off, the checks passed on the final head (or the repository has no CI workflows), that head is the one
the run pushed, no push is unconfirmed, and no review thread is unanswered or holds a confirmed finding still to be resolved. A review
that is still missing (unanswered, a re-review pending, or a security review pending or not observable) is named and does not hold the
pull request. While it is a draft, reviews, fixes, pushes, replies and the CI wait all happen on a PR that cannot be merged by mistake. A
draft is a workflow barrier, not a universal lock: whether every repository treats a draft as non-mergeable is unverified. Every failure,
override, crash, resume and exit path leaves the PR in a known, reported state. The skill never merges and never enables auto-merge.

> **NOTE (split of duties, NFR-6).** The deterministic core **DECIDES** and this skill **PERFORMS**,
> the same split as the push triad and the re-trigger. The decisions are the functions of
> `superclaude.pr_submit.merge_guard` (`engage_decision`, `checkpoint_decision`,
> `final_release_decision`, `post_ready_outcome`, `post_ready_decision`, `resume_decision`,
> `classify_toggles`, `guard_status`, `fix_cycle_id`, `next_cycle_number`, `pending_requests`,
> `held_cycle_published`); the folded state is `rebuild_state()["draft_guard"]` of the run log. All
> GitHub I/O is `scripts/set-draft-state.sh`. The guard phases (`engage_pending`, `held`,
> `release_pending`, `released`, `disabled`) are fold values, not `MonitorState` members: the guard adds
> no state, no transition and no counter to the state machine.

## 1. The five steps of every mutation

Every draft or ready change runs the same five steps, in order:

1. **Read** with the script (live state, head, timeline count).
2. **Decide** with the core function for the moment (Engage, Checkpoint, Final release, Post-ready window
   or Resume).
3. **Request**: append `draft_guard_requested` to the run log (the append is fsynced) **before** the call.
4. **Mutate** with the script.
5. **Settle**: append `draft_guard_settled` with the outcome.

The script is the only place that talks to GitHub:

```bash
scripts/set-draft-state.sh --pr <N> --repo "${REPO:?}" --read
scripts/set-draft-state.sh --pr <N> --repo "${REPO:?}" --to draft
scripts/set-draft-state.sh --pr <N> --repo "${REPO:?}" --to ready --expect-head <sha>
```

Each call prints one JSON line. `--read` gives `ok`, `state`, `isDraft`, `headRefOid`,
`autoMergeRequest`, `transitions`, `complete`, `error`, `error_class` and `detail`; `--to` gives `ok`,
`state`, `isDraft`, `headRefOid`, `changed`, `error` (`not_open`, `read_failed`, `mutation_failed` or
`verify_failed`), `error_class`, `detail` and `head_matches`. `error_class` is `rate_limited`,
`permission`, `auth`, `not_found` or `unknown` (null when `ok` is true) and `detail` is the first 300
characters of what the failed call printed. `head_matches` is `true` or `false` after a mutation or a
`changed: false` answer when `--expect-head` was passed, and null otherwise; `false` keeps `ok` true
because the state was reached. The script is idempotent: a PR already in the target state answers
`changed: false`, so a retry or a resume re-issue is safe. A non-zero answer never proves the call did
not apply; `mutation_failed` and `verify_failed` stay unknown until a `--read` reconcile. Build the
`GuardRead` of the core from the `--read` line.

| Event | Fields |
|---|---|
| `draft_guard_requested` | `run_id`, `cycle_id`, `to` (`draft` or `ready`), `idempotency_key`, `timestamp`; the first request of the run also carries `timeline_baseline` (the `transitions` of the read), `original_is_draft` (the `isDraft` of the read, or false for a PR this run created) and `expected_head` (the `headRefOid` of the read); every request of the whole-run guard also carries `purpose` (`created_draft`, `attach`, `final` or `post_ready`); every ready request of the final release, the D-RETRY retry included, carries `purpose` `final`, `watermark` (the UTC time of the first ready request) and `deadline` (the watermark plus `--timeout`, as an absolute UTC time) |
| `draft_guard_settled` | `run_id`, `cycle_id`, `to`, `idempotency_key`, `outcome` (`confirmed`, `failed` or `skipped`), `changed`, `cause`; a skip that has no request also carries `original_is_draft` |

The `idempotency_key` is `guard:<run_id>:<cycle_id>:<to>:a<k>`, where `k` is 1 plus the number of
earlier requests with the same cycle and direction, so a retry is its own request. With the reserved
cycle `run`, `k` counts every earlier request of that direction: the create is `draft:a1` and a first
re-draft is `draft:a2`.

## 2. Engage (create or attach, Wave 0)

The guard engages once per run, at the start: when the run creates the PR (`--draft` at create) or when
it attaches to an existing PR with `--pr <N>`. It never runs for a conflict-merge cycle (`sync-` and
`conflict-` ids) and never below ordinal 3 or with `--merge-guard off`; the core returns `NOOP` for
those, with reason `ordinal`, `mode_off` or `conflict_cycle`. The guard's own cycle id is the reserved
`run`; no fix cycle engages again, and a guard held under `run` never rebinds.

**Cycle ids (the single place they are minted).** This section is the one place where a cycle id is
minted: the per-cycle bullets of the skill call `fix_cycle_id(kind, next_cycle_number(<run-log events>, kind))`
once per cycle, with kind `fix` for a review-fix cycle and kind `ci` for a CI-fix cycle (ids `fix-<n>`
and `ci-<n>`), and use that id unchanged as the `cycle_id` of `push_decision`, `push_initiated`,
`push_completed` and `rereview_requested` of that cycle. These ids label events only: the guard's
requests and settles use `run`. The string `run` is reserved and never minted, and the count of
`rereview_requested` events skips it.

**Create path (level 3, `--merge-guard draft`).** In this order:

1. The existing preflight, repo resolution and the plan gate.
2. Create the PR as a draft (`--draft`), and verify that the returned URL names the resolved repo. A
   misrouted URL halts as before.
3. Open the run log (`RunLog` on the new PR number) and mint `run_id` once. Wave 1 continues this log.
4. One `--read`. It must show `ok`, `OPEN`, a draft, `complete` and an integer `transitions`. An
   unreadable read is retried 3 times, 5 seconds apart; if it stays unreadable the run halts with
   `terminal_halted` reason `draft_guard_unavailable` before any edit, and the message names
   `--merge-guard off` and prints the clear command. The request is never written with a null baseline.
5. Append `draft_guard_requested` (cycle `run`, `to` `draft`, `purpose` `created_draft`,
   `original_is_draft` false, `timeline_baseline`, `expected_head`), then `draft_guard_settled` with
   outcome `confirmed`, `changed: false`, cause `created_draft`. The fold now says phase `held`,
   owned. Print the clear command once.
6. The head binding of the skill and the conflict check run next. The binding's head becomes the
   pre-push SHA; if it differs from the logged `expected_head` the run halts with `terminal_halted`
   reason `pr_head_mismatch`.
7. A failed `--draft` create halts with reason `draft_guard_unavailable` and is never retried without
   `--draft`. A lost create response is resolved by looking the PR up by its branch
   with one shell call: `REPO="$(git remote get-url origin | sed -E 's#^ssh://[^/]+/##; s#^git@[^:]+:##; s#^https?://[^/]+/##; s#\.git$##')" && [[ "$REPO" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ && ! "/$REPO/" =~ /[.][.]?/ ]] || REPO= && HEAD_BRANCH="$(git branch --show-current)" && gh pr list --repo "${REPO:?}" --head "${HEAD_BRANCH:?}" --state all` (with `--head`, the branch name is read from a file, as the create block does; with `--worktree`, the branch read runs in the checked folder), never by creating again. A draft found that
   way with no guard record in any log is human-owned: the next attach skips it and it is never marked
   ready.

**Attach path (`--pr <N>`, level 3, guard on).** The engage is the first step once the PR number is
known, before the plan gate, so the PR is mergeable only for the attach itself. Open the log, read, then
decide with `engage_decision(mode=..., ordinal=..., cycle_id=..., guard=..., read=...)` (the decision
functions take keyword arguments only) where `guard` is the folded state and `cycle_id` is `run`. Act on
the answer:

| Action | What to do |
|---|---|
| `ENGAGE` | Request `draft` (with `timeline_baseline`, `original_is_draft`, `expected_head` and `purpose` `attach` on the first request of the run), run `--to draft`, settle `confirmed` (`changed` as printed). The phase is now `held`. Print the clear command once. When the decision notes carry `auto_merge_armed`, add that auto-merge is armed to the report. |
| `SKIP_ALREADY_DRAFT` | The PR was a draft before this run: settle `skipped` with cause `already_draft` (carrying `original_is_draft: true`), never mutate, and keep going. The phase is `disabled`, the PR is human-owned and is never marked ready, and the report says `off`. |
| `SKIP_USER_OVERRIDE` | Settle `skipped` with cause `user_override`; no more draft calls this run; keep going and report `user_override`. |
| `RETRY_RELEASE` | A ready call is still pending and the draft is owned: it means re-run `final_release_decision` on fresh evidence, so the ready call is reached only through the Final release section. |
| `REBIND` | Old logs only: the guard is held under a per-cycle id and a later cycle reuses the draft (reason `cycle_rebound`): settle `confirmed` with `changed: false`, cause `cycle_rebound`, the new `cycle_id` and no request, so the held guard follows the new cycle. A guard held under `run` never rebinds; it answers `NOOP` with reason `already_held`. Nothing is mutated. |
| `HOLD` | Ownership is unproven, or a post-ready re-draft is pending: do not mutate, keep going and report `unavailable`. |
| `HALT_PR_NOT_OPEN` | Halt `terminal_halted` with reason `pr_not_open`; push nothing. |
| `HALT_UNAVAILABLE` | Halt before any edit: see below. |
| `NOOP` | Nothing to do (already held, finalized, disabled or inert). |

**Engage failure.** An engage failure, and an unreadable timeline at engage (reason `read_failed` or
`timeline_unreadable`), halt with `terminal_halted` reason `draft_guard_unavailable` before any edit.
A failed `--to draft` is settled `failed` first. The message names `--merge-guard off` as the way to
run without the guard and prints the clear command. No retry is made at engage.

**Crash windows.**

| Crash point | What exists | What the next run does |
|---|---|---|
| After create, before the log is opened or before the request | A draft PR with no guard record | Attach treats it as human-owned and never marks it ready. The report names the PR and prints the clear command with "if this run created PR #N, mark it ready by hand after checking it". |
| Request written, no settle | A dangling `created_draft` request | `--resume` reconciles it: a live draft and no transition since the baseline settle `confirmed`, `changed: false`, so the fold is `held`, owned. |
| After the settle | Normal | Resume continues. |

**Levels 0 to 2 and `--merge-guard off`.** No `--draft`, no initial trigger, no
`set-draft-state.sh --to` call; the create command is the one the run used before the guard.

**The clear command.** Print it once, when the engage settles `confirmed`, and again in every held
report (section 6), with `<N>` and the checked owner/name filled in (never a variable: the person's shell has no such variable):

```bash
gh pr ready <N> --repo <checked-owner/name>
```

**Initial review triggers (Wave 1, right after the poll baseline is captured).** For every configured
reviewer stream whose probe row `draft_trigger` is not `no` (section 8) and that has no
`rereview_requested` event of cycle `run` yet in the run log (the same pairing the S5a re-trigger of
`refs/review-retrigger.md` uses), post the stream's trigger phrase with
`scripts/retrigger-review.sh`, and right after each successful post append `rereview_requested` with
`cycle_id` `run`. Posting is post, then append: a crash between the two can post one trigger twice;
exactly-once is not promised. A recorded trigger of cycle `run` is not posted again on a second pass. The phrase is passed only as the read `"${PHRASE:?}"` (`refs/review-retrigger.md`): written to a file by the Write tool, never typed into the command.
A stream whose row is `no` gets no trigger; if its review never arrives the run ends
`terminal_augment_no_response` or `terminal_timeout`. `terminal_augment_no_response` reaches the Final
release, which releases; `terminal_timeout` never reaches a clean CI, so the draft stays held.

## 3. Pre-push (Wave 6, at the pre-push head guard step, before `push_decision`)

Read with the script. The PR must show `OPEN`; otherwise halt `terminal_halted` with reason
`pr_not_open`, push nothing, and report the local commit `<target_sha>` that holds the fixes. This
read applies whatever the guard phase is, including `disabled`, and at every ordinal that reaches the
push. It comes in addition to the head check of the pre-push head guard, never in place of it. The
same open check also runs without the guard (`--merge-guard off`), through the Wave 6 open check of
`SKILL.md`, which reads the head branch on origin as well, and step 10(d) of
`refs/conflict-mechanical.md` runs it before a sync push. After the pre-push check comes the
checkpoint of section 4.

## 4. Checkpoint, final release and post-ready window

### Checkpoint (hold, never release)

Four sites, each: read, decide with
`checkpoint_decision(mode=..., ordinal=..., guard=..., read=...)`, act: (1) the end of Wave 3; (2) the
Wave 6 pre-push head guard, after the OPEN check; (3) right after every `push_completed`, a sync push
included; (4) the start of the Wave 8 CI wait. A checkpoint never marks the PR ready. The per-cycle
bullets only mint ids and run these checkpoints; they never call the engage decision while the guard is
held. After a push the order is checkpoint, reply and resolve, then the S5a re-trigger, so re-trigger
comments go out while the PR is a draft.

| Action | What to do |
|---|---|
| `NOOP` | Continue (`held_ok`, or nothing is held). |
| `HOLD` | The reason is `read_failed`, `timeline_unreadable` or `guard_unsettled`: continue the run and record that no release is possible until a later read is clean. The final decision re-reads and decides again. |
| `SKIP_USER_OVERRIDE` | Settle `skipped` with cause `user_override`; no more draft or ready calls this run; keep working and report `user_override`. |
| `HALT_PR_NOT_OPEN` | Halt `terminal_halted` with reason `pr_not_open`; report the local commit if one exists. |

### Final release (the only place a ready call is made)

This section is the only place where the skill makes a ready call. It is entered whenever the run has
reached the CI wait with CI clean on the newest commit and the Wave 8a `mergeable` re-read done and not
conflicting, whatever the review end was: clean, report-only, the round cap or no review response. The
ends that never reach a clean CI (a human halt, a timeout, a halt before the push, a proposed-only run, a
conflict, failing CI) never reach it, so the draft stays held.

1. **Disposition replies (Wave 8b).** Only when the phase is `held` and the run owns the draft. Every
   monitored bot finding thread of this run that has no reply gets one: a fixed verified finding cites
   the fix SHA; a Low or Nit finding gets "not changed: Low/Nit, report-only"; an unverified finding
   gets "not established: <what was checked>" and never "fixed". Then the thread is resolved, except a
   verified Medium-or-higher finding that was not fixed, which stays open and counts as a blocking
   thread. The one exception is a finding about lines the pull request did not change: compare the
   thread's path, its line and the code its body points at with the added or changed lines of the PR
   diff (`git diff` against the base; unchanged context lines inside a hunk are not changed lines, but
   lines the PR deleted are its own: a finding on a deleted line, or on the context line next to a
   deletion, holds like one on an added line; `in_diff` is not used because nothing sets it for a
   thread). Such a
   finding gets a reply naming its path and line and an issue that tracks it (an existing one found with
   the search text written to `<query-file>` with the Write tool, then `jq -Rse 'test("\\S")' <query-file> >/dev/null && QUERY="$(jq -Rsr 'rtrimstr("\n")' <query-file>)" && gh issue list --repo "${REPO:?}" --search "${QUERY:?}"`, else one filed with `/sc:issue --create`), and is resolved
   like any other answered thread, so it does not hold; a finding the router lowered for being out of
   lines counts at the lowered tier (one down, or Low for architecture, layering and coupling findings)
   and a Low finding is report-only. A finding on the PR's own changed lines stays open and holds, also
   at the round cap, so a cap or a missing review releases only when every finding left is Low,
   unverified or out of lines; print one line: `Held: a verified <severity> finding on this PR's own
   lines was neither fixed nor answered: <thread link>`. Replies and resolves are idempotent through the
   replied and resolved ids of the run log. Threads written by people are never findings and never gate;
   they are listed in the report.
2. **Evidence.** Build `FinalEvidence` and take one live `--read`. Each fact comes from the run log or
   the live read at this moment; a fact that cannot be computed stays unknown and holds the release:

   | Fact | Source and rule |
   |---|---|
   | `reviews_unanswered` | Per configured stream, 1 when a review was started (an initial trigger, a re-trigger or an observed automatic review) and the latest poll shows no completion attributed after the latest start for the same head; a stream marked absent counts 0 until activity newer than its absent record appears. It never holds; the note is `review_unanswered`, and the `reviews_missing` line names the streams counted here. |
   | `rereview_pending` | A re-trigger of a pushed cycle for a present reviewer with no later attributed review. It never holds and is named in the note. |
   | `threads_blocking` | A verified finding routed to a fix whose thread is not resolved. |
   | `threads_unanswered` | A bot finding root with no reply (0 after the disposition replies unless a reply failed), or, if larger, the open count that `fresh_poll_evidence` returns for the fresh poll of the `security_review` row (its `open_bot_threads`): a bot thread counts unless it is resolved and this run recorded resolving it (the run log's `resolved_thread_ids`), because `isResolved` alone is not trusted: the PR opener can resolve a late thread, so such a thread is new, unreplied and unverified and holds the release. A bot thread resolved by someone else before the run holds too; the clear command releases it. `None` (an incomplete snapshot) is unknown and holds `threads_unanswered_unknown`. |
   | `pushes_unconfirmed` | A push that was initiated and neither completed nor recorded as aborted or not landed, using the crash-recovery pairing. |
   | `security_review` | `absent` when Codex is not configured; otherwise the result of `codex_security_review(payload, contract, current_head_sha=<live head>)` over one fresh comment poll taken right before the evidence is built (run `scripts/poll-augment-review.sh` once more in the foreground, always `--repo "${REPO:?}"`, because the poll that ended the Codex wait can predate Codex's security answer by several minutes): `answered` when a Codex-authored `codex-security-review:v1` marker with `status` `completed` and the full `headSha` names the live head, else `unobservable`. Repeat that poll every `--poll-interval` until the value is `answered` or `--timeout` seconds have passed since the evidence step began: a fresh `--timeout` for this wait, as the post-ready window uses (no new timer or option). A value other than `answered` at the deadline does not hold; an incomplete poll is retried until then, and a thread that arrives during the wait gets the step 1 reply again. The receipt comment is not read. `codex_security_review` reads comments and ignores threads, so take both values from one call, `fresh_poll_evidence(payload, contract, current_head_sha=<live head>, logged_unanswered=<the run-log count>, dispositioned_thread_ids=<the run log's resolved_thread_ids>)`, which returns `(security_review, threads_unanswered)` (the `threads_unanswered` row): a Medium-or-higher thread that Codex's security review posts after the code review holds the release, and never read one value without the other. The value is one of `answered`, `pending`, `unobservable` or `absent`; any other value is unknown and holds `security_review_unknown`. |
   | `ci_green_sha` | The head of the CI wait payload, only when it is non-empty, equal to the wait SHA and to the live head, and the payload holds a non-empty check list. |
   | `ci_vacuous` | True only when the required list and the all-checks list both parsed as empty on the final head. |
   | `final_head_reviewed`, `unverified_medium_plus_count` | Disclosure only: the head of each reviewer's last attributed review against the live head, and the count of unverified findings of Medium or higher. They never gate. |

3. **Decide** with
   `final_release_decision(mode=..., ordinal=..., guard=..., read=..., evidence=...)`. It has no round or
   cap input. Act on the answer:

   | Action | What to do |
   |---|---|
   | `RELEASE` | Request `ready` (`purpose` `final`, `watermark`, `deadline`), run `--to ready --expect-head <expected_head>`, settle `confirmed` with cause `final`. `head_matches: false` in the answer means the outcome `head_moved`: go to the Post-ready window. The answer's `notes` (`review_unanswered`, `rereview_pending`, `security_review_pending`, `security_review_unobservable`) name each missing review: print them as `reviews_missing`, adding the last commit Codex did review (`last_codex_reviewed_head(payload, contract)` of the fresh poll, or `none`) when the security review is missing, and write the same in plain words to `<reply-file>` with the Write tool and post one pull request comment with `jq -Rse 'test("\\S")' <reply-file> >/dev/null && gh pr comment <N> --repo "${REPO:?}" --body-file <reply-file>` (skip it when this run already posted it). With no notes nothing is printed or posted. |
   | `HOLD` | The PR stays a draft and the run ends with the reason named as the blocker (`threads_blocking`, `threads_unanswered`, `push_unconfirmed`, `head_mismatch`, `auto_merge_armed`, `read_failed`, `timeline_unreadable`, `guard_unsettled`, `ownership_unproven`, `expected_head_unknown`, `ci_green_sha_unknown` or a `<field>_unknown` of a required fact). `redraft_without_progress` ends `terminal_halted` with the PR a draft. |
   | `SKIP_USER_OVERRIDE` | Settle `skipped` with cause `user_override`; report `user_override`; the run ends with the PR as the person left it. |
   | `HALT_PR_NOT_OPEN` | Halt `terminal_halted` with reason `pr_not_open`; report the live state. |
   | `NOOP` | Nothing is held (`finalized`, `off`, `not_held`) or the guard is inert: continue. |

4. **A ready call that fails or cannot be confirmed (D-RETRY).** Settle `failed`. Then run `--read`,
   `classify_toggles` and, for a dangling request, the resume reconcile. Retry once, with the next
   `:a<k>` key, only when the live state and the timeline show the call did not apply and
   `final_release_decision` is run again on fresh evidence and still answers `RELEASE`. An answer of
   `changed: false` with `isDraft` false counts as confirmed (the first call had landed); how
   `head_moved` is detected on a retry is the same `head_matches` field of the answer, also on the
   `changed: false` short-circuit. A second failure ends `terminal_halted` with reason
   `draft_guard_release_failed`; the report gives the live state and never says clean. By error class:
   `rate_limited` backs off inside the persisted deadline; `permission` and `auth` halt at once;
   `unknown` stays unknown.
5. **Bound.** The ready calls of a run never exceed 1 plus its push count: a second final release needs
   a non-sync `push_completed` after the last confirmed ready, otherwise the decision answers `HOLD`
   with reason `redraft_without_progress`. At the round cap no such push can follow, so a re-draft
   there is final.

### Post-ready window (a sub-wait of the skill, not a state)

After a confirmed final ready the skill sets its own `source=post_ready`, a flag beside the CI wait: no
state-machine edge, no new state, and the machine stays at S2_CLASSIFY until the run sends `clean`. Poll
at `--poll-interval` until the persisted deadline:

1. One `--read` per poll and `classify_toggles`.
2. The reviewer poll. In scope: every configured stream whose `ready_starts_review` is `yes` or
   `unknown`, plus any stream marked absent while draft that shows activity newer than the watermark;
   that activity counts as a started review and blocks clean until answered. A stream the run log
   counted in `reviews_unanswered` (a started review with no attributed answer) stays in the poll, so a
   finding it delivers in the window is read and judged by step 4, but its missing answer never makes
   the window `pending`: that gap is already named in the release notes.
3. CI: classify each poll of the final head with `classify_checks`. `polling` makes the window wait
   under the same deadline. `findings` (a failing check) counts as one finding for step 5; it is a
   check result and not a review thread, so the verified-Medium filter of step 4 does not apply to it.
   Only `clean` (or a repository proven to have no workflows) satisfies the CI condition of step 5.
4. New findings from window reviews go through the normal classify and verify steps. Only verified
   Medium-or-higher review findings count as findings; Low, Nit and unverified window threads get
   their disposition reply and never re-draft. A window finding outside the changed lines (decided as in
   step 1 of the Final release) gets the step 1 reply and does not count for step 5, so it cannot give
   `findings_capped`.
5. Compute the outcome with
   `post_ready_outcome(auto_merge_armed=..., head_moved=..., findings=..., rounds_left=..., pending=...)`
   (any unknown input gives `pending`). Outcomes that need no waiting (`auto_merge_armed`, `head_moved`,
   `findings_fixable`, `findings_capped`) end the window at once; `pending` is decided only at the
   deadline; `clean` needs every in-scope stream answered (a stream counted in `reviews_unanswered` is exempt), CI classified `clean` (or proven vacuous)
   on the final head, no findings, no auto-merge and the head equal to `expected_head`.
6. Decide every outcome, `clean` included, with
   `post_ready_decision(guard=..., read=..., outcome=...)`; send `clean` only on its `NOOP` answer with
   reason `clean`:

   | Action | What to do |
   |---|---|
   | `ENGAGE` | Reason `post_ready_<outcome>`: request `draft` (`purpose` `post_ready`), run `--to draft`, settle. A failure keeps the re-draft pending and is retried once; after that the report says "ready, not clean". A live draft whose re-draft is still pending (the call landed but its settle failed) is engaged too, also when the outcome is `clean` (reason `post_ready_clean`): the idempotent `--to draft` answers `changed: false`, and its confirmed settle (cycle `run`) clears the pending re-draft. The run does not send `clean` then: the PR is a draft. |
   | `HOLD` | Reason `read_failed` (the live read failed, also when the outcome is `clean`): never send `clean`; retry the read like `timeline_unreadable` below. Reason `timeline_unreadable`: retry the read with backoff (5, 10, 20 seconds) inside the persisted deadline; if it stays unreadable the run ends `terminal_halted` with "ready, not clean, not re-drafted: timeline_unreadable" and the live read, never clean. Reason `redraft_failed` (two failed draft calls and the live PR is still ready): report "ready, not clean". |
   | `SKIP_USER_OVERRIDE` | The guard stands down; the window continues without any further draft or ready call; report `user_override`. |
   | `HALT_PR_NOT_OPEN` | Halt `terminal_halted` with reason `pr_not_open`; report the live state. |
   | `NOOP` | `clean` (send `clean`), `not_final`, `not_owned` or `already_draft` (a live draft with no pending re-draft): nothing to re-draft. |

7. After a re-draft, `findings_fixable` re-enters the classify step with the window's findings (the
   machine never left S2_CLASSIFY) and the run later reaches the Final release again; the other
   outcomes end the run per section 6.

## 5. Foreign toggle and unreadable timeline

One login serves the person and the agent, so no actor is used. `classify_toggles(guard, read)` compares
the draft and ready transitions on the PR timeline with the count the guard made itself (plus slack for
calls that failed or were never settled) and returns `ok`, `foreign` or `unreadable`.

- **Foreign** (someone else changed the draft state): settle `skipped` with cause `user_override`, make
  no more draft calls this run, keep pushing, and report `user_override`.
- **Unreadable** (the timeline call failed, the list is incomplete, or events are missing from it): at
  engage only a failed or incomplete read halts (reasons `read_failed` and `timeline_unreadable`,
  section 2); events missing from a complete read are not a halt at engage, and the guard goes on to
  engage. At a later checkpoint do not release, report `held (timeline unreadable)` with the clear
  command, and keep pushing. In the post-ready window an unreadable timeline is retried with backoff
  inside the deadline, then the run ends `terminal_halted` with the PR ready and not re-drafted.

## 6. Exit report

The output field `merge_guard` is `guard_status(guard, mode, ordinal)`:

| Value | Meaning |
|---|---|
| `off` | The guard did not act: ordinal below 3, `--merge-guard off`, or the PR was already a draft. |
| `released` | The guard marked the PR ready at the final decision, or the guard never had to act. |
| `held` | The PR is a draft held by this run. Report the reason and the clear command. |
| `user_override` | Someone else changed the draft state; the guard stood down. |
| `unavailable` | The guard could not act or prove ownership: engage failure, ownership unproven, or a run with the guard on that never engaged. |

A halt with `terminal_halted` reason `draft_guard_unavailable` reports `unavailable` whatever
`guard_status` returns. Every exit also does one live `--read` and prints `merge_guard_live` (state,
draft flag, head and observation time, or `unknown`; a failed read never claims the PR is a draft) beside
the fold-based `merge_guard`; when the two disagree both are printed, the live one first. The report also
prints `final_head_reviewed` (`yes`, `no` or `unknown`) and `unverified_medium_plus_count`, with each
unverified Medium-or-higher thread linked.

Every exit that has not made a confirmed final release leaves the PR draft and reports `held`, with the
reason and the clear command, and an exit with unpublished or uncertain work never releases the PR. That
covers a validation failure, a halt before the push, a rejected or failed push, a push whose landing is
uncertain, a release that could not be confirmed, an unreadable timeline and a merged or closed PR. An
owned draft is also left a draft by every window outcome except a clean one. A run that ends with the PR
ready and not clean prints "ready, not clean: <reason>".

| Outcome | `status` | Reason | PR left as |
|---|---|---|---|
| Clean after the window | `terminal_clean` | none | Ready |
| Clean after the window, for a run that ended at the round cap or with no review response | that run's status (`terminal_max_rounds` or `terminal_augment_no_response`); the window sends no `clean` | none | Ready |
| The final decision holds (any `HOLD`) | the status the run already had (`terminal_max_rounds`, `terminal_augment_no_response`, `terminal_timeout` or `terminal_halted`) | the `HOLD` reason is named as the blocker | Draft |
| Ready call failed twice or unconfirmed | `terminal_halted` | `draft_guard_release_failed` | The live state is reported |
| `redraft_without_progress` | `terminal_halted` | `redraft_without_progress` | Draft |
| Window `findings_capped` | `terminal_max_rounds` | none | Draft (re-drafted) |
| Window `pending` at the deadline | `terminal_timeout` | `post_ready_window_timeout` | Draft (re-drafted) |
| Window `head_moved` | `terminal_halted` | `pr_head_mismatch` | Draft (re-drafted) |
| Window `auto_merge_armed` | `terminal_halted` | `auto_merge_armed` | Draft (re-drafted) |
| Timeline unreadable in the window | `terminal_halted` | `timeline_unreadable` | Ready, not re-drafted, reported |
| Engage unavailable at create or attach | `terminal_halted` | `draft_guard_unavailable` | As found |
| PR merged (a read of this run passes `merged_read`) | `terminal_halted` | `pr_not_open` | The live state |
| PR closed without a merge, or its live state unreadable | `terminal_halted` | `pr_not_open` | The live state |

The exit prints `merge_seen: pr=<N> repo=<REPO> state=MERGED observed=<UTC time>` once, and only when a
read of this run passes `merged_read` (a successful read of a merged pull request): the exit's live read, or
an earlier read of the same run. A halt reason, the `pr_state` of a halt record, a missing branch or a
failed read never prints it. The run never waits for a
merge after its existing windows, never re-reads to look for one, and
never runs `/sc:closeout` or `/sc:worktrees`: a merge it reports is finished by the coordinator. Within one
run the first successful merged read is remembered for the exit report, a later failed live read is reported
apart and does not erase it, and a resume assumes nothing survived.

For a fresh `--monitor 2` run that applies fixes and halts before the push, the final report also
carries the L2 line. Its literal text lives in the output table of `SKILL.md`, which every run loads;
this ref holds no second copy of it.

**Limits.** The guard has no compare-and-set: the ready call takes no head condition, so a push that
lands between the read and the call is detected afterwards (`head_matches`), not prevented. A
same-direction toggle by a person during an uncertain call looks like the run's own. Concurrent guard
writers on one PR are unsupported. A repository whose workflows skip drafts never reaches a CI proof and
always holds, so `--merge-guard off` is its supported path. Whether a CI-fix loop is bounded in code is
unverified: no code applies the shared round gate to CI-fix cycles, and its only documented bound is
the round-count rule of `refs/ci-poll.md`, which is prose. The guard relies instead on the ready-call
bound of the Final release section, which holds either way.

## 7. Resume (loaded from Wave 0 at every ordinal and in both modes)

Wave 0 loads this section on `--resume` and whenever the run log already holds guard events. It also
runs on `--resume` below ordinal 3 and with `--merge-guard off`, because a held guard from an earlier
run must be reported before any edit, release or re-trigger. At those settings row 2 below answers
first, so an unsettled request is not reconciled there: it stays unsettled, the report says `held`, and
the next `--resume` at ordinal 3 with the guard on reconciles it (row 3).

Gather the inputs, then decide with
`resume_decision(mode=..., ordinal=..., guard=..., read=..., pending=..., dangling_branch=..., published=...)`:

- `guard`: the folded `draft_guard` state.
- `pending`: `pending_requests(<run-log events>)`, the guard requests with no settle.
- `dangling_branch`: the result of crash recovery for a dangling push: `None`, or one of the strings
  `landed`, `not_landed` or `ambiguous`.
- `published`: `held_cycle_published(<run-log events>, guard)`, true when the held cycle's
  `push_completed` is in the log, written normally or synthesized by recovery. It is the only way
  resume learns, for an old log, that a push completed normally before the crash.
- `read`: a live read with the script, or none when it failed.
- The inputs no longer include an edit count, a `target_sha` or a cycle id: they only fed the old
  per-cycle release.

| Row | Action | What to do |
|---|---|---|
| 1 | `NOOP` | No guard record: nothing to do. |
| 2 | `REPORT_HELD` | Ordinal below 3 or `--merge-guard off`, and the phase is not `released` or `disabled`: no mutation, and an unsettled request is left as it is; report `held` with the clear command. |
| 3 | `RECONCILE` | An unsettled request exists. Reason `created_draft_confirmed`: a dangling create-time request whose PR is a draft with no transition since the baseline: settle `confirmed` with `changed: false` and cause `created_draft`. Reason `resume_reconciled`: the live state matches the request and the transition count is the run's plus one (plus up to one more for each earlier failed mutation that no later settle of the same cycle and direction has resolved: a failed call may have changed the PR before its check failed. A retry that settles `confirmed` resolves it: `changed: true` means the failed call changed nothing, `changed: false` means it landed, and either way the count is exact afterwards. One person's toggle in the same direction as the request cannot be told from the request itself, so it is reconciled as applied), so settle `confirmed` with `changed: true` and cause `resume_reconciled`. Reason `not_applied`: the live state does not match and the transition count is the run's (plus the same allowance), so settle `skipped` with cause `not_applied`; the phase returns to the one before the request. Reason `ambiguous`: anything else; hold, report, no mutation. |
| 3a | `POST_READY_WINDOW` | Reason `finalized_resume`: the phase is `released` after a final release. If the log holds a terminal event written after the confirmed final-release settle (the window's own end) the resume is read-only and reports the live state; a terminal event written before that settle (the round cap or no review response) does not count, so re-enter the Post-ready window with the persisted watermark and deadline and recompute the outcome. It makes zero ready calls. |
| 3b | `POST_READY_WINDOW` | Reason `redraft_resume`: a re-draft of the owned PR is pending. Retry it through `post_ready_decision`; zero ready calls. When the live PR is already a draft the answer is still `ENGAGE`: the idempotent settle clears the pending re-draft. |
| 4 | checkpoint | Phase `held` and the push landed (`landed`) or `published` is true (an old log): run the checkpoint of section 4, then branch on the dangling push record's own kind, not on the held cycle id prefix. A `fix` cycle runs the S5a logic of `refs/review-retrigger.md`. A `ci` cycle posts no re-trigger, reply or resolve: it resumes the Wave 8 CI wait from the `wave8_ci_wait` plan of `crash_resume_plan`, re-polling CI on the new head. |
| 5 | `NOOP` | `not_landed` while held: the re-driven push will run, so keep the PR draft (`held_through_redrive`). |
| 6 | `HOLD` | `ambiguous`: the remote tip is unknown, so hold (`ambiguous_remote_tip`). |
| 7 | `RETRY_RELEASE` | A release is pending and the draft is owned: re-run `final_release_decision` on fresh evidence first; the ready call is reached only through the Final release section. |
| 8 | `HOLD` | A release is pending, ownership is not proven and the PR is a live draft: hold (`ownership_unproven`). |
| 9 | `NOOP` | Nothing to do. |

At ordinal 3 with the guard on, unsettled requests are reconciled first (row 3), so no edit, release or
re-trigger runs on an unknown state. After resume the usual Engage, Pre-push, Checkpoint, Final release
and Exit report steps apply to the cycles that follow.

## 8. Probe table and the rules for `unknown`

Whether a comment trigger starts a review on a draft, and whether marking a PR ready starts one, are
properties of the vendors. The cells below are the record of the owner's probe of 2026-12-14 (issue 1047;
a throwaway PR on this fork, one head, one run, closed without merging) and of one later observation on a
second draft PR; the vendor note column is documentation, not observed there. A cell that no probe
covers, or that the observations contradict, is `unknown`. A cell is data: changing it is a
documentation edit, not a code change.

| Stream | draft_trigger | ready_starts_review | Answer signal | Vendor note (documentation, not observed here) |
|---|---|---|---|---|
| Augment | unknown | unknown | existing classifier | Automatic review "when a PR comes out of draft"; `auggie review` is a comment trigger. |
| Codex code review | yes | no | existing classifier | The page states no draft behaviour; `@codex review` is a comment trigger. |
| Codex security review | yes | no | `security_review`: `answered` from the completed `codex-security-review:v1` marker for the head on a fresh poll, else `unobservable` (below) | `@codex security review` is a comment trigger. |
| CI on this repository | yes | no | `ci_vacuous` / `ci_green_sha` | Three workflows run on `pull_request` with no draft condition and no `ready_for_review` type (files read). |

What the probe observed (the cells above restate it):

- Augment (the two readings contradict, so both cells stay `unknown`): on the probe PR no review came in
  the 10 minutes after it opened as a draft or in the 10 minutes after an `auggie review` comment posted
  while it was a draft, and its first review came 2 minutes 16 seconds after the ready call, 24 minutes
  after that comment, so a late answer to the comment cannot be excluded; on a second PR, still a draft,
  a review came 3 minutes 9 seconds after the same comment. A second ready call on the same head
  started nothing.
- Codex code review: no review on a draft by itself; `@codex review` on the draft started one within
  16 seconds (summary comment) and finished within about 3 minutes. The ready call started no new Codex
  review for a head Codex had already reviewed.
- Codex security review: the `@codex review` on the draft also started a security review by itself, and a
  later `@codex security review` on the draft produced a new one within about 3 minutes. Its signature
  is a comment starting with `<!-- codex-review-receipt:v1 -->` and the heading "Codex Security
  Review" that names the reviewed commit, plus the `security_review` object (`commit_sha`, `status`) of
  the `codex-review-state:v1` marker. Because a code review sets that object too, only a receipt comment
  newer than the trigger and naming the head tells a trigger's answer from an earlier one. The final
  decision uses neither the receipt nor the trigger time: it reads the `codex-security-review:v1` marker
  (`headSha`, `status`) of the head through `codex_security_review` on a fresh poll, and a change of the
  vendor's marker format makes the final decision name the security review as missing, not hold.
- CI: all workflows that match the changed paths ran on the draft head; the ready call, the return to
  draft and a second ready call started no run.
- `isDraft` was correct in every read. `mergeStateStatus` said "blocked" both as a draft and as ready,
  because this repository's ruleset already needs an approving review, so it does not tell a draft from
  a ready PR: read `isDraft`.

- `ready_starts_review: unknown` is treated as `yes`: the post-ready window waits for that stream.
- `draft_trigger: unknown` posts the initial trigger once. This departs from posting only where the row
  shows `yes`, because the literal reading would delay every first review by the silence timeout until
  the probe fills the table, while the extra comment is harmless. `no` posts nothing, and the stream
  is named as missing if its review never arrives. The cells can be set to `no` before the probe to restore the literal reading.
- Auto-merge after a conversion to draft is unverified. The rule needs no probe result: an armed
  auto-merge at the final decision holds, and a newly armed one in the window gives the outcome
  `auto_merge_armed` and an owned re-draft attempt.
- Whether a draft reads as non-mergeable on every repository is unverified: a draft is a workflow
  barrier, not a universal lock.
