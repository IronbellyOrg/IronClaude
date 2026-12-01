# W10 permission-mode evidence and approver warning — QA variant

## Recommendation

**Flag, do not block or drop.** Add one informational warning to `check-config` when the approvers file contains more than one distinct account id. Keep mode observation as an owner-run live-test requirement, not a new runtime permission detector.

Blocking would reject configurations the generator deliberately supports (E4, E7) and conflict with the supplied #753 requirement that maintainers and admins may approve. Dropping would remove visibility of the unresolved risk. A warning preserves that visibility without claiming to distinguish a person from an AI helper using the same login (#722).

This is a proposed contract, not owner approval or a completed live-test record.

## Verified evidence

All source paths below are absolute. Issue status and policy descriptions for #753, #722 and #823 are supplied context, not independently refreshed GitHub facts; no GitHub calls were made.

- **E1 — launch boundary:** `/home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/cli/issue_watch/launch.py:49` sets the governed-level gate to true; `:145-166` returns the literal 12-element launch argv with no permission option. The retry path at `:169-182` adds two retry arguments; the 12-element invariant concerns the base launch, not retries.
- **E2 — existing warning surface:** `/home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/cli/issue_watch/cli.py:200-224` validates setup, prints mtime/count and conditionally prints `warning: approver_is_launch_account`. Its documented contract is to write nothing.
- **E3 — list semantics:** `/home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/cli/issue_watch/cycle.py:323-386` validates file security and syntax, deduplicates numeric ids, requires a nonempty set, and imposes no one-account ceiling. `:389-393` counts distinct ids.
- **E4 — generated approvers:** `/home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/cli/issue_watch/defaults.py:28` names two built-in logins. `/home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/cli/issue_watch/generate.py:233-247` unions configured-login ids and maintainers, removes the launch account, and skips an empty result. `:117-125` requests maintain collaborators; this inspection does not establish that every admin is returned.
- **E5 — runbook:** `/home/coder/workspaces/worktrees/IronClaude/issue-818/docs/designs/issue-watcher-setup.md:582-587` requires an owner-run live test before enablement; `:619` names the owner-committed live-test record and requires a hand launch while disabled. `:623-629` contains the interactive-mode claim, no-override rule, first-test acceptance, observation step and second-approver prohibition. `:674` repeats the second-approver deadline in FU-6.
- **E6 — wrapper defaults, not observed mode:** `/home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/skills/ccsession-tag/ccsession:158-165` selects bypass flags when `CCSESSION_PERMISSIONS` is unset/empty, omits bypass for `default`, rejects other nonempty values, and allows nonempty `CC_CLAUDE_FLAGS` to replace those defaults. `:123-132` documents that explicit Claude flags still apply.
- **E7 — regression anchors:** `/home/coder/workspaces/worktrees/IronClaude/issue-818/tests/issue_watch/test_launch.py:141-175` pins exact base argv and no permission flag. `/home/coder/workspaces/worktrees/IronClaude/issue-818/tests/issue_watch/test_security_invariants.py:978-1008` independently pins the same invariant. `/home/coder/workspaces/worktrees/IronClaude/issue-818/tests/issue_watch/test_generate.py:166-195` covers multiple maintainers, launch-account removal and empty-result skipping.
- **E8 — output-sensitive tests:** `/home/coder/workspaces/worktrees/IronClaude/issue-818/tests/issue_watch/test_cli.py:360-376` compares exact output for two distinct ids and proves no writes. `:379-407` covers the existing warning and its exclusions.
- **E9 — unsafe fallback evidence:** `/home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/hooks/scripts/freshness-user-prompt.sh:20-24` reads `session_id` and `permission_mode`, but substitutes `default` when the mode is absent or parsing fails. That derived value cannot prove a real default-mode observation.

## Seed corrections and limits

1. “Nothing is built” is too broad: launch pins, multi-account generation, list validation and an existing account-overlap warning already exist (E1-E4, E7). The missing work is mode evidence and the new warning/policy clarification.
2. The claim that the first-test acceptance does not cover the claim session is misleading. The current runbook explicitly identifies the first session as the claim (E5). Its quoted acceptance is still limited to that first test, not later claims, workers or the loss of a launch-level guard.
3. Two built-in logins do not guarantee two generated ids: identities can overlap and the launch account is removed (E4). The conflict is with valid multi-account output, not every generated file.
4. “ccsession adds bypass unless default” omits the `CC_CLAUDE_FLAGS` override and explicit argument caveat (E6). Neither the wrapper source nor absent Orca permission flags establishes the launched session's effective mode.
5. The designated record was not found by a repository glob during this inspection. Its absence is not permission to invent a record or observed result. The supplied historical “S17” and issue-status claims remain context, not independently established facts.

## Assumptions

- #753 remains the intended approver-eligibility direction; #722's shared-login limitation remains unresolved. This work neither implements nor certifies either issue.
- The owner still wants the live test. An owner or designated human observes the actual launched session; an agent may transcribe supplied evidence but may not manufacture it.
- The existing owner-run hand launch while disabled remains the safe test method (E5). It exercises the watcher-equivalent launch boundary; it must not be described as a real poll launch if no poll ran.
- No reliable permission-mode inspection API or UI location has been demonstrated here. The procedure below deliberately permits “unobserved” rather than inventing a command or field.

## Numbered requirements

### R-1 — Observe the actual session, not the launcher assumption

During the owner-run live test, the human shall open the terminal belonging to the launch receipt and read the running session's permission-mode indicator/settings display. Capture its exact text and a redacted screenshot or transcript excerpt showing the session association and observation time.

The observation method must itself be demonstrated in that live session. If the installed interface exposes no readable mode, record `unobserved`, the attempted surface and why it failed; do not guess a settings command or add an automatic reader. Raw session-bound hook input containing an explicit `permission_mode` may corroborate an observation if the owner can already capture it; E9's synthesized fallback is not acceptable evidence.

An absent permission option, wrapper defaults, environment settings, absence of a prompt, model self-report, or a launch receipt alone shall not count as observed mode. If evidence sources disagree, mark the result unresolved rather than selecting the safer-looking value.

### R-2 — Give the observation one durable home

The human's go/no-go record shall be `/home/coder/workspaces/worktrees/IronClaude/issue-818/docs/designs/issue-watcher-live-test.md`, the existing runbook destination (E5). Do not introduce a second “S17” record.

Each observation row shall contain: test issue; session role; launch operation id if available; session id or another demonstrated terminal/session association; timestamp with timezone; exact mode text; evidence reference; launch method; relevant wrapper/argument evidence if inspected; acceptance reference; and mode-check verdict (`pass`, `no-go` or `unobserved`). Record unavailable fields explicitly, never infer ids from timing alone.

Separate the first test claim from any worker or later claim. Observation is a point-in-time fact, not a permanent default. Include later observed mode changes as separate rows. The mode check passes only with session-bound evidence and acceptance covering any observed bypass; other deployment checks still apply. Unknown mode or missing acceptance cannot produce overall go.

### R-3 — Add one non-blocking list warning

After successful validation, `check-config` shall print exactly one additional line when the distinct validated listed-id count exceeds one:

`warning: multiple_approvers_before_fu6`

Place it after any existing `approver_is_launch_account` warning. Print it once, keep exit status zero, and retain the existing summary. Counts are of listed ids, including ids in `approval_excluded_ids`; this inventories the multi-account file, not the effective approval policy. Duplicate lines for one id do not trigger it. Never print ids, names, issue text or mode guesses in this warning.

Do not change the existing overlap-warning condition. Invalid input retains the existing error status and shall not print a success summary or this warning. No configuration key, acknowledgment file, network lookup or persisted warning state is added.

### R-4 — Preserve eligibility and launch behavior

No approver-count ceiling shall be added to validation, generation, cycle execution or downstream consumers. Generated multi-account lists remain valid. Do not remove maintainers to silence the warning, relax file-security checks, change exclusions, or claim the warning authenticates a human actor.

Keep the base argv exactly as pinned in E7, including element order and the existing prompt grammar. Do not alter retry behavior, permission defaults, environment inheritance, the governed-level gate, or the wrapper. No mode field is added to watcher state or audit schemas.

### R-5 — Correct both runbook policy locations

In the runbook identified in E5:

- Replace “So the session runs in its default, interactive mode, which keeps a human between the session and any write” with: “No permission flag is supplied by the watcher. The effective session mode is unverified until observed; Orca, wrappers, settings and environment may affect it. Absence of a flag does not guarantee a human prompt before a write.”
- Keep “Record the mode you saw,” expanding it to R-1/R-2 and the unknown/conflicting-evidence outcome.
- Replace “Do not add a second approver before FU-6” with the non-blocking warning policy and explicit statement that per-actor checks are not built and shared logins cannot identify the operator.
- Rewrite FU-6's “Before a second approver” deadline to separate mode observation before deployment approval from the unresolved actor-check follow-up. Do not mark actor checks implemented.
- Preserve the no-override rule and first-test-only acceptance; do not expand either acceptance by implication.

### R-6 — Keep implementation and live evidence completion separate

Automated checks may establish the warning and unchanged boundaries; they cannot establish the real session mode. W10's mode-evidence item stays pending until the owner supplies R-1/R-2 evidence. An owner decision to move that pending item into #823 is a tracking change, not a passed live test or authorization to enable deployment.

## Edge cases and invariants

- “Second approver” means a second distinct listed GitHub account id, not the second line, a second approval event, or proof of a second human.
- Two humans sharing one account and an AI helper sharing that account remain indistinguishable. A single-account file is not certified safe.
- Two listed ids with one excluded still produce the list warning; both exclusion semantics and overlap-warning semantics remain unchanged.
- Unknown launch outcome, missing operation id, multiple open sessions or a stale screenshot require stronger session association or `unobserved`; do not relaunch merely to obtain permission evidence.
- Observing a worker does not establish the claim's mode, and observing the first test claim does not establish a later worker's mode.
- `CCSESSION_PERMISSIONS=default` does not prove the final mode; unset does not prove bypass when flags override defaults (E6).
- A missing raw mode value must never become observed `default` through E9's fallback.
- `check-config` remains read-only, local, deterministic for validated input, and non-blocking for any valid nonempty list. Existing invalid-file refusals remain mandatory.

## Test matrix and acceptance criteria

| Test | Input / situation | Required result |
|---|---|---|
| T-1 | One distinct listed id, no overlap | Exit 0; no new warning; unchanged summary; no writes |
| T-2 | Two or more distinct listed ids | Exit 0; exactly one new warning after summary; no id leakage |
| T-3 | Same id repeated, comments and blank lines | Distinct count 1; no new warning |
| T-4 | Multiple ids, one or all excluded | New list warning remains; exclusions are not changed |
| T-5 | Multiple ids including launch account, not excluded | Both warnings exactly once in specified order; exit 0 |
| T-6 | Excluded launch account, or no owner id | Existing overlap warning absent; new warning depends only on listed count |
| T-7 | Empty, malformed, symlink or insecure approvers file | Existing rejection and exit code; no success/new-warning output |
| T-8 | Generated list with multiple maintainers | Valid configuration; all previously generated eligible ids retained |
| T-9 | Launch-account removal leaves one id or no ids | Existing generator behavior unchanged; no new rejection ceiling |
| T-10 | Base launch, including unusual worktree path | Existing literal 12-element tests unchanged and passing; no permission arguments |
| T-11 | Existing retry launch | Existing retry assertions pass; not incorrectly forced to 12 elements |
| T-12 | Human observes mode on identified test claim | Record has all R-2 fields; exact text/evidence and appropriately scoped acceptance |
| T-13 | UI unavailable, missing raw mode, wrong-session evidence or conflicting sources | `unobserved`/unresolved evidence; no deployment go or inferred default |
| T-14 | Bypass observed on worker, only first-test acceptance supplied | Separate worker row; no-go pending separately scoped acceptance |
| T-15 | Hand launch while disabled | Record names hand launch; never falsely states a poll ran |

Automated acceptance requires the complete existing watcher suite to pass, with exact-output assertions intentionally updated only for the new warning. T-12 through T-15 are owner-run/manual evidence checks; mocked mode values are not substitutes. Documentation acceptance requires all three obsolete statements—the interactive guarantee, second-approver prohibition and FU-6 deadline—to be corrected together.

## Files and tests touched

- Production edit: `/home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/cli/issue_watch/cli.py` only; use the existing validated count for R-3.
- Test edit: `/home/coder/workspaces/worktrees/IronClaude/issue-818/tests/issue_watch/test_cli.py`; adjust E8's two-id exact output and add the warning matrix without weakening read-only assertions.
- Documentation edit: `/home/coder/workspaces/worktrees/IronClaude/issue-818/docs/designs/issue-watcher-setup.md`, section 14.2 and FU-6 row, plus a record-field checklist under the existing capture procedure.
- Owner-created evidence only, after the live test: `/home/coder/workspaces/worktrees/IronClaude/issue-818/docs/designs/issue-watcher-live-test.md`.
- Run unchanged regression anchors: `/home/coder/workspaces/worktrees/IronClaude/issue-818/tests/issue_watch/test_launch.py`, `/home/coder/workspaces/worktrees/IronClaude/issue-818/tests/issue_watch/test_security_invariants.py`, `/home/coder/workspaces/worktrees/IronClaude/issue-818/tests/issue_watch/test_cycle.py`, `/home/coder/workspaces/worktrees/IronClaude/issue-818/tests/issue_watch/test_generate.py`, and the full watcher suite.
- No planned edits to validation, generation, defaults, wrapper, hooks, fixture replies or schemas. Only add an integration assertion in an existing watcher test if needed to prove a generated multi-account file still validates; do not regenerate fixtures merely to add a warning.

## Risks and mitigation

| Risk | Mitigation |
|---|---|
| Warning mistaken for enforcement or human verification | State it is informational; test unchanged exit/eligibility and document #722 |
| Warning fatigue on normal generated lists | Emit once per explicit check, no cycle spam; describe why normal output triggers it |
| UI or payload cannot expose mode reliably | Demonstration is a live-test prerequisite; preserve unknown rather than adding guessed APIs |
| Source defaults mistaken for runtime evidence | Separate supporting launch configuration from observed mode; require session/time association |
| Snapshot becomes stale or acceptance spreads to workers | Per-session, time-bound rows and separately scoped acceptance |
| Exact-output regressions hide warning collisions | Update the two-id golden output and test both-warning ordering explicitly |
| #753 interpreted as already fully implemented | Preserve current eligibility; do not certify admin enumeration from a maintain-only request |

## Out of scope

Implementing per-actor authentication; changing shared credentials; completing #753's role policy; automatic mode inspection; permission-setting changes; new CLI options; launch retries or live tests executed by this author; enabling cron; fixture capture for other deployment gates; GitHub writes; closing or merging issues; creating a fictitious test record.

## Open owner decisions

1. Accept **flag** with the listed-distinct-id trigger, instead of block or drop? This spec recommends flag only; no choice has been approved here.
2. Will the live test still run, and which human owns observing the claim session and supplying the record?
3. What acceptance covers later claims, the worker and any lost launch-level guard? Existing first-test wording shall not answer this implicitly.
4. Should #823 carry the pending live observation, or should #818 remain open until it exists? Either route must preserve the unresolved deployment gate.

## Verification limits

This variant was produced by read-only source inspection; no tests, live session, Git commands, GitHub calls or permission changes were run. Runtime mode and the availability of its UI evidence remain deliberately unverified.
