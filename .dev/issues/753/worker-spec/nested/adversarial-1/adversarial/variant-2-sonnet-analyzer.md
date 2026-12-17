# Specification: issue 753, always accept maintainers and admins (variant 2, analyzer)

Domain: architecture. Persona: analyzer. Stage: requirements and design only, no code.
Checkout: the issue-753 worktree, HEAD c3b20c856. All code paths below are relative to the package CLI directory (`src/<package>/cli/`) unless they start with `docs/` or `tests/`. Every code fact was read in this checkout.

## 1. Root cause

The owner's rule: every maintainer and admin of the repository can always approve issues for the watcher, a demoted person stops approving within one cycle, and a failed read is no approval.

The current design cannot meet this rule, for four traced reasons.

**RC-1. Role is sampled once, at file generation, and then frozen.** `issue_watch/generate.py` builds the approver set from fixed logins plus `collaborators?permission=maintain&per_page=100` (generate.py:233-242, argv at generate.py:117-126), removes the launch account (generate.py:243-245), and writes the result once with `O_EXCL` and mode 600 (generate.py:185-189, 268). `ensure_config` returns `exists` or `approvers_file_exists` when anything is already there (generate.py:211-214), so it never refreshes. A promoted person is absent until a human edits the file. A demoted person stays in it. The setup doc states this as accepted risk R10 (`docs/designs/issue-watcher-setup.md:763`) and defers it to follow-up FU-9, "Approver role check" (`docs/designs/issue-watcher.md:886`; threat T14 is "none in v1", line 681).

**RC-2. The decision test is "id in a frozen set", with no role input.** Three consumers each hold their own copy of that test:
- watcher approval: `issue_watch/predicates.py:279-280` (`actor_id not in approvers` or `in excluded_ids`);
- Implement re-arm mover: `issue_watch/predicates.py:401-402` (`newest.actor_id in approvers`);
- plan approval: `issue_pipeline/stage_predicates.py:131-139` (`_is_allowed_actor`), used on the label channel (stage_predicates.py:180) and the comment channel (stage_predicates.py:207-208).

**RC-3. The set is loaded once per process and the consumers disagree on exclusions.** The cycle stores `self.approvers = validate_setup(...)` once at the start of `run` (cycle.py:746; initial value at cycle.py:609). The file is read per process, not per decision, so even a regenerated file is seen only at the next start. Exclusion handling is not uniform:
- `approval_of` takes `excluded_ids` and denies them (predicates.py:249, 280); the cycle passes it (cycle.py:994, 1268, 1351).
- `implement_mover_check` has no `excluded_ids` parameter at all (predicates.py:382-405) and the cycle passes the raw set (cycle.py:1086-1090). So an excluded id that is in the file can still re-arm an Implement move. This is an existing gap that the rule "excluded always wins" exposes.
- `issue_pipeline/cli.py:523` subtracts the excluded ids before the set reaches the stage predicates; `cli.py:750-760` passes the raw set and the excluded ids side by side into `claim_status` (claim_status.py:57-58, 134-136). Two readers, two shapes.
- `_is_allowed_actor` has no exclusion input; it relies on the caller having subtracted.

**RC-4. The launch account is handled by three unrelated mechanisms.** The generator discards it (generate.py:243-245). `check-config` and `first_run` only warn `approver_is_launch_account` when it is in the file and not excluded (issue_watch/cli.py:243-247, first_run.py:242-245). `approval_excluded_ids` is the only enforcement and it is operator-set (cycle.py:268-273, 306). Under a dynamic role rule the generator discard disappears, so the launch account, if it holds maintain or admin, would become an approver by default. That silently widens authority and conflicts with the shared-login risk R19 (`docs/designs/issue-watcher-setup.md:772`, which names #753).

**Root cause in one sentence:** authority is stored as a snapshot of ids instead of derived from the actor's current repository role, and the snapshot is consulted by three separate code paths with different denial semantics.

## 2. Functional requirements

Definitions. *Role evidence*: a GitHub read showing an actor's current permission on the repository. *Qualifying role*: maintain or admin. *Membership function*: the single pure function `is_approver(actor, evidence, config) -> bool` proposed here.

**FR-001 One membership function.** One function decides approver membership. The watcher approval check, the Implement mover check and the plan-approval route (label and comment channels) all call it. No consumer keeps its own "id in set" test.
Acceptance: a search shows no `in approvers` membership test left in `predicates.py` or `stage_predicates.py`; a test runs all three consumers on one fixture and gets identical verdicts for every actor class in section 7.

**FR-002 Role grants approval.** An actor whose current role evidence is maintain or admin is an approver with no file edit.
Acceptance: with the file not listing the actor and evidence maintain, `approval_of` approves; same for admin; for write, triage and read it does not.

**FR-003 Promotion within one cycle.** An actor promoted to maintain or admin is accepted in the next cycle.
Acceptance: a fake read returns write in cycle N and maintain in cycle N+1; approval is denied in N and accepted in N+1 with no file change.

**FR-004 Demotion within one cycle.** An actor demoted below maintain is denied in the next cycle, even when their id is in the fixed allow-list or the file.
Acceptance: the file lists the id, evidence says write, decision is deny. This holds under the recommended answer to OQ-5.

**FR-005 Fail closed.** Any role read that failed, timed out, was rate limited, was malformed, was truncated (more pages than the cap, or no proof of completeness), holds a duplicate or non-integer id, or names an unknown role value gives "not an approver" for every actor that depended on that read. No fallback to a previous snapshot or to the file.
Acceptance: one test per failure class in section 6; each ends in the existing skip reason (`not_approved` or `implement_mover_unauthorized`) plus an audit reason that names the read failure.

**FR-006 Excluded ids always win.** An id in `approval_excluded_ids` is never an approver, whatever its role, for all three consumers.
Acceptance: an admin id that is also excluded is denied by `approval_of`, `implement_mover_check` and the plan route. This closes the gap in RC-3 for the mover check.

**FR-007 Actor must be a person account.** Only an actor with type `User`, a positive integer id and a login not ending in `[bot]` can qualify (keeps predicates.py:275-278 and 399-401 and stage_predicates.py:178, 207). A bot or deleted actor never qualifies by role.
Acceptance: existing bot and zero-id tests still pass; a bot with admin evidence is denied.

**FR-008 Launch account policy.** The launch account (`Config.owner_account_id`) is denied by default even when it holds a qualifying role, unless the owner decision in OQ-1 says otherwise. `approver_is_launch_account` stays a warning and is computed from the same function.
Acceptance (default answer): launch account with admin evidence is denied; `check-config` prints the warning only when the owner has opted in.

**FR-009 Bounded cost.** Role reads per cycle are bounded by a fixed cap, counted in `CallBudget` as shared calls or a named allowance, and never exceed `PAGE_CAP` pages (github.py:48) per read.
Acceptance: a test with 10 distinct actors makes no more than the stated number of `gh` calls (see OQ-3).

**FR-010 Same evidence across consumers in one run.** Within one watcher cycle, and within one `issue_pipeline` CLI invocation, one role read per actor is made and reused, so two consumers cannot disagree on the same actor in the same run.
Acceptance: a fake runner counts calls; two consumers asking about one actor cause one read.

**FR-011 Setup docs and generator.** The generator stops treating the maintainer list as the source of authority. `docs/designs/issue-watcher-setup.md` section 3, R10 and R19 are updated to the new rule. The approvers file keeps its validation rules (`cycle.py:323-386`) for whatever role it keeps (OQ-5).
Acceptance: the release-docs tests pass; R10 is marked superseded.

**FR-012 Audit visibility.** Every decision records its source: `role`, `excluded`, `launch_account`, or the read failure reason, with no secret written.
Acceptance: the audit line carries the source for approve and for deny.

## 3. Non-functional requirements

- **NFR-001 Cost.** At most K per-actor role reads per cycle (K in OQ-3), well under `CALL_CAP = 35` (github.py:51). Role reads must not consume the per-issue allowance that the re-read depends on (`RESERVED_CALLS = 4`, github.py:54).
- **NFR-002 Time.** Each read uses the cycle `Deadline.timeout_for(GH_TIMEOUT_S)` (cycle.py:37, 443). When no time is left the read is not made and the verdict is deny.
- **NFR-003 Staleness bound.** Role evidence is no older than one cycle plus the cycle deadline (240 s, cycle.py:41) at the moment of the decision.
- **NFR-004 Determinism.** The membership function is pure; evidence is passed in as data. Tests need no network.
- **NFR-005 No new secrets.** Reads use the existing `gh` runner and token; nothing role related is written to logs beyond ids and reason words.
- **NFR-006 Compatibility.** Existing configs stay valid; any new config key is optional with the safe default. The approvers file format and permission checks are unchanged.
- **NFR-007 One failure vocabulary.** Reuse the `Read.reason` and `kind` values from github.py (`rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`) rather than inventing new ones.
- **NFR-008 No upstream interaction.** Nothing here calls or links the public parent repository (project rule).

## 4. Evidence table

| # | Claim | File:line | Verified |
|---|---|---|---|
| E1 | Generator reads `collaborators?permission=maintain&per_page=100` with `--method GET` and a jq id projection, no `--paginate` | issue_watch/generate.py:117-126 | yes |
| E2 | `_maintainers` returns None on a non-list, a non-dict row, a duplicate or a missing id; it has no way to tell that more than 100 rows existed | generate.py:172-179 | yes (the truncation gap is inferred from the missing pagination) |
| E3 | Approver set is fixed logins plus maintainers, minus the launch account; empty means skip `no_approvers` | generate.py:233-247 | yes |
| E4 | File written once with O_EXCL, mode 600; an existing config or approvers file blocks regeneration | generate.py:185-189, 211-214, 268 | yes |
| E5 | `validate_approvers` refuses symlink, non-regular, wrong owner, group or other writable, oversize, bad line, empty | issue_watch/cycle.py:323-386 | yes |
| E6 | Cycle loads approvers once per run and stores `self.approvers` | cycle.py:609, 746 | yes |
| E7 | `approval_of` denies on id not in approvers or id in excluded; also needs User, login not `[bot]`, int id | issue_watch/predicates.py:274-282 | yes |
| E8 | `implement_mover_check` has no excluded parameter; its test is `actor_id in approvers` | predicates.py:382-405 | yes |
| E9 | Cycle passes the raw `self.approvers` to the mover check | cycle.py:1086-1090 | yes |
| E10 | Cycle passes `excluded_ids=cfg.approval_excluded_ids` to `approval_of` at three sites | cycle.py:994, 1268, 1351 | yes |
| E11 | `_is_allowed_actor` is `account_id is not None and account_id in approvers` | issue_pipeline/stage_predicates.py:131-139 | yes |
| E12 | `_is_allowed_actor` is used on the label and comment channels | stage_predicates.py:180, 207-208 | yes |
| E13 | Pipeline `stage-status` loader subtracts the excluded ids | issue_pipeline/cli.py:512-525 | yes |
| E14 | Pipeline `claim-status` loader passes the raw set and the excluded ids separately | cli.py:744-765; claim_status.py:57-58, 134-136 | yes |
| E15 | `approval_excluded_ids` is a config list of ints from 1 to 10**20-1 | cycle.py:268-273, 306 | yes |
| E16 | `approver_is_launch_account` warning in `check-config` and `first_run` | issue_watch/cli.py:243-247; first_run.py:242-245 | yes |
| E17 | `PAGE_SIZE=100`, `PAGE_CAP=5`, `CALL_CAP=35`, `RESERVED_CALLS=4` | issue_watch/github.py:45, 48, 51, 54 | yes |
| E18 | `_rest_read` pages to `PAGE_CAP`; a duplicate id or no short page ends as `incomplete` | github.py:729-765 | yes |
| E19 | `CallBudget.spend_shared` counts shared calls and never refuses | github.py:574-600 | yes |
| E20 | A rate limit in a GraphQL reply is kind `rate_limited` | github.py:406-412, 768-775 | yes |
| E21 | Label and status events carry `actor_id`, `actor_login`, `actor_type`; comments carry `author_*` | predicates.py:101-128; stage_predicates.py:58-69 | yes |
| E22 | Cycle deadline 240 s, `GH_TIMEOUT_S` 20 s | cycle.py:37, 41, 427-446 | yes |
| E23 | R10 accepts demotion staleness; R19 names #753 and the shared owner and AI login | docs/designs/issue-watcher-setup.md:763, 772 | yes |
| E24 | FU-9 "Approver role check (T14)" is the deferred follow-up; T14 is residual in v1 | docs/designs/issue-watcher.md:681, 886 | yes |
| E25 | Docs say only a person in the approvers file counts | docs/designs/issue-watcher-setup.md:109; issue-watcher.md:980 | yes |
| E26 | No promotion or demotion test exists today | tests/issue_watch (seed brief says so; a name grep found only approver, excluded and mover test names) | partly (bodies not all read) |
| E27 | The collaborator `permission` filter value `maintain` also returns admins, or not | GitHub API | UNVERIFIED |
| E28 | `GET repos/{o}/{r}/collaborators/{login}/permission` returns the role and the user id | GitHub API | UNVERIFIED |
| E29 | Org owners appear as admins; team-derived access appears with its effective role | GitHub API | UNVERIFIED |
| E30 | Rate limit and Link-header pagination behavior of the collaborators list | GitHub API | UNVERIFIED |

## 5. Resolution of the six open questions

### OQ-1 Launch account (DECISION-NEEDED)
- For accepting it when it holds a role: the plain reading of "every maintainer and admin always approves"; no special case.
- Against: R19 says the owner and the AI helpers share one login (#722), so the watcher cannot tell a person's approval from an agent's (setup.md:772). Today's generator removes it (generate.py:243-245) and the warning exists to show that risk (cli.py:243-247). Accepting it would widen authority silently, which the constraints forbid.
- Recommended default: keep the exclusion. Make the launch account an implicit member of the denial set, together with `approval_excluded_ids`, with one optional config key (for example `approval_launch_account_allowed`, default false) that the owner can set to opt in.

### OQ-2 Order against issue 900 (DECISION-NEEDED)
- Land first: delivers the rule now; issue 900 later changes only where the allow-list lives.
- Follow 900: avoids touching the file twice, but 900 is open and the rule waits.
- Recommended default: land first, behind one seam. The membership function takes `(actor, evidence, allow_ids, excluded_ids, launch_id)`, so 900 changes only how `allow_ids` is obtained. This issue changes neither the file format nor its location.

### OQ-3 Live read per approval versus a scheduled refresh (DECISION-NEEDED)
- Live per approval: smallest staleness, but up to three consumers per issue and many issues add up, and an outage then blocks every decision one by one.
- Once per cycle: bounded cost, staleness bounded by NFR-003, and a failure is one event that is easy to fail closed.
- Recommended default: resolve once per run, lazily per actor, cached for the run (FR-010). K = 8 distinct actors per cycle; an actor past K is denied with a named reason. `issue_pipeline`, a separate short process, uses the same cache for one invocation. Staleness bound: one cycle plus 240 s. A demotion inside a cycle after the read is a residual risk (F4), in line with accepted R15 (setup.md:768).

### OQ-4 Which GitHub read supplies role evidence
- Per-actor permission endpoint: exact answer per actor; cost scales with distinct actors, not repository size; works with the logins that every event already carries (E21); the response must show the user id so a renamed login cannot stand in for another person (E28, UNVERIFIED).
- Collaborators list filtered by `permission=`: one call, but pagination and whether the filter includes admins when asked for maintain are UNVERIFIED (E27, E30); a repository with more than 100 qualifying people truncates, and the generator already shows that gap (E1, E2).
- Org owners and team-derived access (E29): UNVERIFIED for both reads; the per-actor read reports effective permission and is the safer bet, but this must be checked against GitHub documentation in the design stage.
- Recommendation: the per-actor read, cached per run, accepting only when the response id equals the actor id and the role is maintain or admin. The exact role vocabulary is UNVERIFIED, so any other value denies. The list read stays an optional later optimization.

### OQ-5 Fixed-login list and file: additional allow-list, or replaced by the role rule
- Keep as an additional allow-list: no migration, the owner can approve a non-maintainer. But FR-004 fails: a listed demoted person still approves.
- Replace: the simplest model and the only one that satisfies FR-004. It removes the ability to approve a non-maintainer.
- Recommendation: the role rule is the only source of approval authority. The file and fixed logins stop granting authority; the file stays validated (compatibility, and the seam for issue 900). This is a behavior change, so FR-011 must state it, and the transition report in OQ-6 shows it before use. If the owner wants non-maintainer approvers, that is a separate decision and is out of scope here.

### OQ-6 Plan approval in `issue_pipeline`: same set or narrower
- Same set: one membership rule (a success criterion); the code already says it is "the one approver policy" (stage_predicates.py:131-133) and "the same set the watcher uses" (cli.py:516-518).
- Narrower: guards plan approval against widening.
- Evidence: a hand-written file may have listed non-maintainers, so the new rule can both widen and narrow the real set. Hence "must not widen silently".
- Recommendation: same function, plus a transition report in `check-config`: ids in the file that do not qualify, and qualifying ids not in the file, so the owner sees the change before enabling.

## 6. Failure-mode analysis

| # | Failure | Required behavior | Basis |
|---|---|---|---|
| F1 | Read failure (nonzero exit, timeout, spawn error, non-JSON, `errors` key) | Deny for every actor that needed the read; keep today's skip reason; audit the read kind | `_json` generate.py:132-141; `Read.kind` in github.py |
| F2 | Partial page or truncation (more than `PAGE_CAP` pages, no end proof, duplicate id) | Deny; never use a partial list as evidence of presence or absence | `_rest_read` github.py:742-765 returns `incomplete`; the generator lacks this (E2) |
| F3 | Rate limit | Deny; no retry inside the decision; record `rate_limited`; the next cycle tries again | github.py:406-412, 768-775 |
| F4 | Demotion race (role changes between the read and the launch) | Bounded by NFR-003; the pre-launch check is the only mitigation; document as residual like R15 | setup.md:768 |
| F5 | Promotion race | Harmless: denied now, accepted next cycle | FR-003 |
| F6 | Excluded id that is also admin | Deny before any read is made | FR-006 |
| F7 | Launch account with admin | Deny by default (OQ-1); no read needed | FR-008 |
| F8 | Login renamed or reused, id differs | Deny unless the response id equals the actor id | OQ-4, E28 UNVERIFIED |
| F9 | Unknown role string or missing field | Deny | FR-005 |
| F10 | Actor is a bot, app or deleted user (id 0) | Deny without a read | FR-007; predicates.py:399-401 |
| F11 | Budget or deadline exhausted before the read | Deny; not a cycle error | NFR-002; github.py:725 `budget_exhausted` |
| F12 | `issue_pipeline` runs without a cycle clock | Its own short deadline from the existing `_GH_TIMEOUT_S` | issue_pipeline/cli.py:528-529 |

## 7. Test plan

Unit (fake runner, no network):
1. Membership table: roles admin, maintain, write, triage, read, none, unknown string, missing field; actor classes User, bot, deleted (id 0), launch account, excluded; listed in the file and not. Expect FR-002 to FR-008.
2. One fixture through `approval_of`, `implement_mover_check` and the plan route; assert equal verdicts (FR-001).
3. Excluded wins: admin plus excluded is denied by all three, including the mover check, which has no excluded input today (FR-006).
4. Promotion and demotion across two simulated cycles, with and without the id in the file (FR-003, FR-004).
5. Fail closed: failed exit, timeout, non-JSON, `errors` key, partial page, duplicate id, response id mismatch, unknown role, budget exhausted (FR-005, F1 to F11).
6. Call counting: one read per distinct actor per run, at most K per cycle, none for excluded, bot or launch actors (FR-009, FR-010).
7. Launch account: default deny; opt-in allow; the warning comes from the same function (FR-008).

Integration:
8. Watcher cycle with a fake runner: approval accepted for a maintainer absent from the file; denied after demotion in the next cycle.
9. `stage-status` and `claim-status` use the same function; the two loaders (cli.py:523 and 750) give identical decisions for identical inputs.
10. `check-config` and `first_run` print the transition report and the warning.
11. Generator tests adapted (`tests/issue_watch/test_generate.py`).

Regression: keep `tests/issue_watch/test_predicates.py`, `tests/issue_watch/test_cycle.py`, `tests/issue_pipeline/test_stage_predicates.py`, `tests/issue_pipeline/test_stage_status.py`. Run `uv run pytest tests/issue_watch tests/issue_pipeline -v`.

Owner-gated live check, outside this stage: one promotion and one demotion on a test repository to settle E27 to E30.

## 8. Risks

- **API semantics unverified (E27 to E30).** A wrong assumption about admin versus maintain, org owners or the id in the response could lock out real admins (safe but noisy) or mis-accept a role. Mitigation: unknown values deny; verify against GitHub documentation before build.
- **Authority widening.** A hand-written file with a narrow list becomes broader under the role rule (OQ-6). Mitigation: the transition report and the default launch account exclusion.
- **Shared login (R19, #722).** The role rule does not separate a person from an agent on one login. Keep the exclusion and the R19 text.
- **Cost drift.** Per-actor reads grow with distinct actors. Mitigation: cap K, cache, deny past the cap.
- **Outage means no approvals.** By design (fail closed); a GitHub outage stalls approvals. Visible in the audit.
- **Conflict with issue 900.** Two changes to the allow-list source. Mitigation: the seam in OQ-2.
- **Three owner decisions pending (OQ-1, OQ-2, OQ-3).** Build must not start until each is answered in chat or its default is accepted.
- **E26 is partly verified.** Test bodies were not all read.

## 9. Out of scope

- Moving the approvers list to a protected file (issue 900).
- Separating a person's approval from an agent's on a shared login (#722).
- Any GitHub write, label or Project change.
- Changing stage or launch logic of the watcher beyond the approval decision.
- Team or organization role modelling beyond what the single role read returns.
- An optional "also must be listed" narrowing rule.
- Code, tests and doc edits: this document is the specification only.
