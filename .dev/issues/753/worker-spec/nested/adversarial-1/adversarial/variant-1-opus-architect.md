# Requirements Specification: Issue 753, always accept maintainers and admins as approvers

- Variant: 1
- Persona: architect (focus: maintainability and extension scaffolding)
- Inputs: `.dev/issues/753/worker-spec/seed-brief.md`, `.dev/issues/753/worker-spec/enrichment/codebase-context.md`, `.dev/issues/753/issue-summary.md`
- Code read at: worktree `issue-753`, HEAD `c3b20c856` (read only, no code changed)
- GitHub API facts: read from the GitHub REST documentation page "REST API endpoints for collaborators" on 2026-12-03. Facts not stated there are marked VERIFY.
- Stage: requirements and design only. Nothing here is built.

---

## 1. Problem and goals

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

### 1.2 Goals

- G1. A person who holds maintain or admin on the configured repository can approve with no file edit, from the first cycle that starts after GitHub reports the role.
- G2. A person who loses maintain or admin (and is not on the static allow-list) cannot approve from the first cycle that starts after GitHub reports the change.
- G3. A failed, truncated, rate-limited, malformed or out-of-budget role read never grants approval.
- G4. `approval_excluded_ids` denies in every consumer, over any role and over the static list.
- G5. One membership function decides for all consumers: the watcher approval check (with its revalidation and retry re-checks), the Implement re-arm mover check, and the `issue_pipeline` plan-approval route (plus `claim-status`, which reuses `approval_of`). Tests prove parity.
- G6. The design leaves a single seam where issue 900's protected store (or any later source) plugs in without touching the consumers.

### 1.3 Non-goals for this issue

See section 9.

---

## 2. Functional requirements

Priority: **Must** unless marked **Should**. Every requirement names its acceptance criteria (AC).

### FR-001 Role evidence read

The system reads the repository's maintain and admin holders from GitHub with the "List repository collaborators" endpoint, twice per refresh: once with `permission=maintain` and once with `permission=admin`, each with `affiliation=all&per_page=100` and an explicit `page=<n>`, through the existing runner (argv list, `--method GET`, no shell), the same way the other paged REST reads are built (`src/superclaude/cli/issue_watch/github.py:729-765`). Each row is projected to `id`, `type` and the two booleans `permissions.admin` and `permissions.maintain`. A row counts as a role holder only when its `id` is a positive integer within the existing id bound (`cycle.py:77`), `type` is `User`, and `permissions.admin` is true or `permissions.maintain` is true. The role set is the union of the qualifying ids from both reads.

- AC-001.1: A fixture where the maintain read returns ids {11, 12} and the admin read returns {12, 13}, all with matching booleans, yields the role set {11, 12, 13}.
- AC-001.2: A row returned by the `maintain` filter whose `permissions.maintain` and `permissions.admin` are both false is not a role holder (guards against a filter whose meaning is broader than expected or changes).
- AC-001.3: A row with `type` `Bot` or `Organization` is not a role holder.
- AC-001.4: Every argv carries `--method GET` and names the configured `repo` (not a hard-coded repository).

### FR-002 Fail-closed read classification

A role read is **readable** only when every page of both reads is an `ok` reply with valid JSON of the expected shape, no id repeats, and the last page holds fewer than `PAGE_SIZE` rows within `PAGE_CAP` pages (`github.py:45-49`). Any other outcome (timeout, transient, auth or scope failure, rate limit, non-JSON, a malformed row, a repeated id, the page cap reached, or no time left in the cycle deadline) makes the whole role source **unreadable** for that snapshot. A partial result is never used.

- AC-002.1: Page 1 full (100 rows), page 2 fails with `transient`: role source unreadable; no id from page 1 is accepted through the role path.
- AC-002.2: Five full pages (page cap reached): unreadable.
- AC-002.3: One row missing `permissions`: unreadable (the whole snapshot, not just the row).
- AC-002.4: A `scope_missing` reply (token lacks `read:org` or the account is not an organization member): unreadable.

### FR-003 One membership function

There is exactly one function that answers "may this account id approve now", defined once and imported by every consumer. Its inputs are one immutable approver snapshot (section 4.2) and an actor id. It returns a closed verdict: `allowed` (boolean), `reason` (closed word) and `source` (`role`, `static` or none). Precedence, first match wins:

1. actor id not a positive `int`: deny, `invalid_actor`
2. actor id in `approval_excluded_ids`: deny, `excluded`
3. actor id in the static allow-list: allow, source `static`
4. actor id in the launch-account set (FR-005): deny, `launch_account`
5. role source unreadable: deny, `roles_unreadable`
6. actor id in the role set: allow, source `role`
7. otherwise: deny, `not_member`

- AC-003.1: A source-scan test asserts that no module under `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/` other than the membership module contains an `in approvers` test or a `- config.approval_excluded_ids` expression.
- AC-003.2: A table test covers all seven rows above and the precedence between them (for example: excluded and static, excluded and role, launch account and static).

### FR-004 Exclusion overrides every role and every list

`approval_excluded_ids` is applied inside the membership function only (FR-003 row 2), so every consumer gets it, including the Implement re-arm mover check, which lacks it today (`predicates.py:382-405`, `cycle.py:1086-1090`).

- AC-004.1: An id that is in the static list, in the role set and in `approval_excluded_ids` is denied by the watcher approval check, the mover check, both plan-approval channels and `claim-status`.
- AC-004.2: Regression test for the current gap: an excluded id in the static file that moves an issue to Implement yields `implement_mover_unauthorized`.

### FR-005 Launch account

The launch-account set is the runtime authenticated account id (the G1 read, `cycle.py:826`; `gh.user` in `issue_pipeline/cli.py:574` and `claim_status.py:119`) plus `owner_account_id` when it is set (`cycle.py:107`, `:302`). Under the recommended default of Q1 (section 5), an id in the launch-account set is never allowed through the role path. It is still allowed through the static list, which keeps today's hand-written opt-in with its warning (R33, `cli.py:237-247`).

- AC-005.1: The launch account holds admin, is not in the static list, and sets `Approved`: `not_approved`, verdict reason `launch_account`.
- AC-005.2: The launch account is in a hand-written static file and not excluded: allowed, and `check-config` still prints `warning: approver_is_launch_account`.
- AC-005.3: If the owner chooses the other branch of Q1, only row 4 of FR-003 changes; AC-005.1 flips and every other test is unchanged.

### FR-006 Watcher approval check uses the function

`approval_of` (`predicates.py:241-293`) takes the snapshot instead of `approvers` plus `excluded_ids`, and calls the membership function at its actor check (`predicates.py:274-282`). All three cycle call sites use the same snapshot: first approval (`cycle.py:984-995`), the pre-launch revalidation (`cycle.py:1261-1269`) and the retry re-check (`cycle.py:1344-1352`).

- AC-006.1: Existing `tests/issue_watch/test_predicates.py` cases keep their outcomes when the old `approvers={APPROVER_ID}` fixture is replaced by a snapshot with static ids {APPROVER_ID} and an empty readable role set.
- AC-006.2: A role-only approver (not in the file) passes all three call sites in one cycle.

### FR-007 Implement re-arm mover check uses the function

`implement_mover_check` (`predicates.py:382-405`) takes the snapshot and calls the membership function for `newest.actor_id`, keeping its other conditions (Project, status Implement, not automated, `User`). Its skip reason stays `implement_mover_unauthorized` (`predicates.py:378`) for every deny, so the audit table is unchanged for this consumer.

- AC-007.1: A role-only maintainer's manual move to Implement re-arms.
- AC-007.2: A move by a demoted former maintainer (role set no longer holds the id, static list does not) gives `implement_mover_unauthorized`.

### FR-008 Plan-approval route uses the function

`_is_allowed_actor` (`stage_predicates.py:131-139`) delegates to the membership function for both the label channel (`stage_predicates.py:180`) and the comment channel (`stage_predicates.py:207-208`). A deny for `roles_unreadable` surfaces as the channel reason `actor-roles-unreadable`; every other deny keeps today's reasons (`actor-not-allowed`, `author-not-allowed`).

- AC-008.1: The same actor table as AC-003.2 gives the same allow or deny on the label channel and the comment channel as on `approval_of`.
- AC-008.2: `stage-status` JSON for an unreadable role source shows `"reason": "actor-roles-unreadable"` for a role-only actor and stays exit 0 (the verb is a read-only report).

### FR-009 `claim-status` uses the function

`ClaimInputs` (`claim_status.py:51-60`) carries the snapshot instead of `approvers` and `excluded_ids`; `claim_status` passes it to `approval_of` (`claim_status.py:129-137`).

- AC-009.1: `claim-status` and the watcher cycle agree on `approval` for every row of the parity table (section 7, T-PAR).

### FR-010 One builder for the snapshot

One builder function produces the snapshot from: the validated config, the static ids from `validate_approvers` (`cycle.py:323-385`), the runtime account id, the runner, a call budget and a timeout source. The two `issue_pipeline` loaders stop assembling sets themselves: the subtraction at `issue_pipeline/cli.py:523` and the separate `excluded_ids` at `issue_pipeline/cli.py:750-760` are replaced by the builder.

- AC-010.1: `_load_stage_inputs` and `_load_claim_inputs` no longer return or hold a bare `frozenset[int]` of approvers.
- AC-010.2: A single unit test of the builder covers readable, unreadable and rate-limited role reads.

### FR-011 Snapshot lifetime and placement

- The watcher builds the snapshot once per cycle, after the login step (`cycle.py:811-828`, which supplies the runtime account id) and before any candidate is examined. All decisions in that cycle, including the pre-launch revalidation, use that one snapshot.
- Each `issue_pipeline` verb invocation builds its own snapshot once, after its `gh.user` read.
- The snapshot is held in memory only. It is never written to disk and never read from a cache file.

- AC-011.1: A cycle with five candidates performs exactly one role refresh (two list reads when each fits one page).
- AC-011.2: No file under the state directory or config directory changes because of the role read (asserted by comparing the directory listing and mtimes before and after a dry-run cycle).

### FR-012 Promotion within one cycle

- AC-012.1: Cycle N: actor 21 is not a role holder and its approval is `not_approved`. Between cycles the fixture adds 21 to the maintain read. Cycle N+1 accepts the same approval event (if all other checks pass) with no file change.

### FR-013 Demotion within one cycle

- AC-013.1: Cycle N accepts actor 22 through the role path. Between cycles 22 disappears from both reads. Cycle N+1: a new candidate approved by 22 is `not_approved`; a re-arm move by 22 is `implement_mover_unauthorized`; the retry re-check of an entry approved by 22 gives `retry_not_attempted` (`cycle.py:1353-1358`).
- AC-013.2: An already launched issue is not recalled (out of scope, section 9); the requirement covers new decisions only.

### FR-014 Generator writes the static list only

`ensure_config` stops reading maintainers (`generate.py:239-242`; `argv_maintainers` at `generate.py:117-126`; `_maintainers` at `generate.py:172-179`). The generated file holds the fixed logins of the defaults (`src/superclaude/cli/issue_watch/defaults.py:28`) minus the launch account. Because roles now arrive live, an empty static list is valid:

- the generator no longer skips with `no_approvers` (`generate.py:246-247`, reason text at `src/superclaude/cli/issue_watch/dispatch.py:92`) and writes an empty file (or a file with one comment line);
- `validate_approvers` no longer refuses a file with no ids (`cycle.py:384-385`); every other check (symlink, owner, mode, size, line format) stays.

- AC-014.1: Generation with fixed logins equal to only the launch account produces a config and an approvers file with no ids, and `check-config` exits 0 with `approvers_file entries: 0`.
- AC-014.2: The skip reason `maintainers_read_failed` (`generate.py:240-241`) is no longer produced; the dispatch reason table and its test are updated.

### FR-015 Closed reasons and audit lines

- New skip reason `approver_roles_unreadable` (kind `skip`, exit 0) in `src/superclaude/cli/issue_watch/audit.py` (same table shape as `audit.py:81`), produced by `approval_of` when the verdict is `roles_unreadable`. All other denies keep `not_approved` (`predicates.py:282`).
- A role refresh that ends unreadable (and not rate-limited) writes one `warning` line per cycle with reason `approver_roles_unreadable`.
- The runbook reason tables are updated (`docs/designs/issue-watcher-setup.md:388`, `:409`, and the warning table).

- AC-015.1: The audit schema test accepts the new reason and rejects an unknown one.
- AC-015.2: An unreadable role source with two role-only approved candidates gives two `approver_roles_unreadable` decision lines and one warning line.

### FR-016 Approver source reported (Should)

The decision line of an accepted approval and the `stage-status` channel object carry the verdict source (`role` or `static`) as an optional field. This makes any widening visible per decision (section 6.4).

- AC-016.1: An accepted role approval shows `"approver_source": "role"` on its decision line and in `stage-status` JSON.

### FR-017 Operator checks

- `check-config` (`cli.py:226-247`) and the first run (`first_run.py:230-245`) keep `warning: approver_is_launch_account`, now meaning "the launch account is in the static list and not excluded" (its only remaining path to approve under the Q1 default).
- (Should) The first run reports `approvers_file_ids_without_role: <count>`: the static ids that are not current role holders. This is the owner's list to prune after the upgrade, because files generated before FR-014 still hold maintainers copied at generation time, and those ids would keep approving after a demotion (section 8, R-3).

- AC-017.1: With a legacy file holding {11, 99} and role set {11}, the first run prints `approvers_file_ids_without_role: 1`.

### FR-018 Rate limit on the role read

A `rate_limited` role read in the watcher follows the G1 path: compute `rate_limit_wait` (`github.py:555-568`), store `next_permitted_at` and stop the cycle (`cycle.py:815-821`). In an `issue_pipeline` verb it makes the role source unreadable (FR-002) and the verdicts report it.

- AC-018.1: A rate-limited maintain read with a `Retry-After: 120` header stops the cycle with `rate_limited` and sets `next_permitted_at` to now + 120 s.

### FR-019 Documentation

`docs/designs/issue-watcher-setup.md` section 3 (`:107-122`) states the new rule (role holders always approve, the file is an additional static list, exclusions win), R10 (`:763`) is marked closed for role holders, and FU-9 (`:802`) is closed or re-scoped to the token check in section 6.5.

- AC-019.1: The doc text names the two list reads, the fail-closed rule and the staleness bound of NFR-003.

---

## 3. Non-functional requirements

### NFR-001 Cost per cycle

- Normal case: 2 GitHub calls per cycle per repository (one page each for maintain and admin).
- Worst case: `2 x PAGE_CAP` = 10 calls (`github.py:48`); beyond that the snapshot is unreadable (FR-002).
- The calls are counted as shared calls (`CallBudget.spend_shared`, `github.py:593-595`), so they appear in the `gh_calls` total (`github.py:597-600`) but do not consume the per-issue `CALL_CAP` of 35 or its 4 reserved calls (`github.py:51-55`). Per-issue reads keep their full budget.
- Each `issue_pipeline` verb invocation adds the same 2 calls.
- AC: a test counts `gh` invocations for one dry-run cycle with one candidate and asserts the increase over today is exactly 2.

### NFR-002 Rate limits

- At C cycles per hour per repository the added load is 2C requests per hour. Against GitHub's REST primary limit for an authenticated user (VERIFY the current figure on GitHub's rate-limit page), this is a small share for any cron period of a minute or longer.
- A rate-limited role read never yields an approval (FR-002) and never causes a retry loop inside the cycle (FR-018).

### NFR-003 Staleness bound

- A role change that GitHub's API already reports is honored by every cycle that starts after it. The worst-case lag is one cron period plus the running cycle's deadline, `DEADLINE_TOTAL_S` = 240 s (`cycle.py:41`), because a cycle that started before the change keeps its snapshot.
- Within one cycle, the time between the snapshot and the last decision is at most 240 s.
- GitHub's own delay between a role change and the API answer is outside this bound (VERIFY; not documented).

### NFR-004 Fail closed

- No code path turns an unreadable, partial or unknown role answer into an allow. Unknown fields, unknown `type` values and missing booleans deny.
- The static list does not depend on GitHub and keeps working when the role read fails, so an outage of the role read does not lock out the static approvers.

### NFR-005 Maintainability

- One membership module, one builder, one verdict type. Adding a source (for example the protected store of issue 900) changes the builder and adds a field to the snapshot; no consumer changes.
- Pure decision code stays free of I/O, matching the split already used: pure checks in `predicates.py` and `stage_predicates.py` (module docstring, `stage_predicates.py:1-5`), typed reads in `github.py`.

### NFR-006 No new persisted trust state

No new file, cache or state key holds role data. This keeps the trust-root surface that issue 900 is protecting from growing.

---

## 4. Proposed approach and component boundaries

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

### 4.2 Components

| Component | Where | Responsibility | I/O |
|---|---|---|---|
| `repo_role_holders` | `src/superclaude/cli/issue_watch/github.py`, beside the other typed reads | The two paged list reads of FR-001 and the FR-002 classification; returns a `Read` whose value is a `frozenset[int]`, or a failed `Read` | GitHub, through the runner |
| `ApproverSnapshot` | new `src/superclaude/cli/issue_watch/membership.py` | Frozen dataclass: `static_ids`, `role_ids` (None when unreadable), `role_state` (`ok`, `unreadable`, `rate_limited`), `excluded_ids`, `launch_ids`, `read_at` | none |
| `verdict(snapshot, actor_id)` | `membership.py` | The FR-003 precedence; returns `Verdict(allowed, reason, source)` | none (pure) |
| `build_snapshot(...)` | `membership.py` | Calls `repo_role_holders`, applies FR-005, packs the snapshot | GitHub, through the read |
| Consumers | `predicates.py`, `stage_predicates.py`, `cycle.py`, `issue_pipeline/cli.py`, `claim_status.py` | Take a snapshot instead of a set; call `verdict` | unchanged |

Why a separate module: `issue_pipeline` already imports `issue_watch.github` and `issue_watch.predicates` (`claim_status.py:22-23`, `issue_pipeline/cli.py:18-19`), so a module inside `issue_watch` is reachable by every consumer with no new dependency direction. A smaller option is to put `ApproverSnapshot` and `verdict` at the top of `predicates.py`; it saves one file but mixes the source scaffolding (which issue 900 will extend) into the pure predicate module. This spec recommends the separate module; either satisfies the FRs.

### 4.3 GitHub evidence read

- Endpoint: `GET repos/<owner>/<name>/collaborators?permission=<maintain|admin>&affiliation=all&per_page=100&page=<n>`.
- Documented facts (GitHub REST docs, read 2026-12-03): for an organization-owned repository the list includes outside collaborators, direct members, members with access through teams (child teams included), members with access through default organization permissions, and organization owners; `role_name` is the highest role after all grants (repository, team, organization, enterprise); the `permissions` hash holds the base-role booleans; `per_page` maximum is 100; the caller must have write, maintain or admin on the repository and, for an organization repository, be an organization member; classic tokens need `read:org` and `repo`; fine-grained tokens need Metadata read.
- Why the `permissions` booleans and not `role_name`: a custom repository role has its own `role_name` but still reports the base booleans, so a custom role built on maintain is counted, and an unknown `role_name` cannot widen the set.
- Why two filtered reads: the docs do not say whether `permission=maintain` returns only maintainers or maintainers and above (VERIFY). Reading both filters and checking the booleans per row is correct under either meaning. If the design stage verifies "and above", the admin read can be dropped (saving 1 call), changing only `repo_role_holders`.

### 4.4 Cache and refresh shape

- Scope: one snapshot per watcher cycle, one per `issue_pipeline` verb invocation.
- Storage: memory only (NFR-006). No time-to-live logic is needed, because a snapshot never outlives its cycle or process.
- Refresh trigger: cycle start (after the login step). There is no separate scheduler and no background refresh.
- Failure: the snapshot carries `role_state`; the verdict reads it (FR-003 row 5).

### 4.5 Extension seam (issue 900 and later sources)

`build_snapshot` is the only place that knows where ids come from. Issue 900 replaces the loader that fills `static_ids` (today `validate_approvers` on `approvers_file`) with its protected-store loader. A later source (for example a team allow-list) adds one field and one precedence row. Consumers and their tests do not change. The parity tests (section 7) are the guard that the seam stays the only path.

---

## 5. Resolution of the six open questions

### Q1. Launch account under "maintainers and admins always approve" (DECISION-NEEDED)

- **Recommended default:** the launch account never approves through the role path (FR-005). The only way it approves is the current explicit opt-in: listed by hand in the static file, not excluded, with the `approver_is_launch_account` warning.
- **Why:** the owner and the AI helpers share one login (issue 722; R19 at `docs/designs/issue-watcher-setup.md:772`). That login is the launch account and holds admin, so the role rule alone would make every agent action under it count as an owner approval.
- **Consequence of the other choice (accept it when it holds maintain or admin):** an agent session could set `Approved` and the watcher would launch on it; the Implement re-arm would accept any move by the shared login that has no newer advance marker (`cycle.py:1073-1078`); in the plan route an approval by the host login is only flagged, never denied (`stage_predicates.py:29-31`), so plan approval would collapse to "the agent approved its own plan". The human gate would depend only on the agent not doing so.

### Q2. Order against issue 900 (DECISION-NEEDED)

- **Recommended default:** land 753 first. Its core (role read, snapshot, single verdict, parity tests) does not touch the file format. Issue 900 then changes one loader inside `build_snapshot` (section 4.5) and protects a list that FR-014 has already shrunk to the fixed logins and exceptions.
- **Consequence of the other choice (follow 900's protected store first):** 753 waits on 900's open decisions; the demotion gap (R10) and the missing exclusion in the mover check (FR-004) stay open longer; and 900 must first protect a file whose maintainer rows 753 will then remove.

### Q3. Live read per approval or one refresh per cycle (DECISION-NEEDED)

- **Recommended default:** one refresh per cycle (and per verb invocation), held in memory (section 4.4).
- **Cost:** 2 calls per cycle, outside the per-issue budget (NFR-001). **Staleness:** at most one cron period plus 240 s (NFR-003). **Failure:** one unreadable snapshot denies all role-only approvals in that cycle, with one warning line and one decision line per affected candidate (FR-015).
- **Consequence of the other choice (live read per approval):** with `MAX_CANDIDATES` = 10 (`cycle.py:34`) and three re-checks per launched candidate (`cycle.py:984-995`, `:1261-1269`, `:1344-1352`) it costs up to tens of calls that would compete with the 31 non-reserved per-issue calls (`github.py:51-55`) or require a new budget class; it gains only seconds of freshness inside a 240 s cycle; and it needs the per-user endpoint, which brings the problems listed under Q4.

### Q4. Which GitHub read supplies role evidence

- **Recommendation:** the collaborators list with the two filters and per-row boolean checks (FR-001, section 4.3). Organization owners and team-derived access appear in that list for organization repositories, with the highest role after all grants (documented).
- **Consequence of the other choice (per-actor "Get repository permissions for a user"):** the path takes a login, not an id, so each check must also confirm that the returned user id equals the event's actor id (a renamed or reused login would otherwise bind to the wrong person); it costs one call per distinct actor per check; and its `permission` field maps maintain to `write` (documented), so a naive implementation either denies maintainers or, if it accepts `write`, widens approval to every writer. Only `role_name` is safe there, and custom roles make that a moving target.
- **VERIFY in design:** the filter meaning (exact or "and above"); whether a user-owned repository lists its owner and reports `permissions.maintain` (user-owned repositories have no maintain role); whether the Coder workspace token can call the list (FU-9, `docs/designs/issue-watcher-setup.md:802`).

### Q5. Does the fixed-login list and the file stay

- **Recommendation:** keep the file as an additional static allow-list (union with the role set, exclusions still win), and stop the generator from copying maintainers into it (FR-014).
- **Why:** `approvers_file` is a required config key (`cycle.py:67`, `:280-282`), so removing it breaks every hand-written config; on a user-owned repository (no maintain role) the role rule adds nobody but the owner, who is the excluded launch account, so the file is the only way to name a second approver; and issue 900 is already designed around this list.
- **Consequence of the other choice (role rule replaces the file):** a config schema change and migration for every host; fixed logins without a role (for example a reviewer on a personal repository) lose approval; issue 900's scope changes from "protect the list" to "remove it".

### Q6. Should plan approval accept the same set or a narrower one

- **Recommendation:** the same set through the same function (FR-008), with the widening made explicit rather than silent: it is stated in the PR description and the runbook (FR-019), and each accepted plan approval reports its source (FR-016).
- **How much it widens:** today the plan route accepts the file minus exclusions (`issue_pipeline/cli.py:523`), and generated files already hold the maintainers read at generation time (`generate.py:239-242`). The new rule adds admins (if the maintain filter is exact) and people promoted after generation, and removes people demoted after generation.
- **Consequence of the other choice (keep a narrower plan set):** a second membership rule, which is the defect class this issue removes (section 1.1, item 4); the same person could re-arm an Implement move but not approve the plan that precedes it, or the reverse; and the parity tests could no longer use one table.

---

## 6. Security analysis

### 6.1 Fail closed

- Every non-`ok` outcome of either list read, and every shape fault, makes the role source unreadable (FR-002); unreadable denies (FR-003 row 5). There is no "use the last good snapshot" fallback, because a stale list is exactly the demotion bug.
- Partial pages are never merged: a page-2 failure discards page 1 (AC-002.1).
- The static list does not fail open on a GitHub failure; it simply does not depend on GitHub.
- Unknown values deny: a new `type`, a missing boolean, an id outside the bound.

### 6.2 Exclusion override

- `approval_excluded_ids` is checked first after id validity (FR-003 row 2), in one place, for every consumer. This closes the current gap in the mover check (`predicates.py:382-405` with `cycle.py:1086-1090`).
- Exclusion beats the static list and the role set. The owner can deny a compromised admin account at once by adding its id, without waiting for a GitHub role change.

### 6.3 Launch account

- Under the Q1 default the launch account never approves through a role (FR-005). The launch-account set includes the runtime authenticated id, not only `owner_account_id`, because `owner_account_id` may be unset in a hand-written config (`cycle.py:302`; it is compared only when set, `cycle.py:827`).
- The only remaining path is the explicit static opt-in with its standing warning (FR-017).

### 6.4 Plan-approval widening

- The widening is bounded to "holders of maintain or admin, minus exclusions, minus the launch account", which is the owner's stated rule.
- It is visible: the runbook states it, and each accepted approval carries `approver_source` (FR-016), so an approval granted only by a role is distinguishable from one granted by the list in the audit trail and in `stage-status` output.
- Custom repository roles built on maintain count (section 4.3). Whoever can create such a role (organization admins) can therefore add approvers; that is the same group that can already grant maintain, so this is not a new privilege, but the runbook names it.

### 6.5 Token and identity

- The decision is by numeric account id from the event (`predicates.py:278-279`, `stage_predicates.py:139`), and the role set is a set of ids. No login string is trusted, so a login rename cannot move approval rights.
- The list endpoint needs the calling account to hold write or higher and, for an organization repository, organization membership, plus `read:org` for classic tokens (documented). If the token lacks it, every read classifies as `scope_missing`, the role source is unreadable, and only the static list approves. The FR-015 warning line makes this state visible every cycle.
- Bots are excluded twice: by the row `type` check (FR-001) and by the existing actor-type checks (`predicates.py:275-277`, `predicates.py:400`, `stage_predicates.py:178`, `:207`).

---

## 7. Test plan

All tests use the existing fake runner fixtures (argv in, canned reply out); none call GitHub.

| Id | Area | Case | Expected | Test file |
|---|---|---|---|---|
| T-ROLE-1 | read | maintain {11,12}, admin {12,13} | role set {11,12,13} | `tests/issue_watch/test_github.py` |
| T-ROLE-2 | read | row from maintain filter with both booleans false | not a holder | `tests/issue_watch/test_github.py` |
| T-ROLE-3 | read | row `type` `Bot` | not a holder | `tests/issue_watch/test_github.py` |
| T-PROMO | promotion | cycle N deny, fixture adds id, cycle N+1 | accepted, no file change | `tests/issue_watch/test_cycle.py` |
| T-DEMO-1 | demotion | cycle N accept, fixture removes id, cycle N+1 new candidate | `not_approved` | `tests/issue_watch/test_cycle.py` |
| T-DEMO-2 | demotion | demoted id moves item to Implement | `implement_mover_unauthorized` | `tests/issue_watch/test_cycle.py` |
| T-DEMO-3 | demotion | retry re-check of an entry approved by the demoted id | `retry_not_attempted` | `tests/issue_watch/test_cycle.py` |
| T-FAIL-1 | failed read | maintain read `timeout` | role-only actor `approver_roles_unreadable`; static actor accepted; one warning line | `tests/issue_watch/test_cycle.py` |
| T-FAIL-2 | failed read | `scope_missing` | as T-FAIL-1 | `tests/issue_watch/test_cycle.py` |
| T-FAIL-3 | failed read | `rate_limited` with `Retry-After` | cycle stops `rate_limited`, `next_permitted_at` set | `tests/issue_watch/test_cycle.py` |
| T-FAIL-4 | failed read | non-JSON, or a row without `permissions` | unreadable | `tests/issue_watch/test_github.py` |
| T-PART-1 | partial page | page 1 full, page 2 `transient` | unreadable; page-1 ids not accepted | `tests/issue_watch/test_github.py` |
| T-PART-2 | partial page | five full pages | unreadable (page cap) | `tests/issue_watch/test_github.py` |
| T-PART-3 | partial page | repeated id across pages | unreadable | `tests/issue_watch/test_github.py` |
| T-EXCL-1 | excluded id | id in static, role and excluded | denied by all consumers | `tests/issue_watch/test_membership.py` (parity table) |
| T-EXCL-2 | excluded id | excluded static id moves to Implement (today's gap) | `implement_mover_unauthorized` | `tests/issue_watch/test_predicates.py` |
| T-LAUNCH-1 | launch account | admin launch account, not in static | denied, `launch_account` | `tests/issue_watch/test_predicates.py` |
| T-LAUNCH-2 | launch account | launch account in hand-written static | allowed, warning printed | `tests/issue_watch/test_first_run.py` |
| T-PAR | parity | one actor table (static, role-only, excluded, launch, unknown, invalid id, roles unreadable) run through `approval_of`, `implement_mover_check`, the `stage_predicates` label channel and comment channel, and `claim_status` | identical allow or deny for every row and consumer | new `tests/issue_watch/test_membership.py` |
| T-ONE | single home | source scan for set-membership expressions outside the membership module | no hit (AC-003.1) | `tests/issue_watch/test_membership.py` |
| T-GEN-1 | generator | no maintainer read; fixed logins minus launch account | file written, possibly empty; no `no_approvers` skip | `tests/issue_watch/test_generate.py` |
| T-GEN-2 | validator | empty approvers file | valid, count 0; other refusals unchanged | `tests/issue_watch/test_cycle.py` (`validate_approvers` section) |
| T-COST | cost | one dry-run cycle, one candidate | exactly 2 more `gh` calls than baseline | `tests/issue_watch/test_cycle.py` |
| T-PIPE-1 | plan route | unreadable roles, role-only label actor | `actor-roles-unreadable`, exit 0 | `tests/issue_pipeline/test_stage_predicates.py` |
| T-PIPE-2 | claim status | same parity rows | same `approval` word as the cycle | `tests/issue_pipeline/test_claim_status.py` |

Existing tests that pass `approvers=` as a set (`tests/issue_watch/test_predicates.py`, `tests/issue_pipeline/test_stage_predicates.py`, `tests/issue_pipeline/test_claim_status.py`) move to a snapshot helper that builds `static_ids` from the old set with a readable empty role set, so their outcomes are unchanged (AC-006.1).

---

## 8. Risks

| Id | Risk | Effect | Mitigation |
|---|---|---|---|
| R-1 | The `permission=` filter meaning, user-owned repository behavior, or GitHub's propagation delay differ from this spec's reading | Admins missed or extra calls | Two filters plus per-row booleans (section 4.3); VERIFY items in Q4 before build |
| R-2 | The workspace token cannot call the list endpoint (FU-9) | Role path always unreadable; only the static list approves | Fail closed by design; warning line every cycle; verify on a live host before enabling |
| R-3 | Files generated before FR-014 still hold maintainers copied at generation time | Those ids keep approving after demotion, through the static path | FR-017 report of static ids without a role; runbook step to prune; Q2 default lands 753 before 900 protects the file |
| R-4 | A large organization pushes a filtered list past 500 rows | Every role approval denied | Fail closed; filtering to maintain and admin keeps the list small in practice; the cap is one constant |
| R-5 | Shared owner and AI login (issue 722) | An agent can act as an approver if the launch account is accepted | Q1 default excludes it from the role path |
| R-6 | Issue 900 lands first and changes the static loader | Merge conflict in `cycle.py` and `issue_pipeline/cli.py` | All static loading moves into `build_snapshot`; the conflict is confined to one function |
| R-7 | Audit reason and schema changes ripple into the runbook tables and the dispatch reason table | Docs drift | FR-015 and FR-019 update them in the same change; schema tests pin the reasons |
| R-8 | Custom roles built on maintain widen approvers when an organization admin creates one | Unexpected approver | Documented as within the owner rule; `approver_source` shows it per decision |
| R-9 | Relaxing the empty-file refusal hides an accidentally emptied file | Fewer approvers than intended | It can only remove approvers (fails closed); `check-config` prints the count |

---

## 9. Out of scope

- Moving the static list to a protected store (issue 900).
- Separating the owner's login from the AI helpers' login (issue 722).
- Recalling or stopping work already launched when its approver is later demoted.
- Any disk cache, background refresher or cross-process sharing of role data.
- Team-based or per-issue approver rules, and any approver source other than repository roles and the static list.
- Changes to how an approval is expressed (the `Approved` field, the approval label, the `approved` comment forms).
- Branch protection or rulesets for the Coder repository (the Free-plan limit tracked in issue 839).
- Any outward GitHub action at this stage: this document is requirements and design input only.
