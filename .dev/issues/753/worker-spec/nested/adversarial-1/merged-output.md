---
title: "Requirements Specification: Issue 753, always accept maintainers and admins as approvers (merged)"
issue: 753
source_brainstorm_artifacts:
  - .dev/issues/753/worker-spec/seed-brief.md
  - .dev/issues/753/worker-spec/enrichment/codebase-context.md
  - .dev/issues/753/issue-summary.md
  - .dev/issues/753/worker-spec/nested/adversarial-1/adversarial/blind/variant-A.md
  - .dev/issues/753/worker-spec/nested/adversarial-1/adversarial/blind/variant-B.md
  - .dev/issues/753/worker-spec/nested/adversarial-1/adversarial/blind/variant-C.md
  - .dev/issues/753/worker-spec/nested/adversarial-1/adversarial/debate-transcript.md
  - .dev/issues/753/worker-spec/nested/adversarial-1/adversarial/invariant-probe.md
  - .dev/issues/753/worker-spec/nested/adversarial-1/adversarial/base-selection.md
  - .dev/issues/753/worker-spec/nested/adversarial-1/adversarial/refactor-plan.md
adversarial_status: partial
convergence: 0.79
base_variant: A
unaddressed_invariants:
  ids: [INV-002, INV-003, INV-005, INV-010, INV-019, INV-022]
  note: "The merge adds requirements for these findings (FR-021, Q5, FR-002 and section 4.3, FR-022, FR-020, FR-023). The debate did not test those requirements; they are new text resolved after Round 2.5, not debate outcomes."
---

<!-- Provenance: base modified (header). Reason: the variant and persona lines of the base describe one input, not the merged document; replaced by the frontmatter above and a merged header. -->
# Requirements Specification: Issue 753, always accept maintainers and admins as approvers

- Document: merged requirements from three blind variants (base A, with changes from B and C and from the invariant probe), per the refactoring plan of 2026-12-03.
- Inputs: `.dev/issues/753/worker-spec/seed-brief.md`, `.dev/issues/753/worker-spec/enrichment/codebase-context.md`, `.dev/issues/753/issue-summary.md`
- Code read at: worktree `issue-753`, HEAD `c3b20c856` (read only, no code changed)
- Paths: `src/superclaude/` is the repository's Python package directory (it holds `cli/issue_watch/` and `cli/issue_pipeline/`); short names such as `cycle.py` mean the file of that name under `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/` as first cited.
- GitHub API facts: read from the GitHub REST documentation page "REST API endpoints for collaborators" on 2026-12-03. Facts not stated there are marked VERIFY and are listed as rollout gates in section 11.
- Stage: requirements and design only. Nothing here is built.
- Owner decisions: section 10. Unverified facts: section 11. Evidence table: Appendix A.

---

<!-- Provenance: base original. -->
## 1. Problem and goals

<!-- Provenance: base original. -->
### 1.1 Problem

The owner's rule: every maintainer and admin of the repository can always approve issues for the issue watcher. The code does not follow it.

1. **The approver list is a copy, taken once.** `generate.py` builds the approver set from the fixed logins of the defaults plus one read of `collaborators?permission=maintain&per_page=100` (`src/superclaude/cli/issue_watch/generate.py:117-126`, `:233-242`). The read is one page with no page check, so a 101st maintainer is silently missing (`generate.py:172-179`). The file is created with `O_EXCL` and never overwritten (`generate.py:185-189`); a repository whose approvers file exists is skipped (`generate.py:211-214`). A person promoted later needs a hand edit. A person demoted later keeps approving until someone edits the file. The setup runbook already records this as accepted risk R10 (`docs/designs/issue-watcher-setup.md:763`) with follow-up FU-9 (`docs/designs/issue-watcher-setup.md:802`).
2. **Only `maintain` is asked for.** Whether `permission=maintain` also returns admins is not documented (VERIFY, see section 5, Q4). If the filter is exact, admins are never written.
3. **No role re-check at decision time.** Every decision is "actor id in a set": `approval_of` (`src/superclaude/cli/issue_watch/predicates.py:274-282`), `implement_mover_check` (`predicates.py:382-405`) and `_is_allowed_actor` in the plan route (`src/superclaude/cli/issue_pipeline/stage_predicates.py:131-139`). The set is the file's content, loaded at the start of each cycle (`src/superclaude/cli/issue_watch/cycle.py:746`, `cycle.py:396-402`; a new `_Cycle` per `run_cycle`, `cycle.py:1729-1737`). Reloading the file each cycle does not help, because nothing rewrites it.
4. **The exclusion list is applied three different ways.** `approval_excluded_ids` (`cycle.py:111`) is:
   - passed as a parameter and checked inside `approval_of` (`predicates.py:249`, `:280`; callers `cycle.py:994`, `:1268`, `:1351`, and `src/superclaude/cli/issue_pipeline/claim_status.py:136` via `src/superclaude/cli/issue_pipeline/cli.py:760`);
   - subtracted from the set before the plan route sees it (`issue_pipeline/cli.py:523`);
   - **not applied at all** in the Implement re-arm mover check: `implement_mover_check` takes no exclusion argument (`predicates.py:382-383`) and the cycle passes the raw file set (`cycle.py:1086-1090`, set at `cycle.py:746`). An excluded id that is in the file can re-arm an issue by moving it to Implement.

   Three spellings of one rule is the maintainability defect behind this gap, and it will recur with every new consumer unless the rule has one home.
5. **The launch account is handled by omission.** The generator drops it from the file (`generate.py:243-245`). A hand-written file may hold it, with a warn-only `approver_is_launch_account` (`src/superclaude/cli/issue_watch/cli.py:237-247`, `src/superclaude/cli/issue_watch/first_run.py:242-245`). A role-based rule would add it back silently, because the launch account holds admin on its own repositories.

<!-- Provenance: incorporated from variant B, section 4 (N8): pointer to the evidence table. -->
The code facts of this section, and those added by the merge, are listed with their file and line and a verified flag in Appendix A.

<!-- Provenance: base original. -->
### 1.2 Goals

- G1. A person who holds maintain or admin on the configured repository can approve with no file edit, from the first cycle that starts after GitHub reports the role.
- G2. A person who loses maintain or admin (and is not on the static allow-list) cannot approve from the first cycle that starts after GitHub reports the change.
- G3. A failed, truncated, rate-limited, malformed or out-of-budget role read never grants approval.
- G4. `approval_excluded_ids` denies in every consumer, over any role and over the static list.
- G5. One membership function decides for all consumers: the watcher approval check (with its revalidation and retry re-checks), the Implement re-arm mover check, and the `issue_pipeline` plan-approval route (plus `claim-status`, which reuses `approval_of`). Tests prove parity.
- G6. The design leaves a single seam where issue 900's protected store (or any later source) plugs in without touching the consumers.

<!-- Provenance: base original. -->
### 1.3 Non-goals for this issue

See section 9.

---

<!-- Provenance: base original (section intro). -->
## 2. Functional requirements

Priority: **Must** unless marked **Should**. Every requirement names its acceptance criteria (AC).

<!-- Provenance: base modified (G1). Reason: the base decided on the `permissions` booleans; `permissions.maintain` is an optional key in the list schema (Round 2 A concession, debate X-003, INV-006), so the decision moves to the required `role_name` field and the booleans become a consistency check only. -->
### FR-001 Role evidence read

The system reads the repository's maintain and admin holders from GitHub with the "List repository collaborators" endpoint, twice per refresh: once with `permission=maintain` and once with `permission=admin`, each with `affiliation=all&per_page=100` and an explicit `page=<n>`, through the existing runner (argv list, `--method GET`, no shell), the same way the other paged REST reads are built (`src/superclaude/cli/issue_watch/github.py:729-765`). Each row is projected to `id`, `type`, `role_name` and the `permissions` hash. A row counts as a role holder only when its `id` is a positive integer within the existing id bound (`cycle.py:77`), `type` is `User`, and `role_name` is exactly `maintain` or `admin`. Any other `role_name` value (`write`, `triage`, `read`, a custom role name) is not a role holder. A row with no `role_name`, or one that is not a non-empty string, is malformed and makes the snapshot unreadable (FR-002), because `role_name` is the required decision field. The role set is the union of the qualifying ids from both reads.

The `permissions` booleans are a consistency check only, and only where the key is present:

- a row with `role_name` `admin` whose `permissions.admin` key is present and false, or a row with `role_name` `maintain` whose `permissions.maintain` key is present and false, is a disagreement and makes the whole snapshot unreadable (FR-002);
- an absent optional key (for example no `permissions.maintain` on a correct row) is no information, not a disagreement, and the row is decided on `role_name` alone.

- AC-001.1: A fixture where the maintain read returns ids {11, 12} and the admin read returns {12, 13}, all with `role_name` equal to the read's filter value, yields the role set {11, 12, 13}.
- AC-001.2: A row returned by the `maintain` filter whose `role_name` is `write`, `triage` or a custom name is not a role holder (guards against a filter whose meaning is broader than expected or changes); a row with no `role_name` makes the snapshot unreadable (AC-002.3). A row with `role_name` `maintain` and `permissions.maintain` present and false makes the snapshot unreadable. A row with `role_name` `maintain` and no `permissions.maintain` key is a role holder.
- AC-001.3: A row with `type` `Bot` or `Organization` is not a role holder.
- AC-001.4: Every argv carries `--method GET` and names the configured `repo` (not a hard-coded repository).

<!-- Provenance: incorporated from variant C, FR-004 and section 4.1 (N1). -->
Evidence binding. The snapshot records the configured repository, the API host the runner talked to and the read time (`read_at`). Its role set is used only for decisions about events of that repository read through that host, and only in the cycle or verb invocation that built it. Membership is decided by the numeric account id of the event actor; a login is never the authority key. A row with a missing, null, non-integer or Boolean `id` is a malformed row (FR-002). In the per-actor fallback (section 4.3) a response whose `user` is null, or whose `user.id` differs from the event's actor id, is no evidence for that actor, so a renamed or reused login can never stand in for another person.

- AC-001.5: The same numeric id holds `admin` in repository X and nothing in repository Y; a snapshot built for Y denies it, and no snapshot built for X is consulted for Y.
- AC-001.6: A row whose `id` is `true` or `null`: unreadable (FR-002).

<!-- Provenance: base modified (G5, N1, N6, N11). Reason: own failure classification, HTTP outcome table from variant C, identity and rename criteria; see the block comments below. -->
### FR-002 Fail-closed read classification

A role read is **readable** only when every page of both reads is an `ok` reply with valid JSON of the expected shape, no id repeats, and the last page holds fewer than `PAGE_SIZE` rows within `PAGE_CAP` pages (`github.py:45-49`). Any other outcome (timeout, transient, auth or scope failure, rate limit, non-JSON, a malformed row, a repeated id, the page cap reached, or no time left in the cycle deadline) makes the whole role source **unreadable** for that snapshot. A partial result is never used.

<!-- Provenance: base modified (G5). Reason: the base relied on a `scope_missing` classification that cannot fire for a REST list call, and on a handler that stops the cycle (INV-005). -->
The role-read function classifies its own failures:

- It never hands a failed role read to the per-issue `_val` handler (`cycle.py:901-911`), which stops the cycle on `rate_limited` and `scope_missing` and skips the issue on others. Every non-`ok` role read ends as an unreadable snapshot with its kind; the cycle continues (FR-018).
- It does not rely on `classify` to detect a token that cannot list. `classify` returns `scope_missing` only for an `INSUFFICIENT_SCOPES` GraphQL error type or stderr naming `read:project` (`github.py:406-410`, `:499-500`), returns `auth_failed` for stderr `HTTP 401` (`github.py:497-498`), and returns `failed` for any other non-rate error (`github.py:508`). The role-read function therefore reads the HTTP status of a failed list call itself: `HTTP 401` gives kind `auth_failed`; `HTTP 403` without rate-limit text, or `HTTP 404`, gives kind `failed` with the detail `cannot_list`. `cannot_list` is the trigger of the per-actor fallback (section 4.3) and of the "token cannot list" report (FR-023).

<!-- Provenance: incorporated from variant C, section 4.3 "Errors, rate limits and complete evidence" (N6); kinds mapped to the existing vocabulary per N9. -->
HTTP outcome of a role read and its interpretation (list read, and the per-actor fallback where it applies):

| Outcome | Interpretation | Kind or detail |
|---|---|---|
| Complete 200, valid rows | Role evidence for this snapshot only | `ok` |
| Complete 200, a row with a lower or unknown `role_name` | Verified non-holder for that row, not an outage | row not counted |
| Complete 200, malformed shape or boolean disagreement | Snapshot unreadable | `non_json` |
| 401 | No approval through roles; authentication warning; no automatic credential or scope change | `auth_failed` |
| Plain 403 (no rate-limit text) | No approval through roles; the token cannot list; no automatic scope escalation | `failed`, detail `cannot_list` |
| 404 | No approval through roles; not read as a demotion, because absence and an inaccessible resource cannot be told apart | `failed`, detail `cannot_list` |
| Rate-limited 403 or 429 | No approval through roles; no retry inside the cycle; wait reported (FR-018) | `rate_limited` |
| Timeout, transport error, 5xx, truncated body, parse error | Snapshot unreadable; no stale fallback | `gh_timeout`, `non_json` or `failed` |
| Redirect, or 304 without a validated current body | Not an affirmative read; snapshot unreadable | `failed` |

Rate-limit headers: the wait reported for a `rate_limited` role read is computed by the existing `rate_limit_wait` (`github.py:555-568`): `Retry-After` first, else `x-ratelimit-reset`, else the clamp. A plain 403 is never treated as a rate limit.

- AC-002.1: Page 1 full (100 rows), page 2 fails with `transient`: role source unreadable; no id from page 1 is accepted through the role path.
- AC-002.2: Five full pages (page cap reached): unreadable.
- AC-002.3: One row missing `role_name`, or a row whose present boolean disagrees with its `role_name` (FR-001): unreadable (the whole snapshot, not just the row). A row that only lacks the optional `permissions.maintain` key is not a fault.
- AC-002.4: A list reply that fails with stderr `HTTP 403` and no rate-limit text, or with `HTTP 404`: unreadable with detail `cannot_list`; the cycle continues and does not stop as `project_read_failed`.
- AC-002.5: A list reply with stderr `HTTP 401`: unreadable with kind `auth_failed`; the cycle continues.
- <!-- Provenance: incorporated from variant B, F8 (N11). --> AC-002.6: Renamed or reused login: an event whose login now belongs to a different account id is decided by the event's numeric actor id only; in the per-actor fallback, a response whose `user.id` differs from the event's actor id is no evidence for that actor and denies it (FR-001 evidence binding).

<!-- Provenance: base modified (G2, I1, I7, I4, N10). Reason: precedence list kept with its numbering; row 3 note and the notes block added. -->
### FR-003 One membership function

There is exactly one function that answers "may this account id approve now", defined once and imported by every consumer. Its inputs are one immutable approver snapshot (section 4.2) and an actor id. It returns a closed verdict: `allowed` (boolean), `reason` (closed word) and `source` (`role`, `static` or none). Precedence, first match wins:

1. actor id not a positive `int`: deny, `invalid_actor`
2. actor id in `approval_excluded_ids`: deny, `excluded`
3. actor id in the static allow-list: allow, source `static` (union with the role set; `check-config` reports every static id that holds no current role, FR-017; the stricter "confirmed exceptions only" rule is owner decision Q5)
4. actor id in the launch-account set (FR-005): deny, `launch_account`
5. role source unreadable: deny, `roles_unreadable`
6. actor id in the role set: allow, source `role`
7. otherwise: deny, `not_member`

<!-- Provenance: base modified (G2, I1, I7, I4, N10). Reason: the precedence list is kept with its numbering; the notes below record the plan's updates. -->
Notes on the precedence:

- Rows 5 and 6 apply only when `approver_roles` is `"on"` (FR-020); with `"off"` the function goes from row 4 to row 7.
- Row 4 uses the launch-account set of the caller (FR-005): in the watcher, the cycle's account plus `owner_account_id`; in a standalone verb, `owner_account_id` only (the verb's own token account counts only when it equals `owner_account_id`), and an empty set reported as `launch_account: unknown` when that key is unset. Row 4 is skipped when the owner chose opt-in form B (`approval_launch_account_allowed` true, FR-005).
- Row 5 covers every unreadable state: `unreadable`, `rate_limited`, and, in the per-actor fallback, a failed read for this actor (section 4.3).
- Callers are the consumers of section 4.2 and also the release of stored plan approval rows (FR-021), which passes each stored evidence actor parsed as an account id; a stored actor that is not a positive decimal id falls under row 1.

- AC-003.1: A source-scan test asserts that no module under `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/` other than the membership module contains an `in approvers` test or a `- config.approval_excluded_ids` expression.
- AC-003.2: A table test covers all seven rows above and the precedence between them (for example: excluded and static, excluded and role, launch account and static).

<!-- Provenance: base original. -->
### FR-004 Exclusion overrides every role and every list

`approval_excluded_ids` is applied inside the membership function only (FR-003 row 2), so every consumer gets it, including the Implement re-arm mover check, which lacks it today (`predicates.py:382-405`, `cycle.py:1086-1090`).

- AC-004.1: An id that is in the static list, in the role set and in `approval_excluded_ids` is denied by the watcher approval check, the mover check, both plan-approval channels and `claim-status`.
- AC-004.2: Regression test for the current gap: an excluded id in the static file that moves an issue to Implement yields `implement_mover_unauthorized`.

<!-- Provenance: base modified (G4, N10, I7). Reason: "the G1 read" renamed to the account read; opt-in forms from variant B; standalone-verb launch account from INV-007. -->
### FR-005 Launch account

In the watcher, the launch-account set is the runtime authenticated account id (the account read of the login step, `cycle.py:814`, stored at `cycle.py:826`) plus `owner_account_id` when it is set (`cycle.py:107`, `:302`). At the standalone verbs the set is defined below (launch account at the standalone verbs). Under the recommended default of Q1 (section 5), an id in the launch-account set is never allowed through the role path. It is still allowed through the static list, which keeps today's hand-written opt-in with its warning (R33, `cli.py:237-247`).

<!-- Provenance: incorporated from variant B, OQ-1 (N10). -->
The owner opts the launch account in by one of two forms (Q1, section 10):

- Form A, hand-listing (works today, no code): the launch account's id is in the static file and not excluded; FR-003 row 3 allows it before row 4 is reached, and the warning is printed.
- Form B, a config key: an optional top-level key `approval_launch_account_allowed` (boolean, default false). When true, FR-003 row 4 is skipped, so the launch account approves through the role path when it holds a qualifying role. The key needs the same `_TOP_KEYS` change and deploy-code-first order as FR-020, and the launch-account warning is printed whenever it is true.

Exclusion still wins over both forms (FR-003 row 2).

<!-- Provenance: new text from the invariant probe, INV-007 (I7). -->
Launch account at the standalone verbs. A verb runs under whatever token the caller has (`issue_pipeline/cli.py:573-583`; `claim_status.py:118-119`), so "the runtime account" is not the watcher's account there. At a verb the launch-account set is `owner_account_id` (the configured launch account) plus the verb's own token account only when that account equals `owner_account_id`. A maintainer who runs `stage-status` or `claim-status` with their own token is therefore not treated as the launch account, and their own approval gets the same answer as in the watcher. When `owner_account_id` is unset the verb cannot tell the launch account: its set is empty, its output says `launch_account: unknown`, and the verb's answer may differ from the cycle's (FR-024); `check-config` warns about this with `"on"` (FR-023).

- AC-005.1: The launch account holds admin, is not in the static list, and sets `Approved`: `not_approved`, verdict reason `launch_account`.
- AC-005.2: The launch account is in a hand-written static file and not excluded: allowed, and `check-config` still prints `warning: approver_is_launch_account`.
- AC-005.3: If the owner chooses the other branch of Q1, only row 4 of FR-003 changes; AC-005.1 flips and every other test is unchanged.
- AC-005.4: `owner_account_id` 1, verb run with the token of maintainer 11 who approved: allowed, as in the watcher. The same verb run with the token of account 1 on an approval by account 1 that is not in the static list: denied, `launch_account`.
- AC-005.5: `owner_account_id` unset: the verb's output carries `launch_account: unknown`.

<!-- Provenance: base original. -->
### FR-006 Watcher approval check uses the function

`approval_of` (`predicates.py:241-293`) takes the snapshot instead of `approvers` plus `excluded_ids`, and calls the membership function at its actor check (`predicates.py:274-282`). All three cycle call sites use the same snapshot: first approval (`cycle.py:984-995`), the pre-launch revalidation (`cycle.py:1261-1269`) and the retry re-check (`cycle.py:1344-1352`).

- AC-006.1: Existing `tests/issue_watch/test_predicates.py` cases keep their outcomes when the old `approvers={APPROVER_ID}` fixture is replaced by a snapshot with static ids {APPROVER_ID} and an empty readable role set.
- AC-006.2: A role-only approver (not in the file) passes all three call sites in one cycle.

<!-- Provenance: base original. -->
### FR-007 Implement re-arm mover check uses the function

`implement_mover_check` (`predicates.py:382-405`) takes the snapshot and calls the membership function for `newest.actor_id`, keeping its other conditions (Project, status Implement, not automated, `User`). Its skip reason stays `implement_mover_unauthorized` (`predicates.py:378`) for every deny, so the audit table is unchanged for this consumer.

- AC-007.1: A role-only maintainer's manual move to Implement re-arms.
- AC-007.2: A move by a demoted former maintainer (role set no longer holds the id, static list does not) gives `implement_mover_unauthorized`.

<!-- Provenance: base modified (N9, N3). Reason: no new channel reason; acknowledged activation. -->
### FR-008 Plan-approval route uses the function

<!-- Provenance: base modified (N9). Reason: no new coarse reason word; the unreadable case is a detail field (debate C-006). -->
`_is_allowed_actor` (`stage_predicates.py:131-139`) delegates to the membership function for both the label channel (`stage_predicates.py:180`) and the comment channel (`stage_predicates.py:207-208`). Every deny keeps today's channel reasons (`actor-not-allowed`, `author-not-allowed`); the channel object carries the verdict word as `approver_detail` (FR-015), so a deny for `roles_unreadable` is visible without a new reason.

<!-- Provenance: incorporated from variant C, FR-006 (N3). -->
The widening of plan authority to role holders (section 6.4) takes effect only when the owner has set `approver_roles` to `"on"` (FR-020). Until then the plan route uses today's set, and both channels follow the same value: there is never a mixed policy in which one channel uses roles and the other does not.

- AC-008.1: The same actor table as AC-003.2 gives the same allow or deny on the label channel and the comment channel as on `approval_of`.
- AC-008.2: `stage-status` JSON for an unreadable role source shows `"reason": "actor-not-allowed"` and `"approver_detail": "roles_unreadable"` for a role-only actor and stays exit 0 (the verb is a read-only report).
- AC-008.3: With `approver_roles` `"off"`, a role-only actor is refused on both channels with today's reasons; with `"on"` it is accepted on both.

<!-- Provenance: base original. -->
### FR-009 `claim-status` uses the function

`ClaimInputs` (`claim_status.py:51-60`) carries the snapshot instead of `approvers` and `excluded_ids`; `claim_status` passes it to `approval_of` (`claim_status.py:129-137`).

- AC-009.1: `claim-status` and the watcher cycle agree on `approval` for every row of the parity table (section 7, T-PAR).

<!-- Provenance: base original. -->
### FR-010 One builder for the snapshot

One builder function produces the snapshot from: the validated config, the static ids from `validate_approvers` (`cycle.py:323-385`), the runtime account id, the runner, a call budget and a timeout source. The two `issue_pipeline` loaders stop assembling sets themselves: the subtraction at `issue_pipeline/cli.py:523` and the separate `excluded_ids` at `issue_pipeline/cli.py:750-760` are replaced by the builder.

- AC-010.1: `_load_stage_inputs` and `_load_claim_inputs` no longer return or hold a bare `frozenset[int]` of approvers.
- AC-010.2: A single unit test of the builder covers readable, unreadable and rate-limited role reads.

<!-- Provenance: base modified (N11). Reason: the standalone verb's own short deadline from variant B, F12. -->
### FR-011 Snapshot lifetime and placement

- The watcher builds the snapshot once per cycle, after the login step (`cycle.py:811-828`, which supplies the runtime account id) and before any candidate is examined. All decisions in that cycle, including the pre-launch revalidation, use that one snapshot.
- Each `issue_pipeline` verb invocation builds its own snapshot once, after its `gh.user` read.
- <!-- Provenance: incorporated from variant B, F12 (N11). --> A verb has no cycle clock, so its role read runs under its own short deadline: one total budget of `_GH_TIMEOUT_S` (60 s, `issue_pipeline/cli.py:36`) across all pages of both reads, not 60 s per call (today `_timeout` returns the same 60 s for each call, `issue_pipeline/cli.py:528-529`). When the budget is spent the role source is unreadable.
- The snapshot is held in memory only. It is never written to disk and never read from a cache file.

- AC-011.1: A cycle with five candidates performs exactly one role refresh (two list reads when each fits one page).
- AC-011.2: No file under the state directory or config directory changes because of the role read (asserted by comparing the directory listing and mtimes before and after a dry-run cycle).
- AC-011.3: A verb whose fake runner needs 35 s for each of two page calls: the second call is given at most the 25 s left of the 60 s total, it times out, and the role source is unreadable with kind `gh_timeout`.

<!-- Provenance: base original. -->
### FR-012 Promotion within one cycle

- AC-012.1: Cycle N: actor 21 is not a role holder and its approval is `not_approved`. Between cycles the fixture adds 21 to the maintain read. Cycle N+1 accepts the same approval event (if all other checks pass) with no file change.

<!-- Provenance: base modified (N4). Reason: re-evaluation and no-consumption rules from variant C, FR-005. -->
### FR-013 Demotion within one cycle

- AC-013.1: Cycle N accepts actor 22 through the role path. Between cycles 22 disappears from both reads. Cycle N+1: a new candidate approved by 22 is `not_approved`; a re-arm move by 22 is `implement_mover_unauthorized`; the retry re-check of an entry approved by 22 gives `retry_not_attempted` (`cycle.py:1353-1358`).
- AC-013.2: An already launched issue is not recalled (out of scope, section 9); the requirement covers new decisions only.

<!-- Provenance: incorporated from variant C, FR-005 and section 5 "Partial failures and replay" (N4). -->
- A demotion invalidates an old, otherwise valid approval when it is evaluated again: the approval event is judged by the approver's current authority at each evaluation, not by the authority it had when it was given. This covers the pending, revalidation and retry paths of the watcher (`cycle.py:1261-1274`, `cycle.py:1344-1358`) and, with `approver_roles` `"on"`, the release of stored plan approval rows (FR-021).
- A failure before authorization (an unreadable role source, a denied verdict, a deadline or budget stop) does not mark the issue approved, does not consume or record its approval event, does not re-arm it and does not launch work. The same approval event can be accepted at a later evaluation if the approver then qualifies.
- Work already claimed or running is not reset because its approver was demoted; the next approval-dependent transition needs current authority.

- AC-013.3: Cycle N: approver 23 qualifies, but the role read fails before the decision; the candidate is `not_approved` and no entry or dispatch record is written for it. Cycle N+1: the read succeeds and the same approval event is accepted.
- AC-013.4: An approval by 24 was accepted in cycle N and the launch ended unknown; 24 is demoted; the retry re-check in cycle N+1 gives `retry_not_attempted` and does not launch again.

### FR-014 Generator writes the static list only

<!-- Provenance: base modified (I3). Reason: the empty-file rule is bound to the activation key and moved to FR-022 so that `"off"` keeps today's validator (INV-010, INV-019). -->
`ensure_config` stops reading maintainers (`generate.py:239-242`; `argv_maintainers` at `generate.py:117-126`; `_maintainers` at `generate.py:172-179`). The generated file holds the fixed logins of the defaults (`src/superclaude/cli/issue_watch/defaults.py:28`) minus the launch account. Because roles now arrive live, an empty static list is valid when the role rule is on (FR-022):

- the generator no longer skips with `no_approvers` (`generate.py:246-247`, reason text at `src/superclaude/cli/issue_watch/dispatch.py:92`) and writes an empty file (or a file with one comment line), with `approver_roles: "on"` in the new config (FR-020);
- `validate_approvers` no longer refuses a file with no ids (`cycle.py:384-385`) when the config's `approver_roles` is `"on"`; every other check (symlink, owner, mode, size, line format) stays (FR-022).

<!-- Provenance: incorporated from variant C, FR-006 (N2). -->
- The generator never overwrites, rewrites or deletes an existing approvers file or config, hand-written or generated: it keeps its exclusive create (`generate.py:185-189`) and its skip when either file exists (`generate.py:211-214`). Migration from a generated file is the owner's edit, guided by the FR-017 report.
- An empty static list must not stop role-based operation: with the role rule on (FR-020) a config whose approvers file holds no ids runs, and role holders approve (FR-022).

- AC-014.1: Generation with fixed logins equal to only the launch account produces a config (with `approver_roles: "on"`) and an approvers file with no ids, and `check-config` exits 0 with `approvers_file static_ids: 0` (FR-017 wording).
- AC-014.2: The skip reason `maintainers_read_failed` (`generate.py:240-241`) is no longer produced; the dispatch reason table and its test are updated.
- AC-014.3: Running generation against a host whose approvers file already exists leaves the file's bytes, mode and mtime unchanged and returns `approvers_file_exists`.

<!-- Provenance: base modified (N9), incorporating variant B's own NFR-007 and FR-012 (B numbering, not this document's). Reason: the debate (C-006) chose to reuse the existing failure vocabulary and to keep the verdict words as detail fields, not new coarse refusal reasons. -->
### FR-015 Closed reasons and audit lines

- No new skip reason. Every deny keeps today's coarse reason: `not_approved` from `approval_of` (`predicates.py:282`), `implement_mover_unauthorized` from the mover check (`predicates.py:378`), and today's channel reasons in the plan route.
- Every approval decision line, accepted or denied, carries the decision source and the verdict as detail fields: `approver_source` (`role`, `static` or `none`) and `approver_detail` (the FR-003 verdict word: `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`, or `allowed`). This extends FR-016 to deny lines. The detail fields keep "not a holder" apart from "role source unreadable" without a new coarse reason.
- A role-read failure is named with the existing failure vocabulary of `github.py` (`rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, and the reply kinds `auth_failed` and `failed`), in a detail field `role_read_kind`, plus the detail `cannot_list` where FR-002 sets it. No raw API text, token or roster is written.
- A role refresh that ends unreadable writes one `warning` line per cycle with the reason `approver_roles_unreadable` (kind `warning`, exit 0), the one new entry in the closed table, beside the other warning reasons (`audit.py:119-123`).
- <!-- Provenance: new text from the invariant probe, INV-020 (I6). --> The unreadable roster is a cycle-level condition, not only a per-candidate `not_approved`: with `approver_roles` `"on"` the warning line is written once per cycle whether or not any candidate needed a role, and it carries `role_read_kind`, the `cannot_list` detail where set, and for `rate_limited` the wait of FR-018. A total outage therefore never looks like "nobody approved". The `status` output shows the latest such line.
- The runbook reason tables are updated (`docs/designs/issue-watcher-setup.md:388`, `:409`, and the warning table).

- AC-015.1: The audit schema test accepts the new warning reason and the new detail fields with their closed values, and rejects an unknown reason or detail value.
- AC-015.2: An unreadable role source with two role-only approved candidates gives two `not_approved` decision lines with `approver_detail` `roles_unreadable` and the read kind, and one warning line.
- AC-015.3: An unreadable role source in a cycle with no candidate still writes one `approver_roles_unreadable` warning line with its `role_read_kind`.

<!-- Provenance: base original (extended to deny lines by FR-015). -->
### FR-016 Approver source reported (Should)

The decision line of an accepted approval and the `stage-status` channel object carry the verdict source (`role` or `static`) as an optional field. This makes any widening visible per decision (section 6.4).

- AC-016.1: An accepted role approval shows `"approver_source": "role"` on its decision line and in `stage-status` JSON.

<!-- Provenance: base modified (G2). Reason: the static list stays a union (plan G2), so the report of static ids without a current role moves from a first-run Should to a Must in `check-config` as well; it is the owner's control over generated residue (debate C-003, X-002; INV-003). -->
### FR-017 Operator checks

- `check-config` (`cli.py:226-247`) and the first run (`first_run.py:230-245`) keep `warning: approver_is_launch_account`, now meaning "the launch account is in the static list and not excluded" (its only remaining path to approve under the Q1 default).
- <!-- Provenance: new text from the invariant probe, INV-011 (I11). --> The operator lines say what they measure. `approvers_file entries: <n>` (`cli.py:236`) becomes `approvers_file static_ids: <n>`, the number of ids in the file, followed by `approver_roles: <off|on>` and the roster line of FR-023, so a count of 0 is never read as "nobody can approve" or a count above 0 as "only these approve". The launch-account warning keeps its token and gains the path: `warning: approver_is_launch_account (static_list)` when the account is in the file, `(role_opt_in)` under opt-in form B (FR-005). The runbook tables and the tests that match these lines are updated.
- `check-config` and the first run report `approvers_file_ids_without_role: <count>` followed by one `approvers_file_id_without_role: <id>` line per id: the static ids that are not current role holders, from the roster read of FR-023. This is the owner's list to prune after the upgrade, because files generated before FR-014 still hold maintainers copied at generation time, and those ids keep approving after a demotion through the static path (section 8, R-3). The report is the only control the union rule offers for that residue; the stricter rule is owner decision Q5 (section 10).
- When the roster read of FR-023 is unreadable, the report prints `approvers_file_ids_without_role: unknown` with the read kind, never a count of 0.
- <!-- Provenance: incorporated from variant C, section 6 "Warnings that change meaning" (N5). --> Every operator warning about approval describes effective authority, the answer the membership function would give now, not only presence in the file. When a check has not read GitHub, or the read failed, it reports role eligibility as `unknown`; `unknown` is never printed or treated as an all-clear. If a later owner decision (Q1) lets the launch account approve by role, the launch-account warning is printed whenever that account can approve under the active policy, whether through the file or a role. The warning text says that a shared login cannot tell a person from an automated process using that login.

- <!-- Provenance: incorporated from variant B, OQ-5 and OQ-6 (N7). --> Transition report. `check-config` compares the authority set with `approver_roles` `"off"` (today's set: file ids minus exclusions) and with `"on"` (FR-003 over the current roster), whatever the current value of the key, and prints one `approver_gains_authority: <id>` line per id that gains authority and one `approver_loses_authority: <id>` line per id that loses it (for example an excluded file id that could re-arm an Implement move today, FR-004), followed by the two counts. The owner reads this report before setting the key to `"on"` (FR-020). If the roster read fails, the report says `transition: incomplete` with the read kind and lists no gains; an incomplete report is not a basis for activation.

- AC-017.1: With a legacy file holding {11, 99} and role set {11}, `check-config` and the first run print `approvers_file_ids_without_role: 1` and `approvers_file_id_without_role: 99`.
- AC-017.2: With the same file and an unreadable roster, both print `approvers_file_ids_without_role: unknown` and the read kind.
- AC-017.3: File {11, 99}, roster {11, 12, 13}, excluded {13}, no launch account among them: `check-config` prints `approver_gains_authority: 12` and no line for 13 or 99; with an unreadable roster it prints `transition: incomplete`.

<!-- Provenance: base modified (G3). Reason: the base stopped the whole cycle on a rate-limited role read, which contradicted NFR-004 (static list keeps working); the plan picks NFR-004: the cycle never stops for a role read (Round 2 A, INV-005). -->
### FR-018 Rate limit on the role read

A `rate_limited` role read, or any other failed role read, makes the role source unreadable for that snapshot (FR-002, `role_state` `rate_limited` or `unreadable`). The cycle continues: static ids keep approving, role-only actors are denied (FR-003 row 5), and every other step of the cycle runs as today. The cycle never stops because of a role read.

- The role read is not retried inside the cycle or the verb; the next cycle or invocation reads again.
- The role read does not set `next_permitted_at` and does not call the stop path used for the account read (`cycle.py:815-821`). It records the wait that `rate_limit_wait` would compute (`github.py:555-568`) as a detail field of the cycle warning line (FR-015), so the operator sees when the read may succeed.
- If the same rate limit also hits the cycle's own reads, those reads keep today's handling: the account read stops the cycle (`cycle.py:815-821`) and a per-issue read stops through `_val` (`cycle.py:901-911`). The role read adds no stop of its own.
- In an `issue_pipeline` verb a rate-limited role read makes the role source unreadable (FR-002) and the verdicts report it.

- AC-018.1: A rate-limited maintain read with a `Retry-After: 120` header: the role source is unreadable with kind `rate_limited`; a static approver is accepted in the same cycle; a role-only approver is `not_approved` with the unreadable detail; one warning line names `rate_limited` and a wait of 120 s; `next_permitted_at` is not changed by the role read; the cycle does not stop with `rate_limited`.

### FR-019 Documentation

<!-- Provenance: base modified (N3). Reason: AC-019.2 adds the activation procedure. -->
`docs/designs/issue-watcher-setup.md` section 3 (`:107-122`) states the new rule (role holders always approve, the file is an additional static list, exclusions win), R10 (`:763`) is marked closed for role holders, and FU-9 (`:802`) is closed or re-scoped to the token check in section 6.5.

- AC-019.1: The doc text names the two list reads, the fail-closed rule and the staleness bound of NFR-003.
- <!-- Provenance: incorporated from variant C, FR-006 and section 6 "Rollout and recovery" (N3). --> AC-019.2: The runbook states the activation procedure of FR-020 in order: install the new code on every host, run `check-config` and read the roster report (FR-023) and the transition report (FR-017), then set `approver_roles` to `on`; and the rollback: set it to `off`.

<!-- Provenance: incorporated from variant C, FR-006 and section 6, and variant B, OQ-6 (N3); key shape from the invariant probe, INV-019 (I4). New requirement, not tested in the debate. -->
### FR-020 Acknowledged activation: the `approver_roles` key

Installing the new code changes nothing for an existing config until the owner turns the role rule on.

- The config gains one optional top-level key, `approver_roles`, with the values `"off"` (the default when the key is absent) and `"on"`. Any other value is `config_invalid`.
- The key set is closed today (`_TOP_KEYS`, `cycle.py:59-72`) and old code refuses an unknown key (`cycle.py:223-227`). So the order is fixed: deploy the new code on every host first, then set the key. A config holding the key on a host with old code stops every cycle as `config_invalid`, which fails closed.
- With `"off"` the authority set is today's: no role read is made, FR-003 rows 5 and 6 are skipped (a non-static actor gets `not_member`), the approvers file must hold at least one id (`cycle.py:384-385`, unchanged for this value), and the plan route and `claim-status` give today's answers. One deliberate exception: the exclusion fix of FR-004 applies under both values, because it only removes authority that today's mover check grants by mistake.
- With `"on"` the role read runs and rows 5 and 6 apply; an approvers file with no ids is valid (FR-022).
- The acknowledgment is the owner's own edit of the config after reading the `check-config` transition report (FR-017) and a readable roster report (FR-023). The config file is the existing record of that choice; no new store or state key holds it.
- Rollback is setting the key to `"off"` (or removing it); no code is removed.
- The generator writes `approver_roles: "on"` into a new config, which it already creates with `enabled` false (`generate.py:252`); the owner's normal enable step is that config's activation.

- AC-020.1: An enabled config without the key, after the new code is installed: the cycle makes no role read (its `gh` call count equals today's) and every row of the T-PAR table gives today's answer, except the FR-004 mover-exclusion row, which now denies.
- AC-020.2: The same config with `approver_roles: "on"`: a role-only approver is accepted.
- AC-020.3: `approver_roles: "yes"`: `config_invalid`.
- AC-020.4: A config written by the generator holds `approver_roles: "on"` and `enabled: false`.
- AC-020.5: Changing `"on"` to `"off"` restores the AC-020.1 behaviour from the next cycle, with no other edit.

<!-- Provenance: new requirement from the invariant probe, INV-002 (HIGH) and INV-014 (I1). Not tested in the debate; DECISION-NEEDED (section 10, D-1). -->
### FR-021 Stored plan approval rows are re-judged at release

Today a stored plan approval row is released unless it is missing, invalid or `revoked` (`issue_pipeline/release.py:48-62`); no membership check runs at release. The row's evidence actor is a string checked only against an id-shaped pattern (`issue_pipeline/approval_record.py:313-334`), `record-create` passes `--actor` straight through (`issue_pipeline/cli.py:313-337`), and rows come from three channels, `label`, `comment` and `reply` (`approval_record.py:43`). So a row created by a person who is later demoted, or written for an actor no function ever judged, still releases the worker.

- With `approver_roles` `"on"` (FR-020), release builds a snapshot through the one builder (FR-010) for the configured repository, after its own `gh.user` read, and passes the actor of each evidence entry of the row through the membership function (FR-003). An actor that is not a positive decimal account id is FR-003 row 1 (`invalid_actor`).
- The row is released only when at least one evidence entry names an actor that the function allows now. Otherwise release refuses with one new release reason, `approval-actor-not-allowed`, and the verdict word of the last entry checked as detail.
- A refused row stays on disk unchanged: release changes no state, does not revoke and writes no evidence, so a later promotion, a readable roster or a new approval can release it.
- With `"off"` release is unchanged from today (FR-020).

- AC-021.1: A row whose only evidence actor is `22`, recorded while 22 held maintain; 22 is demoted; release refuses with `approval-actor-not-allowed`, and the row file is byte-identical afterwards.
- AC-021.2: A row with evidence actors `22` (demoted) and `11` (static): released.
- AC-021.3: A row whose only evidence actor is `abc`: refused, detail `invalid_actor`.
- AC-021.4: An unreadable role source: a row whose only actor is role-only is refused with detail `roles_unreadable`; a row whose actor is static is released.
- AC-021.5: With `approver_roles` `"off"`: release gives today's result for every row of the AC-021.1 to AC-021.4 fixtures.

<!-- Provenance: new requirement from the invariant probe, INV-010 (HIGH) (I3); builds on the base FR-014 and on variant C, FR-006. Not tested in the debate; it loosens a security validator, so it is DECISION-NEEDED (section 10, D-2). -->
### FR-022 An empty static list is valid when the role rule is on

Today an approvers file with no id stops every cycle (`cycle.py:384-385`, raised at the start of `run`, `cycle.py:745-748`), and the generator skips a config with no approver (`generate.py:246-247`). A fresh role-only setup produces exactly that state.

- With `approver_roles` `"on"` (FR-020), `validate_approvers` accepts a file that holds no id: an empty file, or one with only comment and blank lines. Every other refusal stays: symlink, non-regular file, owner, mode, size, a line that is not an account id (`cycle.py:376-383`). `validate_approvers` takes the config's role rule as an input; with `"off"` it refuses an empty file as today.
- The generator may write such a file for a new config (FR-014, FR-020); `cycle.validate_approvers` on the generated file (`generate.py:273`) is called with the new config's role rule.
- `check-config` prints `warning: no_approver_evidence` when the static list is empty and the roster read (FR-023) is unreadable or finds no holder after exclusions and the launch-account rule. Nobody can approve in that state.
- An unreadable role source with an empty static list approves nobody (FR-003 rows 3 and 5); the cycle runs and records the FR-015 warning line, it does not stop.

- AC-022.1: `approver_roles` `"on"`, approvers file holding one comment line: `check-config` exits 0 and prints the no-id count (FR-017 wording); a role-only approver is accepted by a cycle.
- AC-022.2: `approver_roles` `"off"`, same file: `approvers_invalid`, as today.
- AC-022.3: `approver_roles` `"on"`, empty file, unreadable roster: `check-config` prints `warning: no_approver_evidence`; a cycle accepts nobody and writes one `approver_roles_unreadable` warning line.
- AC-022.4: `approver_roles` `"on"`, a file holding `12x`: `approvers_invalid`, as today.

<!-- Provenance: new requirement from the invariant probe, INV-022 (HIGH), and debate point A-001 (rollout gate) (I5). Not tested in the debate. -->
### FR-023 `check-config` reads the roster once

Nothing today checks that the watcher's token can list collaborators: `check-config` writes nothing and prints its count and warning from the file alone (`cli.py:226-247`). If the token cannot list, every role read fails closed and no role-only person is ever accepted.

- `check-config` (and the first run) performs one roster read through the same builder as the cycle (FR-010), whatever the value of `approver_roles`, and prints exactly one of: `approver_roles_read: readable (<n> holders)`, `approver_roles_read: unreadable (<kind>)`, or `approver_roles_read: token cannot list` (the `cannot_list` detail of FR-002). It still writes nothing.
- Setting `approver_roles` to `"on"` is gated on a `readable` report: the runbook step of FR-020 (AC-019.2) requires it, and with `"on"` and a report other than `readable` `check-config` prints `warning: approver_roles_on_unreadable`. The exit code stays 0 for a valid config, because a passing GitHub failure must not mark a valid config invalid.
- With `approver_roles` `"on"` and `owner_account_id` unset, `check-config` prints `warning: owner_account_id_unset`, because the standalone verbs then cannot tell the launch account (FR-005).
- The reports of FR-017 (ids without a role, transition) and FR-022 (no approver evidence) use this one read.

- AC-023.1: Fake list replies of {11, 12}: `approver_roles_read: readable (2 holders)`.
- AC-023.2: List call fails with `HTTP 403` and no rate text: `approver_roles_read: token cannot list`; with `"on"` also `warning: approver_roles_on_unreadable`; exit 0.
- AC-023.3: List call times out: `approver_roles_read: unreadable (gh_timeout)`.
- AC-023.4: No file under the config or state directory changes during `check-config`.

<!-- Provenance: new requirement from the invariant probe, INV-018 (I9). Not tested in the debate. -->
### FR-024 The verbs report their evidence time and role state

`stage-status` and `claim-status` read roles on their own, under the caller's token and budget (`issue_pipeline/cli.py:573-583`; `claim_status.py:118-119`). Parity of the function does not give parity of the evidence: a verb may report "accepted" while the next cycle denies, or the reverse, and a roster unreadable for one token may be readable for another.

- Both verbs add to their JSON output: `approver_evidence_read_at` (the snapshot's `read_at`), `approver_role_state` (`ok`, `unreadable`, `rate_limited` or `off`), `role_read_kind` when not `ok`, and `launch_account` (`known` or `unknown`, FR-005).
- Both add the fixed note `approver_evidence: verb_snapshot`, meaning the answer reflects this invocation's own read and may disagree with the watcher's next cycle.
- The exit code and the existing fields are unchanged; the verbs stay read-only reports.

- AC-024.1: `claim-status` with a readable roster: the output holds `approver_role_state: ok`, an ISO time in `approver_evidence_read_at` and `approver_evidence: verb_snapshot`.
- AC-024.2: `stage-status` with the list call failing as `cannot_list`: `approver_role_state: unreadable`, `role_read_kind: failed`, exit 0.

---

<!-- Provenance: base original (section intro). -->
## 3. Non-functional requirements

<!-- Provenance: base modified (N14, I8). Reason: fallback cost and an explicit shared-call bound. -->
### NFR-001 Cost per cycle

- Normal case: 2 GitHub calls per cycle per repository (one page each for maintain and admin).
- Worst case: `2 x PAGE_CAP` = 10 calls (`github.py:48`); beyond that the snapshot is unreadable (FR-002).
- The calls are counted as shared calls (`CallBudget.spend_shared`, `github.py:593-595`), so they appear in the `gh_calls` total (`github.py:597-600`) but do not consume the per-issue `CALL_CAP` of 35 or its 4 reserved calls (`github.py:51-55`). Per-issue reads keep their full budget.
- Each `issue_pipeline` verb invocation adds the same 2 calls.
- <!-- Provenance: incorporated from variant C, FR-007 (N14). --> Fallback cost (section 4.3, Should): one call per distinct actor that reaches a membership decision, up to the measured cap, plus the failed list call that triggered it. These calls are shared calls too; they never take calls from the per-issue pool.
- <!-- Provenance: new text from the invariant probe, INV-012 (I8). --> Explicit cap: shared calls are counted but never refused (`github.py:593-595`), so the role read carries its own bound: at most `2 x PAGE_CAP` list calls per snapshot (the two reads), plus the measured fallback cap when the fallback runs, each call within the cycle deadline (`Deadline.timeout_for`, `cycle.py:443`; a started shared call is counted by `_tf_shared`, `cycle.py:637-642`). Reaching either bound makes the snapshot unreadable (`budget_exhausted` or `gh_timeout`). Role reads never call `CallBudget.spend` and never take calls from the per-issue pool of 31 non-reserved calls.
- AC: a fake runner that returns full pages forever stops after at most 10 list calls with the snapshot unreadable, and the per-issue `calls` counter is unchanged.
- AC: a test counts `gh` invocations for one dry-run cycle with one candidate and asserts the increase over today is exactly 2.

<!-- Provenance: base original. -->
### NFR-002 Rate limits

- At C cycles per hour per repository the added load is 2C requests per hour. Against GitHub's REST primary limit for an authenticated user (VERIFY the current figure on GitHub's rate-limit page; gate U-7 of section 11), this is a small share for any cron period of a minute or longer.
- A rate-limited role read never yields an approval (FR-002) and never causes a retry loop inside the cycle (FR-018).

<!-- Provenance: base original. -->
### NFR-003 Staleness bound

- A role change that GitHub's API already reports is honored by every cycle that starts after it. The worst-case lag is one cron period plus the running cycle's deadline, `DEADLINE_TOTAL_S` = 240 s (`cycle.py:41`), because a cycle that started before the change keeps its snapshot.
- Within one cycle, the time between the snapshot and the last decision is at most 240 s.
- GitHub's own delay between a role change and the API answer is outside this bound (VERIFY; not documented; gate U-6 of section 11).

<!-- Provenance: base modified (G3). Reason: one sentence ties NFR-004 to FR-018. -->
### NFR-004 Fail closed

- No code path turns an unreadable, partial or unknown role answer into an allow. Unknown fields, unknown `type` values and a missing or unknown `role_name` deny. <!-- Provenance: base modified (G1). Reason: post-merge contradiction fix; a missing optional boolean is no information under FR-001. --> A missing optional `permissions` boolean is no information, not a deny (FR-001).
- The static list does not depend on GitHub and keeps working when the role read fails, so an outage of the role read does not lock out the static approvers. <!-- Provenance: base modified (G3). Reason: ties NFR-004 to the resolved FR-018. --> This includes a rate-limited role read: the cycle continues (FR-018).

<!-- Provenance: base original. -->
### NFR-005 Maintainability

- One membership module, one builder, one verdict type. Adding a source (for example the protected store of issue 900) changes the builder and adds a field to the snapshot; no consumer changes.
- Pure decision code stays free of I/O, matching the split already used: pure checks in `predicates.py` and `stage_predicates.py` (module docstring, `stage_predicates.py:1-5`), typed reads in `github.py`.

<!-- Provenance: base original. -->
### NFR-006 No new persisted trust state

No new file, cache or state key holds role data. This keeps the trust-root surface that issue 900 is protecting from growing.

---

<!-- Provenance: base original (section intro). -->
## 4. Proposed approach and component boundaries

<!-- Provenance: base modified (I1, I5). Reason: a sentence after the diagram names the two callers not drawn; the diagram itself is base original. -->
### 4.1 Overview

```
            GitHub (2 list reads)          approvers file (static ids)
                    |                                |
        github.repo_role_holders()        cycle.validate_approvers()
                    \                                /
                     membership.build_snapshot(config, static_ids,
                                               runtime_account_id, runner,
                                               budget, timeout_for)
                                    |
                           ApproverSnapshot (immutable)
                                    |
                     membership.verdict(snapshot, actor_id)
          /                   |                     |                    \
 predicates.approval_of  predicates.implement_   stage_predicates.   claim_status
 (cycle: approve,        mover_check             _is_allowed_actor   (via approval_of)
  revalidate, retry)     (cycle: re-arm)         (plan route)
```

Two more callers are not drawn: the release of stored plan approval rows (FR-021) and `check-config` (FR-023) both build a snapshot and call `verdict`.

<!-- Provenance: base modified (G1, N1, N14, I1, I4, I5). Reason: rows updated for the `role_name` rule, the evidence binding fields and the activation key; rows added for the fallback read, the release re-check and the `check-config` report. -->
### 4.2 Components

| Component | Where | Responsibility | I/O |
|---|---|---|---|
| `repo_role_holders` | `src/superclaude/cli/issue_watch/github.py`, beside the other typed reads | The two paged list reads of FR-001 (decision on `role_name`, booleans as a check) and the FR-002 classification, including its own `cannot_list` detection; returns a `Read` whose value is a `frozenset[int]`, or a failed `Read` with its kind | GitHub, through the runner |
| `actor_role` (Should) | `src/superclaude/cli/issue_watch/github.py` | The per-actor fallback read of section 4.3 with its identity checks; one actor per call | GitHub, through the runner |
| `ApproverSnapshot` | new `src/superclaude/cli/issue_watch/membership.py` | Frozen dataclass: `repo`, `host`, `static_ids`, `role_rule` (`off`, `on`, FR-020), `role_ids` (None when unreadable or off), `role_state` (`ok`, `unreadable`, `rate_limited`, `off`), `role_read_kind`, `excluded_ids`, `launch_ids`, `read_at` | none |
| `verdict(snapshot, actor_id)` | `membership.py` | The FR-003 precedence; returns `Verdict(allowed, reason, source)` | none (pure) |
| `build_snapshot(...)` | `membership.py` | Calls `repo_role_holders`, applies FR-005, packs the snapshot | GitHub, through the read |
| Consumers | `predicates.py`, `stage_predicates.py`, `cycle.py`, `issue_pipeline/cli.py`, `claim_status.py` | Take a snapshot instead of a set; call `verdict` | unchanged |
| Release re-check | `src/superclaude/cli/issue_pipeline/release.py` | Re-judges the evidence actors of a stored plan approval row before release (FR-021) | GitHub, through `build_snapshot` |
| `check-config` roster report | `src/superclaude/cli/issue_watch/cli.py` | One roster read and the reports of FR-017 and FR-023; writes nothing | GitHub, through `build_snapshot` |

Why a separate module: `issue_pipeline` already imports `issue_watch.github` and `issue_watch.predicates` (`claim_status.py:22-23`, `issue_pipeline/cli.py:18-19`), so a module inside `issue_watch` is reachable by every consumer with no new dependency direction. A smaller option is to put `ApproverSnapshot` and `verdict` at the top of `predicates.py`; it saves one file but mixes the source scaffolding (which issue 900 will extend) into the pure predicate module. This spec recommends the separate module; either satisfies the FRs.

<!-- Provenance: base modified (G1, G5, N14). Reason: `role_name` rule, fallback trigger, per-actor fallback. -->
### 4.3 GitHub evidence read

- Endpoint: `GET repos/<owner>/<name>/collaborators?permission=<maintain|admin>&affiliation=all&per_page=100&page=<n>`.
- Documented facts (GitHub REST docs, read 2026-12-03): for an organization-owned repository the list includes outside collaborators, direct members, members with access through teams (child teams included), members with access through default organization permissions, and organization owners; `role_name` is the highest role after all grants (repository, team, organization, enterprise); the `permissions` hash holds the base-role booleans; `per_page` maximum is 100; the caller must have write, maintain or admin on the repository and, for an organization repository, be an organization member; classic tokens need `read:org` and `repo`; fine-grained tokens need Metadata read.
<!-- Provenance: base modified (G1). Reason: the decision field changes from the booleans to `role_name` (Round 2 A, debate C-001 and X-003, INV-006). -->
- Why `role_name` and not the `permissions` booleans: `role_name` is a required field of the list row and names the highest role after all grants (debate X-003, Round 2 A); `permissions.maintain` is an optional key, so a decision on it would deny a correct row that omits it. The exact-name rule denies custom repository roles, even one built on maintain; custom-role equivalence is outside this issue (section 9). The booleans stay as a consistency check where present (FR-001).
- Why two filtered reads: the docs do not say whether `permission=maintain` returns only maintainers or maintainers and above (VERIFY, section 11). Reading both filters and checking `role_name` per row is correct under either meaning. A row present in both reads (if the filter means "and above") is one id in the union, not a repeat: the repeat check of FR-002 applies within one read only (`github.py:741-756`). If the design stage verifies "and above", the admin read can be dropped (saving 1 call), changing only `repo_role_holders`.

<!-- Provenance: incorporated from variant C, section 4.1, section 4.3 and FR-007 (N14); trigger per G5 (INV-005). (Should) -->
- Documented fallback, per-actor read (Should). When the list call fails with the detail `cannot_list` (FR-002: `HTTP 403` without rate-limit text, or `HTTP 404`), and only then, the builder may resolve the actors of the current cycle one by one with "Get repository permissions for a user" (`GET repos/<owner>/<name>/collaborators/<login>/permission`), using the login carried by the event as a lookup key only. A response is evidence for an actor only when: it is a complete 200; `user` is not null; `user.id` is a positive non-Boolean integer equal to the event's actor id; `user.type` is `User`; `role_name` is exactly `maintain` or `admin`; and the legacy `permission` field agrees (`maintain` maps to `write`, `admin` to `admin`, documented). Any other answer denies that actor only; one actor's failure does not void another actor's complete answer. Each distinct actor is read at most once per cycle or verb invocation, failures included.
- The fallback's cap on distinct actors per cycle is set from measurement during rollout (the count of distinct approving actors per cycle on the deployed hosts), not from the unmeasured guesses of 8 or 20 in the variants. An actor past the cap is denied with `role_read_kind` `budget_exhausted`. Until the cap is measured the fallback stays off, and a host whose token cannot list approves through the static list only.
- The fallback is not triggered by `scope_missing`, because `classify` cannot return that kind for a REST list call (FR-002, INV-005). The fine-grained token permission of the per-user endpoint is UNVERIFIED (section 11, U-5).

<!-- Provenance: base original. -->
### 4.4 Cache and refresh shape

- Scope: one snapshot per watcher cycle, one per `issue_pipeline` verb invocation.
- Storage: memory only (NFR-006). No time-to-live logic is needed, because a snapshot never outlives its cycle or process.
- Refresh trigger: cycle start (after the login step). There is no separate scheduler and no background refresh.
- Failure: the snapshot carries `role_state`; the verdict reads it (FR-003 row 5).

<!-- Provenance: base original. -->
### 4.5 Extension seam (issue 900 and later sources)

`build_snapshot` is the only place that knows where ids come from. Issue 900 replaces the loader that fills `static_ids` (today `validate_approvers` on `approvers_file`) with its protected-store loader. A later source (for example a team allow-list) adds one field and one precedence row. Consumers and their tests do not change. The parity tests (section 7) are the guard that the seam stays the only path.

---

<!-- Provenance: base original (section intro); summarised for the owner in section 10. -->
## 5. Resolution of the six open questions

<!-- Provenance: base modified (N10). Reason: the two opt-in forms from variant B, OQ-1. -->
### Q1. Launch account under "maintainers and admins always approve" (DECISION-NEEDED)

- **Recommended default:** the launch account never approves through the role path (FR-005). The only way it approves is the current explicit opt-in: listed by hand in the static file, not excluded, with the `approver_is_launch_account` warning.
- <!-- Provenance: incorporated from variant B, OQ-1 (N10). --> **Opt-in form, also for the owner:** form A, hand-listing in the static file (today, no code); or form B, the optional key `approval_launch_account_allowed` (default false), which lets the launch account approve through its role. Form B needs a config schema change; form A needs none. Both keep the warning and lose to an exclusion.
- **Why:** the owner and the AI helpers share one login (issue 722; R19 at `docs/designs/issue-watcher-setup.md:772`). That login is the launch account and holds admin, so the role rule alone would make every agent action under it count as an owner approval.
- **Consequence of the other choice (accept it when it holds maintain or admin):** an agent session could set `Approved` and the watcher would launch on it; the Implement re-arm would accept any move by the shared login that has no newer advance marker (`cycle.py:1073-1078`); in the plan route an approval by the host login is only flagged, never denied (`stage_predicates.py:29-31`), so plan approval would collapse to "the agent approved its own plan". The human gate would depend only on the agent not doing so.

<!-- Provenance: base original. -->
### Q2. Order against issue 900 (DECISION-NEEDED)

- **Recommended default:** land 753 first. Its core (role read, snapshot, single verdict, parity tests) does not touch the file format. Issue 900 then changes one loader inside `build_snapshot` (section 4.5) and protects a list that FR-014 has already shrunk to the fixed logins and exceptions.
- **Consequence of the other choice (follow 900's protected store first):** 753 waits on 900's open decisions; the demotion gap (R10) and the missing exclusion in the mover check (FR-004) stay open longer; and 900 must first protect a file whose maintainer rows 753 will then remove.

<!-- Provenance: base original. -->
### Q3. Live read per approval or one refresh per cycle (DECISION-NEEDED)

- **Recommended default:** one refresh per cycle (and per verb invocation), held in memory (section 4.4).
- **Cost:** 2 calls per cycle, outside the per-issue budget (NFR-001). **Staleness:** at most one cron period plus 240 s (NFR-003). **Failure:** one unreadable snapshot denies all role-only approvals in that cycle, with one warning line and one decision line per affected candidate (FR-015).
- **Consequence of the other choice (live read per approval):** with `MAX_CANDIDATES` = 10 (`cycle.py:34`) and three re-checks per launched candidate (`cycle.py:984-995`, `:1261-1269`, `:1344-1352`) it costs up to tens of calls that would compete with the 31 non-reserved per-issue calls (`github.py:51-55`) or require a new budget class; it gains only seconds of freshness inside a 240 s cycle; and it needs the per-user endpoint, which brings the problems listed under Q4.

<!-- Provenance: base modified (G1, N14). Reason: decision on `role_name`; fallback named; VERIFY items point to section 11. -->
### Q4. Which GitHub read supplies role evidence

- **Recommendation:** the collaborators list with the two filters and a per-row `role_name` check (FR-001, section 4.3). Organization owners and team-derived access appear in that list for organization repositories, with the highest role after all grants (documented). <!-- Provenance: base modified (G1, N14). Reason: decision on `role_name`; per-actor read kept as a documented fallback. --> The decision is on the row's `role_name` (FR-001). The per-actor read is kept only as the documented fallback for a token that cannot list (section 4.3), with its own identity checks and a measured cap.
- **Consequence of the other choice (per-actor "Get repository permissions for a user"):** the path takes a login, not an id, so each check must also confirm that the returned user id equals the event's actor id (a renamed or reused login would otherwise bind to the wrong person); it costs one call per distinct actor per check; and its `permission` field maps maintain to `write` (documented), so a naive implementation either denies maintainers or, if it accepts `write`, widens approval to every writer. Only `role_name` is safe there, and custom roles make that a moving target.
- **VERIFY in design:** the filter meaning (exact or "and above"); whether a user-owned repository lists its owner and with which `role_name` (user-owned repositories have no maintain role); whether the Coder workspace token can call the list (FU-9, `docs/designs/issue-watcher-setup.md:802`). <!-- Provenance: base modified (G1). Reason: `role_name` replaces the boolean; the items are rollout gates. --> These are gates U-1, U-4 and U-3 of section 11.

<!-- Provenance: base modified (G2, I2). Reason: the debate (C-003, X-002) favoured "static ids without a role grant nothing until confirmed"; the invariant probe (INV-003) found that a "confirmed" state has no home in today's code. The plan keeps the union plus a report as the default and records the stricter rule and its schema cost as an owner decision. -->
### Q5. Does the fixed-login list and the file stay (DECISION-NEEDED)

- **Recommended default:** keep the file as an additional static allow-list (union with the role set, exclusions still win), stop the generator from copying maintainers into it (FR-014), and report every static id that holds no current role in `check-config` and the first run (FR-017), with the gain and loss lists of the transition report (FR-017).
- **Why:** `approvers_file` is a required config key (`cycle.py:67`, `:280-282`), so removing it breaks every hand-written config; on a user-owned repository (no maintain role) the role rule adds nobody but the owner, who is the excluded launch account, so the file is the only way to name a second approver; and issue 900 is already designed around this list.
- **Why not the debate's stricter default now (INV-003):** the debate preferred "a static id that holds no current role grants nothing until the owner confirms it". Today's code has nowhere to keep "confirmed": the approvers file accepts only one bare decimal id per line, comments and blank lines aside (`cycle.py:376-383`); the config key set is closed (`cycle.py:59-72`, unknown keys refused at `cycle.py:223-227`); and `check-config` writes nothing (`cli.py:226`). Without a defined home the stricter rule either grants every file id (the hole stays) or none (hand-listed exceptions become impossible).
- **Consequence of the other choice (stricter: unconfirmed static ids grant nothing):** needs a schema change first, for example a new optional config key that lists confirmed ids, or a second line format in the approvers file; either touches the file that issue 900 is protecting, so it should be designed with 900. It closes the demotion hole for generated residue (R-3) without waiting for the owner to prune.
- **Consequence of the other choice (role rule replaces the file):** a config schema change and migration for every host; fixed logins without a role (for example a reviewer on a personal repository) lose approval; issue 900's scope changes from "protect the list" to "remove it".

<!-- Provenance: base original. -->
### Q6. Should plan approval accept the same set or a narrower one

- **Recommendation:** the same set through the same function (FR-008), with the widening made explicit rather than silent: it is stated in the PR description and the runbook (FR-019), and each accepted plan approval reports its source (FR-016).
- **How much it widens:** today the plan route accepts the file minus exclusions (`issue_pipeline/cli.py:523`), and generated files already hold the maintainers read at generation time (`generate.py:239-242`). The new rule adds admins (if the maintain filter is exact) and people promoted after generation, and removes people demoted after generation.
- **Consequence of the other choice (keep a narrower plan set):** a second membership rule, which is the defect class this issue removes (section 1.1, item 4); the same person could re-arm an Implement move but not approve the plan that precedes it, or the reverse; and the parity tests could no longer use one table.

---

<!-- Provenance: base original (section intro). -->
## 6. Security analysis

<!-- Provenance: base modified (G1, N12). Reason: unknown-value bullet updated; fail-closed matrix from variant B, section 6. -->
### 6.1 Fail closed

- Every non-`ok` outcome of either list read, and every shape fault, makes the role source unreadable (FR-002); unreadable denies (FR-003 row 5). There is no "use the last good snapshot" fallback, because a stale list is exactly the demotion bug.
- Partial pages are never merged: a page-2 failure discards page 1 (AC-002.1).
- The static list does not fail open on a GitHub failure; it simply does not depend on GitHub.
- <!-- Provenance: base modified (G1). Reason: the decision field is `role_name`; a missing optional boolean is no longer a fault. --> Unknown values deny: a new `type`, an unknown or missing `role_name`, an id outside the bound. A missing optional boolean is no information (FR-001).

<!-- Provenance: incorporated from variant B, section 6 "Failure-mode analysis" F1 to F12 (N12), adapted to the roster read of this specification. -->
Fail-closed matrix:

| # | Failure | Required behaviour | Basis |
|---|---|---|---|
| F1 | Role read fails (nonzero exit, timeout, spawn error, non-JSON, `errors` key) | Role source unreadable; role-only actors denied with today's coarse reason; read kind in the detail; static ids still approve | FR-002, FR-015, NFR-004 |
| F2 | Partial page or truncation (page cap, no short page, repeated id) | Unreadable; a partial list is never evidence of presence or absence | FR-002, AC-002.1 to AC-002.2 |
| F3 | Rate limit | Unreadable; no retry inside the cycle; the cycle continues; wait reported | FR-018 |
| F4 | Demotion after the snapshot (role changes between the read and the launch) | Bounded by NFR-003; a residual in line with accepted R15, under which an approval removed after the spawn has started cannot stop the session (`docs/designs/issue-watcher-setup.md:768`) | NFR-003, FR-013 |
| F5 | Promotion race | Harmless: denied now, accepted next cycle | FR-012 |
| F6 | Excluded id that is also admin | Denied by FR-003 row 2, before any role is consulted | FR-004 |
| F7 | Launch account with admin | Denied by FR-003 row 4 unless opted in (Q1) | FR-005 |
| F8 | Login renamed or reused, id differs | Decided by numeric id; in the fallback, a different `user.id` denies | FR-001, AC-002.6 |
| F9 | Unknown `role_name` or missing field | Row not a holder, or snapshot unreadable for a missing required field | FR-001, FR-002 |
| F10 | Actor is a bot, app or deleted user (id 0) | Denied by FR-003 row 1 and the existing actor-type checks | FR-003, section 6.5 |
| F11 | Budget or deadline exhausted before the read | Unreadable with `budget_exhausted` or `gh_timeout`; not a cycle error | NFR-001, FR-002 |
| F12 | `issue_pipeline` verb has no cycle clock | Its own 60 s total deadline for the role read | FR-011 |
| F13 | Token cannot list (plain 403 or 404) | Unreadable with detail `cannot_list`; per-actor fallback only where section 4.3 allows it; reported by `check-config` | FR-002, FR-023 |

<!-- Provenance: base original. -->
### 6.2 Exclusion override

- `approval_excluded_ids` is checked first after id validity (FR-003 row 2), in one place, for every consumer. This closes the current gap in the mover check (`predicates.py:382-405` with `cycle.py:1086-1090`).
- Exclusion beats the static list and the role set. The owner can deny a compromised admin account at once by adding its id, without waiting for a GitHub role change.

<!-- Provenance: base modified (N10, I7). Reason: opt-in form B and the standalone-verb launch account. -->
### 6.3 Launch account

- Under the Q1 default the launch account never approves through a role (FR-005). In the watcher the launch-account set includes the runtime authenticated id, not only `owner_account_id`, because `owner_account_id` may be unset in a hand-written config (`cycle.py:302`; it is compared only when set, `cycle.py:827`).
- The only remaining path is the explicit static opt-in with its standing warning (FR-017), or opt-in form B if the owner picks it (FR-005, Q1).
- <!-- Provenance: new text from the invariant probe, INV-007 (I7). --> In the watcher the runtime id is the watcher's own account. At a standalone verb it is the caller's token, so the verb uses `owner_account_id` as the launch account and does not treat a maintainer's own token as the launch account (FR-005, AC-005.4).

<!-- Provenance: base modified (G1, I10). Reason: custom roles now denied; retroactive effect documented. -->
### 6.4 Plan-approval widening

- The widening is bounded to "holders of maintain or admin, minus exclusions, minus the launch account", which is the owner's stated rule.
- It is visible: the runbook states it, and each accepted approval carries `approver_source` (FR-016), so an approval granted only by a role is distinguishable from one granted by the list in the audit trail and in `stage-status` output.
- <!-- Provenance: new text from the invariant probe, INV-001 (I10); matches variant C, section 9 "Historical approvals". --> Retroactive effect, accepted: membership is judged at evaluation time, not at event time (`predicates.py:279-280`). A person promoted later makes their older, otherwise valid approval events count from the next cycle. This is accepted and documented. It is bounded by the existing check that an approval older than the store's creation never counts (`approval_before_init`, `predicates.py:289-290`), and by the trigger-order check. Reconstructing the role at event time is out of scope (section 9).
- <!-- Provenance: base modified (G1). Reason: the exact `role_name` rule now denies custom roles. --> Custom repository roles do not count, even one built on maintain (FR-001, section 4.3): only the exact built-in names `maintain` and `admin` qualify. A person who holds only a custom role and should approve is listed in the static file. The runbook names this.

<!-- Provenance: base modified (G5). Reason: a REST 403 is detected as `cannot_list`, not `scope_missing`. -->
### 6.5 Token and identity

- The decision is by numeric account id from the event (`predicates.py:278-279`, `stage_predicates.py:139`), and the role set is a set of ids. No login string is trusted, so a login rename cannot move approval rights.
- The list endpoint needs the calling account to hold write or higher and, for an organization repository, organization membership, plus `read:org` for classic tokens (documented). <!-- Provenance: base modified (G5). Reason: a REST 403 does not classify as `scope_missing` (INV-005). --> If the token lacks it, the list call fails with a plain 403 or 404 that the role-read function marks `cannot_list` (FR-002), the role source is unreadable, and only the static list approves. The FR-015 warning line makes this state visible every cycle, and `check-config` reports it before activation (FR-023).
- Bots are excluded twice: by the row `type` check (FR-001) and by the existing actor-type checks (`predicates.py:275-277`, `predicates.py:400`, `stage_predicates.py:178`, `:207`).

---

<!-- Provenance: base modified (G3, G5, N9, N13, N14, I1 to I9). Reason: rows T-FAIL-1 to T-FAIL-3, T-PIPE-1 and T-GEN-2 updated; rows T-ISO and T-REPLAY incorporated from variant C, section 8 (N13); rows T-GEN-3, T-EMPTY, T-ACT, T-REL, T-CHK, T-STAT, T-LAUNCH-3, T-LAUNCH-4, T-COST-2 and T-FB added for the new requirements. -->
## 7. Test plan

All tests use the existing fake runner fixtures (argv in, canned reply out); none call GitHub.

| Id | Area | Case | Expected | Test file |
|---|---|---|---|---|
| T-ROLE-1 | read | maintain {11,12}, admin {12,13} | role set {11,12,13} | `tests/issue_watch/test_github.py` |
| T-ROLE-2 | read | rows from the maintain filter with `role_name` `write`, a custom name, or missing; a `maintain` row with `permissions.maintain` false; a `maintain` row without that key | not a holder; not a holder; unreadable; unreadable; holder (AC-001.2, AC-002.3) | `tests/issue_watch/test_github.py` |
| T-ROLE-3 | read | row `type` `Bot` | not a holder | `tests/issue_watch/test_github.py` |
| T-PROMO | promotion | cycle N deny, fixture adds id, cycle N+1 | accepted, no file change | `tests/issue_watch/test_cycle.py` |
| T-DEMO-1 | demotion | cycle N accept, fixture removes id, cycle N+1 new candidate | `not_approved` | `tests/issue_watch/test_cycle.py` |
| T-DEMO-2 | demotion | demoted id moves item to Implement | `implement_mover_unauthorized` | `tests/issue_watch/test_cycle.py` |
| T-DEMO-3 | demotion | retry re-check of an entry approved by the demoted id | `retry_not_attempted` | `tests/issue_watch/test_cycle.py` |
| T-FAIL-1 | failed read | maintain read `timeout` | role-only actor `not_approved` with `approver_detail` `roles_unreadable` and `role_read_kind` `gh_timeout`; static actor accepted; one `approver_roles_unreadable` warning line | `tests/issue_watch/test_cycle.py` |
| T-FAIL-2 | failed read | list call fails with `HTTP 403` and no rate text, or `HTTP 404` (detail `cannot_list`); and `HTTP 401` (`auth_failed`) | as T-FAIL-1; the cycle does not stop (AC-002.4, AC-002.5) | `tests/issue_watch/test_cycle.py` |
| T-FAIL-3 | failed read | `rate_limited` with `Retry-After` | cycle continues; role-only actor denied; static actor accepted; `next_permitted_at` unchanged; warning line names the wait (AC-018.1) | `tests/issue_watch/test_cycle.py` |
| T-FAIL-4 | failed read | non-JSON, or a row without `role_name` | unreadable (AC-002.3) | `tests/issue_watch/test_github.py` |
| T-PART-1 | partial page | page 1 full, page 2 `transient` | unreadable; page-1 ids not accepted | `tests/issue_watch/test_github.py` |
| T-PART-2 | partial page | five full pages | unreadable (page cap) | `tests/issue_watch/test_github.py` |
| T-PART-3 | partial page | repeated id across pages | unreadable | `tests/issue_watch/test_github.py` |
| T-EXCL-1 | excluded id | id in static, role and excluded | denied by all consumers | `tests/issue_watch/test_membership.py` (parity table) |
| T-EXCL-2 | excluded id | excluded static id moves to Implement (today's gap) | `implement_mover_unauthorized` | `tests/issue_watch/test_predicates.py` |
| T-LAUNCH-1 | launch account | admin launch account, not in static | denied, `launch_account` | `tests/issue_watch/test_predicates.py` |
| T-LAUNCH-2 | launch account | launch account in hand-written static | allowed, warning printed | `tests/issue_watch/test_first_run.py` |
| T-LAUNCH-3 | launch account | verb run with a maintainer's own token; verb run with the launch account's token; `owner_account_id` unset | AC-005.4 and AC-005.5 | `tests/issue_pipeline/test_claim_status.py`, `tests/issue_pipeline/test_stage_status.py` |
| T-LAUNCH-4 | launch account | opt-in form B, `approval_launch_account_allowed` true, launch account holds admin, not excluded; then excluded | allowed through the role path with the warning; denied `excluded` once excluded | `tests/issue_watch/test_membership.py` |
| T-PAR | parity | one actor table (static, role-only, excluded, launch, unknown, invalid id, roles unreadable) run through `approval_of`, `implement_mover_check`, the `stage_predicates` label channel and comment channel, and `claim_status` | identical allow or deny for every row and consumer | new `tests/issue_watch/test_membership.py` |
| T-ONE | single home | source scan for set-membership expressions outside the membership module | no hit (AC-003.1) | `tests/issue_watch/test_membership.py` |
| T-GEN-1 | generator | no maintainer read; fixed logins minus launch account | file written, possibly empty; no `no_approvers` skip | `tests/issue_watch/test_generate.py` |
| T-GEN-2 | validator | empty or comment-only approvers file, with `approver_roles` `"on"` and `"off"` | valid with `"on"`, `approvers_invalid` with `"off"`; other refusals unchanged (AC-022.1, AC-022.2, AC-022.4) | `tests/issue_watch/test_cycle.py` (`validate_approvers` section) |
| T-GEN-3 | generator | approvers file already exists | bytes, mode and mtime unchanged; `approvers_file_exists` (AC-014.3) | `tests/issue_watch/test_generate.py` |
| T-ACT-1 | activation | enabled config without `approver_roles`, new code | no role read; T-PAR rows give today's answers except the mover-exclusion row (AC-020.1) | `tests/issue_watch/test_cycle.py` |
| T-ACT-2 | activation | `"on"`, then back to `"off"` | role-only approver accepted with `"on"`; today's behaviour again with `"off"` (AC-020.2, AC-020.5) | `tests/issue_watch/test_cycle.py` |
| T-ACT-3 | activation | `approver_roles: "yes"`; generator output | `config_invalid`; generated config holds `"on"` and `enabled: false` (AC-020.3, AC-020.4) | `tests/issue_watch/test_cycle.py`, `tests/issue_watch/test_generate.py` |
| T-ACT-4 | activation | plan route with `"off"` and `"on"` | both channels refuse a role-only actor with `"off"`, both accept with `"on"` (AC-008.3) | `tests/issue_pipeline/test_stage_predicates.py` |
| T-REL-1 | release | AC-021.1 to AC-021.5 fixtures | as stated in each AC; refused rows byte-identical | `tests/issue_pipeline/test_release.py` |
| T-STAT-1 | verb evidence | `claim-status` readable; `stage-status` `cannot_list` | AC-024.1 and AC-024.2 | `tests/issue_pipeline/test_claim_status.py`, `tests/issue_pipeline/test_stage_status.py` |
| T-CHK-1 | `check-config` | readable, `cannot_list`, timeout replies; `"on"` with each | the three report lines and the warning of AC-023.1 to AC-023.3; exit 0; no file changes (AC-023.4) | `tests/issue_watch/test_cli.py` |
| T-CHK-2 | `check-config` | `"on"`, `owner_account_id` unset | `warning: owner_account_id_unset` | `tests/issue_watch/test_cli.py` |
| T-EMPTY | empty evidence | `"on"`, empty file, unreadable roster | `warning: no_approver_evidence` in `check-config`; cycle accepts nobody, does not stop (AC-022.3) | `tests/issue_watch/test_cycle.py` |
| T-COST | cost | one dry-run cycle, one candidate | exactly 2 more `gh` calls than baseline | `tests/issue_watch/test_cycle.py` |
| T-COST-2 | cost | full pages forever on both reads | at most 10 list calls, snapshot unreadable, per-issue `calls` unchanged (NFR-001) | `tests/issue_watch/test_github.py` |
| T-FB-1 | fallback (Should) | list call `cannot_list`; per-actor replies: matching id and `maintain`; null `user`; different `user.id`; `role_name` `write`; `maintain` with legacy `permission` `read` | only the first is evidence; the others deny that actor only; one read per distinct actor (section 4.3, AC-002.6) | `tests/issue_watch/test_github.py` |
| T-PIPE-1 | plan route | unreadable roles, role-only label actor | `actor-not-allowed` with `approver_detail` `roles_unreadable`, exit 0 (AC-008.2) | `tests/issue_pipeline/test_stage_predicates.py` |
| T-PIPE-2 | claim status | same parity rows | same `approval` word as the cycle | `tests/issue_pipeline/test_claim_status.py` |
| T-ISO-1 | isolation | same actor id holds `admin` in repository X and nothing in Y; one process builds both snapshots | X allows, Y denies; no snapshot is consulted for the other repository (AC-001.5) | `tests/issue_watch/test_membership.py` |
| T-ISO-2 | isolation | two API hosts with the same repository name | each snapshot used only for its host | `tests/issue_watch/test_membership.py` |
| T-ISO-3 | isolation | credential change between two verb invocations (different `gh.user`) | each invocation builds its own snapshot and launch-account set; nothing carries over | `tests/issue_pipeline/test_claim_status.py` |
| T-REPLAY-1 | integrity | crash between the role read and the commit of a decision (fault injected after the snapshot) | the next cycle reads roles again; no positive authority is reused; no duplicate entry or launch | `tests/issue_watch/test_cycle.py` |
| T-REPLAY-2 | integrity | duplicate approval event replayed after a successful launch | no second launch, no second evidence row; demoted approver at replay gives `retry_not_attempted` (AC-013.4) | `tests/issue_watch/test_cycle.py` |
| T-REPLAY-3 | integrity | role read fails before authorization, then succeeds next cycle | no entry written in cycle N; same event accepted in N+1 (AC-013.3) | `tests/issue_watch/test_cycle.py` |

Existing tests that pass `approvers=` as a set (`tests/issue_watch/test_predicates.py`, `tests/issue_pipeline/test_stage_predicates.py`, `tests/issue_pipeline/test_claim_status.py`) move to a snapshot helper that builds `static_ids` from the old set with a readable empty role set, so their outcomes are unchanged (AC-006.1).

---

<!-- Provenance: base modified (G1, I1, I3, I4, I5). Reason: R-1 and R-8 updated for the `role_name` rule; R-9 updated for FR-022; R-10 to R-12 added. -->
## 8. Risks

| Id | Risk | Effect | Mitigation |
|---|---|---|---|
| R-1 | The `permission=` filter meaning, user-owned repository behavior, or GitHub's propagation delay differ from this spec's reading | Admins missed or extra calls | Two filters plus the per-row `role_name` rule (section 4.3); rollout gates U-1, U-4 and U-6 (section 11) |
| R-2 | The workspace token cannot call the list endpoint (FU-9) | Role path always unreadable; only the static list approves | Fail closed by design; warning line every cycle; verify on a live host before enabling |
| R-3 | Files generated before FR-014 still hold maintainers copied at generation time | Those ids keep approving after demotion, through the static path | FR-017 report of static ids without a role; runbook step to prune; Q2 default lands 753 before 900 protects the file |
| R-4 | A large organization pushes a filtered list past 500 rows | Every role approval denied | Fail closed; filtering to maintain and admin keeps the list small in practice; the cap is one constant |
| R-5 | Shared owner and AI login (issue 722) | An agent can act as an approver if the launch account is accepted | Q1 default excludes it from the role path |
| R-6 | Issue 900 lands first and changes the static loader | Merge conflict in `cycle.py` and `issue_pipeline/cli.py` | All static loading moves into `build_snapshot`; the conflict is confined to one function |
| R-7 | Audit reason and schema changes ripple into the runbook tables and the dispatch reason table | Docs drift | FR-015 and FR-019 update them in the same change; schema tests pin the reasons |
| R-8 | A person who holds only a custom role built on maintain is denied by the exact `role_name` rule (FR-001) | A real approver is refused | Documented in the runbook; the owner lists such a person in the static file; `approver_source` and the detail field show the refusal per decision |
| R-9 | Relaxing the empty-file refusal (FR-022) hides an accidentally emptied file | Fewer approvers than intended | Relaxed only with `approver_roles` `"on"`; it can only remove approvers (fails closed); `check-config` prints the count and `warning: no_approver_evidence` when nobody can approve |
| R-10 | Re-judging stored plan rows at release (FR-021) refuses a plan whose approver was demoted after approving it | A released-looking plan waits; the owner may need to approve again | The row stays on disk; release names `approval-actor-not-allowed`; only with `approver_roles` `"on"`; owner decision D-1 |
| R-11 | A config with `approver_roles` reaches a host still running old code | Every cycle on that host stops as `config_invalid` | Deploy code first (FR-020, AC-019.2); the stop fails closed |
| R-12 | The deployed token cannot list collaborators (section 11, U-3) | Role path always unreadable; only static ids approve | `check-config` roster report (FR-023) before activation; the fallback of section 4.3 only after its cap is measured |

---

<!-- Provenance: base modified (G1, I10). Reason: two bullets added from variant C, section 10. -->
## 9. Out of scope

- Moving the static list to a protected store (issue 900).
- Separating the owner's login from the AI helpers' login (issue 722).
- Recalling or stopping work already launched when its approver is later demoted.
- <!-- Provenance: incorporated from variant C, section 10 (I10). --> Reconstructing a person's role at the time of an old approval event (section 6.4).
- Any disk cache, background refresher or cross-process sharing of role data.
- Team-based or per-issue approver rules, and any approver source other than repository roles and the static list.
- <!-- Provenance: incorporated from variant C, section 10 (G1). --> Custom-role equivalence: a custom repository role never counts as maintain or admin (FR-001).
- Changes to how an approval is expressed (the `Approved` field, the approval label, the `approved` comment forms).
- Branch protection or rulesets for the Coder repository (the Free-plan limit tracked in issue 839).
- Any outward GitHub action at this stage: this document is requirements and design input only.

---

<!-- Provenance: new section required by the merge instructions; collects the DECISION-NEEDED items of section 5 (base Q1, Q2, Q3; Q1 opt-in forms from variant B, OQ-1, N10; Q5 from G2 and I2) and the two new decisions of the plan (I1, I3). -->
## 10. Decisions for the owner

Each item below needs your answer in chat before the build starts. Each has a recommended default; accepting the default is a valid answer.

### Q1. May the launch account approve?

- **In plain English:** the account the watcher runs as is also the account you and the AI helpers share, and it is an admin. The rule "admins always approve" would let any agent session using that account approve its own work.
- **Recommended default:** no. The launch account never approves through its role (FR-005, FR-003 row 4). If you want it to approve, choose one opt-in form:
  - Form A, list it by hand in the approvers file (works today, no code change, the warning stays).
  - Form B, a new config key `approval_launch_account_allowed: true` (needs a config schema change and the deploy-code-first order of FR-020; the warning stays).
- **If you accept the default:** agent sessions under the shared login cannot approve issues, re-arm Implement moves or approve plans through the role.
- **If you choose form A:** the launch account approves because it is in the file; nothing else changes.
- **If you choose form B:** the launch account approves whenever it holds admin; one more config key to maintain; plan approval can again be "the agent approved its own plan" (section 5, Q1).

### Q2. Land issue 753 before or after issue 900?

- **In plain English:** issue 900 moves the approvers list into a protected store. This issue changes who counts as an approver. Which goes first?
- **Recommended default:** land 753 first (section 5, Q2).
- **If you accept the default:** the demotion gap and the missing exclusion in the Implement mover check close sooner; issue 900 then changes one loader inside `build_snapshot` and protects a smaller list.
- **If you choose 900 first:** 753 waits for 900's open decisions; 900 first protects a file whose maintainer rows 753 then removes.

### Q3. How often are roles read?

- **In plain English:** read the repository's maintainers and admins once at the start of each watcher run, or once for every single approval check?
- **Recommended default:** once per cycle (and once per verb run), kept in memory only (section 5, Q3; FR-011).
- **If you accept the default:** 2 extra GitHub calls per cycle in the normal case; a role change takes effect within one cron period plus 240 s.
- **If you choose a read per approval:** up to tens of calls per cycle that compete with the per-issue budget, a few seconds fresher, and the per-user endpoint with its login-to-id problems.

### Q5. What happens to the people already listed in the approvers file?

- **In plain English:** files generated before this change hold maintainers copied at that time. If such a person is demoted, the file still lets them approve.
- **Recommended default:** keep the file as an extra allow-list (anyone in it approves, plus every current maintainer and admin), and have `check-config` list every file id that holds no current role and the ids that gain or lose authority, so you can prune (FR-017, section 5, Q5).
- **If you accept the default:** nothing breaks; a demoted person who is still in the file keeps approving until you remove them, and the report tells you who they are.
- **If you choose the stricter rule (file ids without a role count only after you confirm them):** that closes the gap without waiting for you to prune, but there is nowhere in today's code to record "confirmed" (INV-003): it needs a config schema change or a new file line format, best designed together with issue 900.
- **If you choose "roles only, no file":** a config schema change and migration on every host, and a personal repository loses its only way to name a second approver.

### D-1. Re-check stored plan approvals at release (new, from the invariant probe)

- **In plain English:** a plan approval is stored on disk and later used to release the worker. Today nothing checks, at release, whether the person who approved is still allowed. This merge adds that check (FR-021).
- **Recommended default:** yes, with `approver_roles` `"on"`: release only when at least one stored approver is allowed now; a refused row stays on disk unchanged.
- **If you accept the default:** a plan approved by someone who was demoted before release waits until a current approver approves it again; one new release reason, `approval-actor-not-allowed`.
- **If you decline:** stored rows keep releasing as today, so a demoted person's earlier plan approval still releases work (the INV-002 gap stays), and "demoted people lose approval within one cycle" is not true for plan release.

### D-2. Allow an approvers file with no ids (new, from the invariant probe)

- **In plain English:** today an empty approvers file stops the watcher. With roles read live, a fresh setup can rightly have nobody in the file. This merge loosens that check, only when the role rule is on (FR-022).
- **Recommended default:** yes, only with `approver_roles` `"on"`; every other file check stays; `check-config` warns when neither the file nor the roles give anyone authority.
- **If you accept the default:** a role-only setup works; an accidentally emptied file no longer stops the watcher, but it can only remove approvers, never add one, and `check-config` shows it.
- **If you decline:** every host must keep at least one id in the file (for example a fixed login), the generator must keep refusing to write an empty file, and a personal repository whose only admin is the excluded launch account cannot be set up role-only.

<!-- Provenance: new section required by the merge instructions; lists every item marked UNVERIFIED in the debate (debate-transcript, Round 2 documentation evidence; invariant probe summary) and the base's VERIFY items, as rollout gates. -->
## 11. Unverified facts (rollout gates)

None of these is a fact this specification relies on. Each is a gate: it must be checked, on a deployed host or against GitHub's documentation, before `approver_roles` is set to `"on"` there (FR-020). The design fails closed if any of them turns out differently.

| Id | Unverified item | Why it matters | Gate before activation | Until verified |
|---|---|---|---|---|
| U-1 | Whether the list filter `permission=maintain` matches exactly or "maintain and above" | Decides whether the admin read can be dropped | Compare the two filtered reads on a test repository with a known admin | Read both filters (FR-001); no change needed |
| U-2 | Which list-row schema keys are optional or required: `permissions.maintain` and `permissions.triage` reported optional, `role_name` reported required, `user` nullable in the per-user endpoint (read from fetched summaries by two advocates; the third could not confirm) | Decides whether the `role_name` rule and the "absent key is no information" rule fit every real row | Record real list rows from the deployed host as fixtures | A row without `role_name` makes the snapshot unreadable (FR-002) |
| U-3 | Whether the deployed token can list collaborators: write or higher on the repository, organization membership for an organization repository, `read:org` and `repo` for a classic token, Metadata read for a fine-grained token | Without it no role-only person is ever accepted | `check-config` prints `approver_roles_read: readable` on the host (FR-023) | Role path unreadable; static ids only |
| U-4 | What a user-owned repository reports for its owner: whether the owner appears in the list and with `role_name` `admin` | Decides whether role-only works at all on a personal repository | One list read on a personal test repository | The file stays the way to name approvers (Q5) |
| U-5 | The caller access and fine-grained token permission of the per-user endpoint "Get repository permissions for a user" | Needed before the per-actor fallback (section 4.3) can be turned on | Read the endpoint's documentation section and one live call with the deployed token | Fallback off |
| U-6 | GitHub's delay between a role change and the API answer | Adds to the staleness bound of NFR-003 | Promote and demote on a test repository and time the change | Bound stated without it |
| U-7 | The current REST primary rate limit for an authenticated user | Confirms the 2C calls per hour of NFR-002 are a small share | Read GitHub's rate-limit page at build time | Fail closed on `rate_limited` (FR-018) |
| U-8 | Consistency of a multi-page list under concurrent role changes | A change during paging can repeat or skip a row | None needed for safety; repeat and skip both fail closed (FR-002) | Accepted residual |
| U-9 | That no served repository has more than 500 maintain or admin holders | Past 500 every role approval is denied | Count holders on each served repository at activation | Fail closed (R-4) |

---

## Appendix A. Evidence table

<!-- Provenance: incorporated from variant B, section 4 "Evidence table" (N8). Rows E1 to E30 are B's claims with B's verified flag; paths are rewritten relative to `src/superclaude/cli/` unless they start with `docs/` or `tests/`. Rows E31 onward are code facts the merge added (from the invariant probe); each was re-read in this checkout on 2026-12-03. -->

Paths are relative to `src/superclaude/cli/` unless they start with `docs/` or `tests/`. "Re-read at merge" means the cited lines were read again in this checkout at HEAD `c3b20c856` on 2026-12-03.

| # | Claim | File:line | Verified (source) | Re-read at merge |
|---|---|---|---|---|
| E1 | Generator reads `collaborators?permission=maintain&per_page=100` with `--method GET` and a jq id projection, no `--paginate` | `issue_watch/generate.py:117-126` | yes (B) | yes |
| E2 | `_maintainers` returns None on a non-list, a non-dict row, a duplicate or a missing id; it cannot tell that more than 100 rows existed | `issue_watch/generate.py:172-179` | yes, truncation gap inferred (B) | yes |
| E3 | Approver set is fixed logins plus maintainers, minus the launch account; empty means skip `no_approvers` | `issue_watch/generate.py:233-247` | yes (B) | yes |
| E4 | File written once with `O_EXCL`, mode 600; an existing config or approvers file blocks regeneration | `issue_watch/generate.py:185-189`, `:211-214`, `:268` | yes (B) | yes |
| E5 | `validate_approvers` refuses symlink, non-regular, wrong owner, group or other writable, oversize, bad line, empty | `issue_watch/cycle.py:323-386` | yes (B) | partly (`:323-326`, `:376-386`) |
| E6 | Cycle loads approvers once per run and stores `self.approvers` | `issue_watch/cycle.py:609`, `:746` | yes (B) | yes |
| E7 | `approval_of` denies on id not in approvers or id in excluded; also needs `User`, login not `[bot]`, int id | `issue_watch/predicates.py:274-282` | yes (B) | yes |
| E8 | `implement_mover_check` has no excluded parameter; its test is `actor_id in approvers` | `issue_watch/predicates.py:382-405` | yes (B) | yes (`:382-384`, `:395-405`) |
| E9 | Cycle passes the raw `self.approvers` to the mover check | `issue_watch/cycle.py:1086-1090` | yes (B) | yes |
| E10 | Cycle passes `excluded_ids=cfg.approval_excluded_ids` to `approval_of` at three sites | `issue_watch/cycle.py:994`, `:1268`, `:1351` | yes (B) | yes |
| E11 | `_is_allowed_actor` is `account_id is not None and account_id in approvers` | `issue_pipeline/stage_predicates.py:131-139` | yes (B) | yes |
| E12 | `_is_allowed_actor` is used on the label and comment channels | `issue_pipeline/stage_predicates.py:180`, `:207-208` | yes (B) | yes |
| E13 | `stage-status` loader subtracts the excluded ids | `issue_pipeline/cli.py:512-525` | yes (B) | yes |
| E14 | `claim-status` loader passes the raw set and the excluded ids separately | `issue_pipeline/cli.py:744-765`; `issue_pipeline/claim_status.py:57-58`, `:134-136` | yes (B) | yes |
| E15 | `approval_excluded_ids` is a config list of ints from 1 to 10**20-1 | `issue_watch/cycle.py:268-273`, `:306` | yes (B) | yes |
| E16 | `approver_is_launch_account` warning in `check-config` and the first run | `issue_watch/cli.py:243-247`; `issue_watch/first_run.py:242-245` | yes (B) | yes |
| E17 | `PAGE_SIZE=100`, `PAGE_CAP=5`, `CALL_CAP=35`, `RESERVED_CALLS=4` | `issue_watch/github.py:45`, `:48`, `:51`, `:54` | yes (B) | yes |
| E18 | `_rest_read` pages to `PAGE_CAP`; a duplicate id or no short page ends as `incomplete` | `issue_watch/github.py:729-765` | yes (B) | partly (`:741-765`) |
| E19 | `CallBudget.spend_shared` counts shared calls and never refuses | `issue_watch/github.py:574-600` | yes (B) | yes |
| E20 | A rate limit in a GraphQL reply is kind `rate_limited` | `issue_watch/github.py:406-412`, `:768-775` | yes (B) | yes |
| E21 | Label and status events carry `actor_id`, `actor_login`, `actor_type`; comments carry `author_*` | `issue_watch/predicates.py:101-128`; `issue_pipeline/stage_predicates.py:58-69` | yes (B) | yes |
| E22 | Cycle deadline 240 s, `GH_TIMEOUT_S` 20 s | `issue_watch/cycle.py:37`, `:41`, `:427-446` | yes (B) | yes |
| E23 | R10 accepts demotion staleness; R19 names #753 and the shared owner and AI login | `docs/designs/issue-watcher-setup.md:763`, `:772` | yes (B) | yes |
| E24 | FU-9 "Approver role check (T14)" is the deferred follow-up; T14 is residual in v1 | `docs/designs/issue-watcher.md:681`, `:886` | yes (B) | yes |
| E25 | Docs say only a person in the approvers file counts | `docs/designs/issue-watcher-setup.md:109`; `docs/designs/issue-watcher.md:980` | yes (B) | yes |
| E26 | No promotion or demotion test exists today | `tests/issue_watch` (name search only) | partly, bodies not all read (B) | no |
| E27 | The collaborator filter value `maintain` also returns admins, or not | GitHub API | UNVERIFIED | n/a, section 11 (U-1) |
| E28 | The per-user permission endpoint returns the role and the user id | GitHub API | UNVERIFIED in B; the debate confirmed `role_name` and a nullable `user` from the docs | n/a, section 11 (U-5) |
| E29 | Organization owners appear as admins; team-derived access appears with its effective role | GitHub API | documented per the debate (X-003); live behaviour UNVERIFIED | n/a, section 11 |
| E30 | Rate limit and pagination behaviour of the collaborators list | GitHub API | UNVERIFIED | n/a, section 11 |
| E31 | Release refuses only a missing, invalid or `revoked` plan approval row; it makes no membership re-check | `issue_pipeline/release.py:48-62` | merge (INV-002) | yes |
| E32 | Approval channels are `label`, `comment`, `reply`; row states are `recorded`, `instructed`, `acked`, `revoked` | `issue_pipeline/approval_record.py:43`, `:45` | merge (INV-014) | yes |
| E33 | `record_create` checks the actor only against an id-shaped pattern | `issue_pipeline/approval_record.py:313-334` | merge (INV-014) | yes |
| E34 | `record-create` passes `--actor` straight through | `issue_pipeline/cli.py:313-337` | merge (INV-014) | yes |
| E35 | The config key set is closed and an unknown key is refused | `issue_watch/cycle.py:59-72`, `:223-227` | merge (INV-003, INV-019) | yes |
| E36 | The approvers file accepts one bare decimal id per line (comments and blank lines skipped) and refuses a file with no id | `issue_watch/cycle.py:376-385` | merge (INV-003, INV-010) | yes |
| E37 | `classify` gives `auth_failed` for `HTTP 401`, `scope_missing` only for `INSUFFICIENT_SCOPES` or `read:project`, `rate_limited` only with rate text, else `transient` or `failed` | `issue_watch/github.py:406-410`, `:497-508` | merge (INV-005) | yes |
| E38 | `_val` stops the cycle on `rate_limited` and on `scope_missing` (as `project_read_failed`) | `issue_watch/cycle.py:901-911` | merge (INV-005) | yes |
| E39 | Shared reads map `scope_missing` to `project_read_failed` | `issue_watch/github.py:626-633` | merge (INV-005) | yes |
| E40 | Only the `enabled` flag gates a cycle | `issue_watch/cycle.py:743-744` | merge (INV-019) | yes |
| E41 | The generator writes a new config with `enabled` false | `issue_watch/generate.py:252` | merge (INV-019) | yes |
| E42 | A standalone verb builds its own `CallBudget`, reads `gh.user` with the running token, and takes the host login from it | `issue_pipeline/cli.py:573-583`; `issue_pipeline/claim_status.py:118-119` | merge (INV-007, INV-018) | yes |
| E43 | `check-config` writes nothing and prints its count and launch-account warning from the file | `issue_watch/cli.py:226-247` | merge (INV-011, INV-022) | yes |
| E44 | The audit reason table is closed; warning reasons are listed at its end | `issue_watch/audit.py:28`, `:119-123` | merge (INV-020) | yes |
| E45 | `issue_pipeline` uses a per-call timeout of 60 s | `issue_pipeline/cli.py:36`, `:528-529` | merge (B F12) | yes |
| E46 | `stage-status` reads the stored approval row and reports its state | `issue_pipeline/cli.py:556-560` | merge (INV-002) | yes |
| E47 | The account read of the login step, and the account id compared with `owner_account_id` only when set | `issue_watch/cycle.py:814`, `:826-828` | merge (INV-007) | yes |
