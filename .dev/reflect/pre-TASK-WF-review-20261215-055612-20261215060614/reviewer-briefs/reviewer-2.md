## T1 card excerpt

```yaml
card_version: "1"
mode: pre
tier: 1
claim_class: static_defect        # every claim below is about text of the plan and the spec, checkable by Read
evidence_class: source_static
confidence_self_reported: 0.86    # signal only; to be re-graded blind
subject: "Plan .dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md (18 tasks, 6 phases) against its spec .dev/tasks/to-do/TASK-WF-review-20261215-055612/source.md (the conformance review of --frozen-head and the branch-names and staging set-up)"

coverage:
  method: "Step 1B.0 two-pass extraction. Pass 1 (regex R-|REQ-|SPEC-|T- IDs) found 0 labeled IDs: the review labels its findings CR-01..CR-16 and OI-1, which the fixed ID pattern does not match. Pass 2 produced 28 quote-pinned rows: 17 graded-finding rows (source.md:193-209) and 11 recommended-change items (source.md:222-232). Matching is containment >= 0.6 of content words against a single task."
  artifact: ".dev/reflect/pre-TASK-WF-review-20261215-055612-20261215060614/artifacts/coverage-matrix.yaml"
  parsed_count: 0
  inferred_count: 28
  coverage_pct: null
  coverage_pct_union: 0.7857          # 22 of 28 rows matched by containment
  coverage_degraded: parsed-sparse
  S_dev_density: 0.2143
  unmapped_by_containment:
    - {row: INF-002, finding: CR-02, best_task: 12, ratio: 0.4706}
    - {row: INF-004, finding: CR-04, best_task: 9, ratio: 0.5789}
    - {row: INF-009, finding: CR-09, best_task: 18, ratio: 0.4286}
    - {row: INF-010, finding: CR-10, best_task: 16, ratio: 0.5714}
    - {row: INF-014, finding: CR-14, best_task: 9, ratio: 0.5882}
    - {row: INF-028, finding: "change-11 (OI-1)", best_task: 16, ratio: 0.5882}
  literal_id_cross_check: "Every finding id CR-01..CR-16 and OI-1 appears by exact token in at least one task body (findings_without_id_token_task is empty). The six rows above miss the 0.6 containment threshold because their quotes are long; they are not absent from the plan."

best_practice:
  grade: 4
  basis: "Plan conventions of refs/quality-gates.md met: stand-alone tasks that name files, acceptance criteria on every task, no checkbox or numbered lines, no verification-only task, no size cap. Task 13 is large (five files, a test file pair and the mirror check); it is still one reviewable change set because all edits state the same fact."

recommendations:
  - action: "State in Constraints that Tasks 14 and 15 are the only writes to GitHub."
    target: ".dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md Constraints section"
    success_criterion: "A reader of Constraints alone can name the two outward writes."
  - action: "Add the dependency Task 3 to Task 5 so the shared-file order is stated, not implied."
    target: "Task 5 Depends on line"
    success_criterion: "Task 5 reads 'Depends on: Task 3, Task 4'."
  - action: "Remove the dead conditional in Task 9."
    target: "Task 9, the --no-remediation-offer bullet"
    success_criterion: "The bullet names auggie-review.md lines 8 and 54 as the proof the flag exists."
```

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-15T05:56:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names projectPath=/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names

### .dev/tasks/to-do/TASK-WF-review-20261215-055612/source.md:1-273

```markdown
Status: complete

# Conformance review result: frozen-head-and-branch-names

Date: 2026-12-15 (US Central). Method: `/sc:brainstorm` standard depth, research none; three independent reviews (opus architect, sonnet refactorer, haiku qa) debated through `/sc:adversarial` (two rounds, an invariant probe, and one targeted round on two HIGH items). Debate artifacts are in `adversarial/adversarial/` (diff-analysis, debate-transcript, invariant-probe, base-selection, refactor-plan, merge-log, return-contract). The three variants are in the same folder. This run changed no skill file, test or doc, wrote nothing to GitHub, and ran no `rm`.

## Result at a glance

- **Verdict: FAIL** (one Blocking finding).
- **Counts: Blocking 1, Medium 8, Note 7, plus 1 open item (not graded).**
- Debate convergence 1.0 (29 of 29 points agreed; unanimous on 23). The extra targeted round was needed because the invariant gate blocked on two HIGH items.

The three findings that matter most:

1. **CR-01 (Blocking).** The staging runbook opens its proof pull request with plain `/sc:pr-submit --monitor 3` (`docs/developer-guide/branch-protection.md:129`). Its only guard, "if it proposes a fix, stop the run", cannot work: level 3 applies, commits and pushes a fix with no operator step (`SKILL.md:334-336`). `--frozen-head` was built for this and was never wired in. The fix is also bigger than adding the flag: it needs `--timeout 1800`, and a repeat after a vendor fix must open a new proof pull request (runbook step R3, `:93`).
2. **CR-02 (Medium).** `--frozen-head` is lost on `--resume` and a lost flag fails open to level 3 (`SKILL.md:233,242`). The scripted merges are pinned to the tested commit (`promote.sh:487`, `release.sh:582`), but the hand merges are not. Recording the flag reverses issue 1276's "no new state" line, so it is the owner's call.
3. **CR-03 and CR-04 (Medium).** The skill text contradicts itself for a frozen run: the large-pull-request fallback is "(L3)" at `SKILL.md:315`, "L2+" at `:338`, and "may still run" at level 1 at `:328`; Wave 4 (`:334`) still says "fix these? y/n" with no frozen exception.

Also reported, not graded: **OI-1.** Issue 1268's five live items are not done (`staging` does not exist, no ruleset, installed hooks are older than the source). They are owner-run, admin-gated work, not defects of what was built. Staging must not be called ready.

What the invented caps did: the numeric size figures bound nothing in either piece (reader 58 lines against "about 12", parity script 720 against "about 160"). The scope and shape rules that came with them did bind piece 1 (one bullet, "do not reword Wave 4 or Wave 6", "no persisted field") and contributed to CR-02, CR-03 and CR-04.

## Reviewer's re-check (what I verified myself, outside the variants)

- Re-read the evidence for CR-01: `branch-protection.md:129` and `:93`, `SKILL.md:334-336`, and identity design `:352`. The design said "if it would push one"; the runbook dropped that clause. Confirmed.
- Grade basis for CR-01: I rest Blocking on **Decision** (correcting it changes the proof command and step R3's repeat rule that the runbook rests on), not on Safety. The harm is small: the proof head is a throwaway branch that cannot merge (`:129`). Read the merged output's "Safety" label with that in mind.
- Confirmed in files: `promote.sh:366` and `release.sh:545` poll CI themselves; `staging_parity.py:639` compares names one way only; Wave 6b is labelled two ways (`SKILL.md:315`, `:338`); the issue-watch code has no `ForbiddenCommand` guard (an earlier lead of mine was wrong and is corrected in `enrichment/codebase-context.md`).
- Tests run in this review: 17 frozen-head cases passed; 72 identity tests passed; one variant also ran all of `tests/pr_submit` and `tests/identity` (2,648 passed, 26 skipped). Not run: the full repository suite and `make verify-sync` (CI results on the merged heads were read instead). No live model run of a frozen pull request exists yet; issue 1276 leaves that to the rehearsal in issue 1267.
- Live reads today (GET only): `branches/staging` HTTP 404; `rules/branches/staging` `[]`.

---


# Conformance review: frozen-head-and-branch-names (merged)

Scope: this review was run on 2026-12-15 in the worktree `/home/coder/workspaces/worktrees/IronClaude/review-frozen-head-and-branch-names`, at HEAD 65a0fe5f1 (the tip of `origin/integration`). It covers two pieces. Piece 1 is the `--frozen-head` option of `/sc:pr-submit` (the command that opens a pull request and watches its reviews), asked for in issue 1276 and merged in pull request 1311 (merge commit `cdcf8f2f1`). Piece 2 is the branch-roles file (one file, `.github/branch-roles.conf`, that names the development, staging and release branches) and the set-up of the staging branch, asked for in issue 1268 and merged in pull requests 1283, 1287, 1286 and 1290. The run was read-only: no skill file, test or doc was changed, nothing was written to GitHub, and nothing was deleted. This document was produced by `/sc:adversarial` from three independent reviews: Variant 1 (V1, opus model, architect lens, the base of this merge), Variant 2 (V2, sonnet model, refactorer lens) and Variant 3 (V3, haiku model, QA lens). The three were compared in two debate rounds, then checked by an independent fault-finder (Round 2.5, which lists hidden assumptions as items INV-001 to INV-011) and settled in one targeted round on the flagged items (Round 2.6). "The identity design" below is `.dev/designs/20261210-identity-file/design.md` on `origin/clayphi/release-identity-file`; "the release-testing design" is `.dev/designs/20261210-release-testing/design.md` on `origin/clayphi/release-testing-skill`; "the task package" is `.dev/tasks/done/TASK-WF-implementIssue12-20261211-192428/TASK-WF-implementIssue12-20261211-192428.md`. `SKILL.md` alone means `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, and `refs/` alone means that skill's reference folder.

## 1. Acceptance items

Checked in this run: `uv run pytest -p no:cacheprovider -q tests/pr_submit -k 'frozen_head or test_the_user_guides_document_the_frozen_head_flag'` gave 17 passed; `tests/identity` gave 72 passed. V3 also ran the wider `PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/pr_submit tests/identity`, which gave 2,648 passed, 26 skipped (all of those two folders, not the full repository suite). CI on the merged heads was read with `gh` (GET only): pull request 1311 ran the six test checks green (its Contract check failed once and passed on a rerun); 1283, 1287, 1286 and 1290 ran the six checks green, including "Lint, Plugin, Sync and Dependency Checks". `gh pr checks 1311 --repo IronbellyOrg/IronClaude` shows all 7 checks of pull request 1311 passing.

Terms used below. `--monitor` takes a level from 0 to 3, written L0 to L3 in the skill: level 0 only opens the pull request (`SKILL.md:233`); level 1 watches the reviews and proposes fixes without editing (`:334`); level 2 also applies the fixes in the working tree but stops before any commit (`:335`); level 3 also commits, pushes, replies to and resolves review comments and asks the bots to review again (wave map `:314`). The skill runs in numbered steps called waves (wave map `SKILL.md:310-319`): Wave 0 is the set of checks before the run starts, Wave 4 diagnoses and fixes, Wave 6 pushes and replies, Wave 6b is the fallback review used when the Augment review bot declines a large pull request, and Wave 8 waits for CI. CR-01 to CR-16 are the findings of section 7 and OI-1 is its one open item.

**Issue 1276 (the `--frozen-head` option of `/sc:pr-submit`, closed)**

| # | Item | Status | Evidence |
|---|---|---|---|
| 1 | Off by default, no value, 3/2/1 map to 1, 0 stays 0, conflict tier forced to 0 | delivered | `src/superclaude/pr_submit/fsm.py:136` (store_true), `:161-163` (clamp); `tests/pr_submit/test_skill_parse.py:141-175` |
| 2 | Requested level 3 frozen run: zero edit, push, reply, resolve, re-trigger, draft calls; fallback seam not blocked | delivered (on the issue's own reference-model check) | `tests/pr_submit/test_autonomy_gates.py:225-266`; the draft half in `tests/pr_submit/test_merge_guard.py:1087-1102`. Whether a live model obeys the prose is a named, accepted risk that issue 1276 leaves to the rehearsal in issue 1267 (issue 1276 "Test plan") |
| 3 | Report says the head is frozen, not "fix these? y/n" | delivered | `fsm.py:59` (`FROZEN_HEAD_REPORT`), `:1030-1032`, `:1112`, `:1249`; `test_autonomy_gates.py:270-291` |
| 4 | Effective level keeps the draft guard inert | delivered | `test_merge_guard.py:1087-1102` |
| 5 | PS-1b (the design item, marked separable, that skips the plan gate for a frozen run; the plan gate is the Wave 0 check on the branch's commits that can stop a run with `plan_gate_refused`): new Wave 0 bullet, clamp before any wave, plan gate skipped | delivered | `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:328`; `tests/pr_submit/test_static_grep.py:900-927` |
| 6 | Command, skill, state-machine ref and both user guides document the flag and limits | delivered (the level 0 wording is a Note, CR-11) | `src/superclaude/commands/pr-submit.md:8,39,58,117,127`; `SKILL.md:242,299,328,376`; `refs/state-machine.md:95-100`; `docs/user-guide/commands.md:635`; `docs/user-guide/flags.md:222` |
| 7 | All 10 named tests pass | delivered | 17 cases passed this run (10 named, some parameterized) |
| 8 | Existing `tests/pr_submit` green | delivered (by CI, and by V3's run of all of `tests/pr_submit`) | pull request 1311 "Test on Python 3.10" and "Test Summary" success; `gh pr checks 1311 --repo IronbellyOrg/IronClaude`: all 7 checks pass |
| 9 | `make sync-dev`, `make verify-sync`, no `.claude/` staged | delivered (by CI) | 1311 "Lint, Plugin, Sync and Dependency Checks" success in `gh pr checks 1311 --repo IronbellyOrg/IronClaude`; that check runs `make verify-sync` (`.github/workflows/test.yml:83`, `:131`); the merge diff stat lists no `.claude/` path |

Not an acceptance item but in the issue's Proposed Solution: "Keep ... CI waiting". This is met. Level 1 never waited for CI after a run ended `proposed` (verified findings, fixes only proposed), before or after the unit: `src/superclaude/pr_submit/ci.py:79-87` arms the wait only after a clean review, report-only, max rounds or no response, and it is identical at the parent commit `cdcf8f2f1^1`; the parent reference model agrees (`fsm.py:1052-1056` at the parent; parent `SKILL.md:313`). So "Keep" is met. The release-testing design's decision D19.2 (the decision that names `/sc:pr-submit --monitor 3 --frozen-head` as the command for a pull request whose head must not change) says level 1 "waits for CI" (`:540`); that sentence leaves out the condition that arms the wait, a Note (CR-10). The frozen bullet's CI sentence (`SKILL.md:328`) is a necessary condition, not the full list: a pull request still conflicting skips the wait with `pr_conflicting` (`:341`). No consumer loses anything: `promote.sh` and `release.sh` poll CI themselves (`src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:366-375,433`, `src/superclaude/skills/sc-release-protocol/scripts/release.sh:545-555`).

**Issue 1268 (the branch roles file and the staging branch, open)**

The identity design splits piece 2 into slices; 1a, 1b, 1c and 4a are the four merged ones. A hook's "stamp" is the version-number line near the top of the hook file.

| # | Item | Status | Evidence |
|---|---|---|---|
| 1 | Slice 1a: roles file and reader (pull request 1283) | delivered | `.github/branch-roles.conf:1-8`; `src/superclaude/cli/branch_roles.py:32-58`; `tests/identity/test_roles_file.py` |
| 2 | Slice 1b: staging ruleset file, workflow lists, two scripts (1287) | delivered | `.github/rulesets/protect-staging.json` (`deletion`, `non_fast_forward`, `pull_request`, read this run); `tests/identity/test_github_files_and_floors.py` |
| 3 | Slice 1c: safety lists and hook version bumps (1286) | delivered | `launch-level-guard.sh:10` stamp 6 and `:873`; `launch-level-pre-push.sh:2` stamp 4 and `:19`; `vcs_rules.py:36`; `orca_worktree.py:1021-1022,1508`; `safety.md:7`; four plugin mirrors byte-equal (`cmp`, this run) |
| 4 | Slice 4a: parity script and runbook (1290) | delivered | `scripts/staging_parity.py:658-680` (21 items, equal to identity design `:331`); `docs/developer-guide/branch-protection.md:82-144` |
| 5 | `superclaude install` ran on agent machines | pending live work | on this machine `~/.claude/hooks/launch-level-guard.sh:10` reads version 5 and `launch-level-pre-push.sh:2` reads version 3 |
| 6 | `staging` branch exists | pending live work | `gh api repos/IronbellyOrg/IronClaude/branches/staging` gave HTTP 404 this run |
| 7 | Staging ruleset applied | pending live work | `rules/branches/staging` gave `[]` this run |
| 8 | Parity script prints `PARITY_OK items=21` | pending live work (cannot run before 6) | script exists, not run |
| 9 | Proof pull request into `staging` | pending live work | depends on 6 and 7 |
| - | Design slice 2 (take the typed branch names out of installed text; its test T1, `test_no_typed_names.py`; and hole 5, the typed default base branch in `reflect/config.py`); in the design, not in issue 1268 | missing, no issue tracks it (CR-07) | identity design `:162,180-184`; `src/superclaude/cli/reflect/config.py:44` is still `_DEFAULT_BASE_BRANCH = "integration"`; `tests/identity/` has no `test_no_typed_names.py`; three issue searches (`branch-roles in:body`, `typed names OR "slice 2" identity`, `frozen-head`) found no slice 2 issue |

Open item OI-1: issue 1268 is not complete. Its five live items (items 5 to 9) are not done: the `staging` branch does not exist (HTTP 404), no ruleset applies to it (`[]`), and the hooks installed on this machine (stamps 5 and 3) are older than the source (stamps 6 and 4). These steps need the owner's admin login (identity design `:358-370`) and follow the staging runbook in `docs/developer-guide/branch-protection.md`, whose nine steps R0 to R8 (`:88-98`) are: R0 check the preconditions, R1 create the branch, R2 apply its ruleset, R3 fix vendor settings if the proof shows a silent bot, R4 sign in as the admin account, R5 first parity run, R6 the proof pull request and the final parity run, R7 clean-up, R8 sign back in as the `maintain` account. They are not defects of the merged code and issue 1268 is rightly still open, but staging must not be called ready until they are done.

## 2. Fit to the guidelines and the eight top skills

Measured on this worktree (SKILL.md lines / command lines / refs files / scripts files): issue 242/135/7/12, brainstorm 440/214/3/0, workflow 117/113/7/1, implement 224/130/6/2, pr-submit 408/132/14/8, post-release 350/85/4/0, troubleshoot 711/226/18/0, reflect 2026/315/12/0. These are measurements, not limits. The guide calls command and skill sizes "Typical Size" (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:53-54`); its checklist is `:783-805`. Practices of the top skills used as the yardstick: explicit load points (`src/superclaude/skills/sc-issue-protocol/SKILL.md:24-45`), stop and resume cases (`src/superclaude/skills/sc-implement-protocol/SKILL.md:13-49`) and proof on a real install (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:15-23`).

**Piece 1: `--frozen-head` inside `/sc:pr-submit`**

| Part | Verdict | Evidence and reason |
|---|---|---|
| Command | follows | The flag is in the argument hint, a usage line, an Options row, the Activation list and the Will Not line (`commands/pr-submit.md:8,39,58,117,127`). The command passes the flag through and holds no protocol logic, as the guide's thin-command rule asks (guide `:785`). One small gap: the command's Will Not (`:127`) omits "merge the base into the PR head", which the skill's Will Not Do has (`SKILL.md:376`); harmless because the tier is forced to 0 (CR-13). |
| Skill file | differs and should change | Four insertions in the house style of this skill (long one-line bullets: the three bullets at `SKILL.md:322,323,336` total 1544 words; the frozen bullet is 276 words, not the "about 330" the enrichment lead says). But the rule is cross-cutting and lives as one Wave 0 bullet (`:328`) placed after the bullets it must precede ("apply it before the Wave 0 bullets above run"), while the plan gate bullet still says "every ordinal" with no exception (`:323`), and the Wave 4 bullet still says "fix these? y/n" at level 1 with no frozen exception (`:334`). The same skill already has the right shape for a cross-cutting option: `## Worktree binding` (`:257-270`) with a "Resolution (before Wave 0...)" bullet. The Required Input row (`:242`) does tell the model the clamp exists before it reads Wave 0, so this is a structure and maintenance weakness, not a wrong behaviour (CR-04). Second defect: the frozen bullet says "the Wave 6b fallback review may still run at the clamped level" (level 1), but the wave map says Wave 6b is "(L3)" (`:315`) and the Wave 6b bullet says "L2+" (`:338`). The "(L3)" and "L2+" labels already disagreed before the unit (parent lines 292 and 311); the unit added a third level (CR-03). |
| Refs | follows | One paragraph in `refs/state-machine.md:95-100`: no new state, no shell token (`test_tn50` stays green). The rule "use those clamped values for every ordinal and conflict-tier test in this skill and its refs" (`SKILL.md:328`) covers `refs/merge-guard.md` and `refs/conflict-mechanical.md` without editing them. Top skills keep each ref per wave; adding a ref for one clamp would be over-building. |
| Scripts | differs on purpose | No script changed. The clamp is a protocol rule the model follows; the issue and design say so (issue 1276 "Drawback"; release-testing design `:546`). The tests exercise the reference model (`fsm.py:1023-1032`), not the live path. This skill routes other Wave 0 decisions through core helpers named in its text (`plan_gate_ok` `:323`, `pr_head_ok` `:325`, `should_arm_ci_wait` `:340`) and the clamp has no such public helper, but no public helper is needed: a helper named in prose is as optional as the prose. |
| Templates | not applicable | pr-submit has no template for this. |
| Tests | follows (one pin changes only under CR-04's larger option) | Ten named tests: behaviour on the reference model plus text pins, the same mix pr-submit already uses. No test asserts a line or file count. The order pin (`tests/pr_submit/test_static_grep.py:919-922`) locks the frozen bullet after the plan gate bullet; `:907` (`len(bullets) == 1`) restates the design's "one new bullet". The plan's "tests pin them" holds only for the plan gate line (its whole line is a key in `tests/skills/test_worker_contract.py:3329`), not for the Wave 4 sentence (pinned only by a substring, `test_static_grep.py:728-733`) or the Wave 6b label (no pin). |
| Return contract | differs and should change | The Output Contract table (`SKILL.md:274-295`) has no frozen field, and the run log records nothing either (`:242`: "nothing in the run log records it"). A consumer cannot tell from the block or the log that a run was frozen. The release-testing design's record row R1 (a row of that design's release record, not runbook step R1) reads `status` and `run_log_path` only (`:542`), so nothing named breaks today. Whether to record it is the owner's call (CR-02). |
| Error table | follows | No frozen row is needed: the option adds no halt. Row `:387` ("At L0 the create path still rebases") has no frozen note; see CR-11. |
| Worker stance | follows | pr-submit is on the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:24`); the frozen option changes nothing there. The two consumers print the command for the person's session instead of running it (`promote.sh:636-640`, `release.sh:535-538`). |

**Piece 2: branch roles file and staging set-up (not a skill)**

The identity design states it adds no command, skill, ref or agent (identity design `:26`), and none was added. That is right: a 9-line data file and a one-function reader need no skill. The identity design names its tests T1 to T5: T1 `test_no_typed_names.py` (slice 2, not built), T2 `test_github_files_and_floors.py`, T3 `test_roles_file.py`, T5 `test_staging_parity.py`; T4 was cut in the design. Judged as code and docs:

| Part | Verdict | Evidence and reason |
|---|---|---|
| Data file | follows | `.github/branch-roles.conf:1-8` is the design's exact text (identity design `:80-89`). |
| Reader (package code) | follows | `branch_roles.py:32-58`: strict `configparser`, one `ValueError` per case, read at call time (design `:93`). It grew beyond "about 12 lines" to emulate `git config` quoting and comments (`:17-29`) so shell and Python read the same value, which test T3 checks: the growth serves a stated requirement. |
| Script | follows, with two weaknesses | `scripts/staging_parity.py`: read-only by construction (`gh_read` `:65-76` accepts one `repos/` or `orgs/` path; `gh_graphql` `:95-108` one fixed query), one line per item, an item that raises is never a pass (`:701-708`), `PARITY_OK items=21` only when all pass (`:709-711`). The 21 items (`:658-680`) equal design `:331`. It types the repository name (`:36`) but no branch name, as designed. Two paths that do not raise are weaker than the design: the `ci-checks` item checks only that the reference names are present, not that the `Tests` names are equal, and says "the same names" even for a correct proof (the head of 1311 has 8 check runs with 7 distinct names; the latest merged pull requests 1376 and 1377 have 6 names) (CR-05); and `gh_read` ignores gh's exit code, so a 200 status with a cut body reads as `(200, None)` (CR-06). |
| Tests | follows, with missing negative cases (T1 absent with slice 2) | T3, T2 and T5 exist (`tests/identity/`); no size assertion (grep, this run). T1 belongs to slice 2, which was not built. No case covers an extra check name on the proof (CR-05), a 2xx answer whose body does not parse (CR-06), or stale or missing installed hooks (CR-08). |
| Hook version practice | follows | Stamps bumped (`launch-level-guard.sh:10` 6, `launch-level-pre-push.sh:2` 4); the claim check pins the new guard line (`orca_worktree.py:1021-1022`) and reports an installed guard without it as stale (`:1165-1170`). This is the existing practice, applied twice. |
| Runbook (docs) | differs and should change | `docs/developer-guide/branch-protection.md:82-144` follows section 13.4 of the identity design, plus one justified addition (`read:project` in R4 and R8, `:94,98`). But the proof step (`:129`) opens the proof with plain `/sc:pr-submit --monitor 3` and says "If `--monitor 3` proposes a fix for a comment line, stop the run". At level 3 the skill does not propose: it applies, commits and pushes without asking (`SKILL.md:334-336`). The option built to prevent exactly that, `--frozen-head`, merged the same day (pull request 1311, 2026-12-11 17:11) after this runbook (1290, 09:42) and was never wired in. See CR-01, whose amended fix also adds `--timeout 1800` and makes a repeat open a new proof pull request. The runbook also does not name the machine that runs the parity script (CR-12) or say to push the proof head before the pull request is opened (CR-16). |
| Return contract, error table, worker stance | not applicable | No command or skill. The script's contract is its last line and exit code (`:709-716`), which is clear. |

## 3. What the invented caps did

**Piece 2: the size figures did not bind.** Every delivered file is larger than its design figure: reader 58 lines against "about 12" (identity design `:19,212`), parity script 720 against "about 160" (`:34,68,212,323`), T3 128 against "about 40" (`:198`), T5 217 plus a 204-line `conftest.py` against "about 50" (`:210`); T2 is 90 against "about 90" (`:200`). `tests/identity` totals 639 lines against "about 230 lines in all" (identity design `:212`). The growth went into stated requirements (git-config parity in the reader, the 21 items and their PASS rules in the script, the three T5 cases), not padding. No content was squeezed out, no logic was moved to the wrong layer, and no test asserts a size. The closeout ceiling sentence (`:38`) concerns skill text, and piece 2 has none. Issue 1268's "keep the diff under 100 changed lines (an estimate)" covers only the remaining runbook or parity fixes, and no such change exists yet. What piece 2 lost was not lost to a cap: slice 2 simply has no issue (section 4).

**Piece 1: the line figure did not bind, the scope rules did.** "About fifteen lines of code" (release-testing design `:548`) and "about 15 lines of code ... under 400 changed lines" (issue 1276 "Fix approach") did not bind: `fsm.py` had 39 lines added and 6 removed (`git diff --numstat cdcf8f2f1^1 cdcf8f2f1 -- src/superclaude/pr_submit/fsm.py`), and the whole merge was 303 insertions and 9 deletions over 11 files. What bound were the scope rules that travelled with those figures:

1. Issue 1276: "Allowed files: the six source/documentation paths and five test paths ... Stop and ask first if the implementation needs another source file", and design `:554`: "one new Wave 0 bullet after the existing ones ... do not reword Wave 4 or Wave 6, tests pin them".
2. The plan widened both (`.dev/tasks/done/TASK-WF-implementIssue12-20261211-192428/TASK-WF-implementIssue12-20261211-192428.md:21`): "Do not reword the existing Wave 4, Wave 6 or Wave 6b bullets of the pr-submit skill, the existing Wave 0 plan gate bullet or the Wave 0 merge-guard bullet: tests pin them. New text goes in new bullets, rows and lines." And `:23`: "No run-log event, state or persisted field is added, so nothing records the flag for a resumed run."

What those rules did, each traced to a file:

- **The resume gap became a documented limitation instead of a fix.** Recording the flag would touch the run log (`src/superclaude/pr_submit/run_log.py`, outside the allowed files), so the text says "Type it again with `--resume`: nothing in the run log records it" (`SKILL.md:242`). The design's cut list removed a state that records findings and opens fix pull requests (release-testing design `:548`); recording the flag itself was never cut. The plan's `:23` turned that cut into "no persisted field". The scope rules contributed to this gap (task package `:23`; issue 1276 "Stop and ask first if the implementation needs another source file"); the size figures did not. The design was also silent on resume, and `--worktree` carries the same "type it again" sentence with no cap behind it (`SKILL.md:243`), so the scope rule is a contributing cause, not the only one.
- **Two contradictions were left standing because the neighbouring bullets were not reworded.** The plan gate bullet still says "every ordinal" (`SKILL.md:323`) beside the bullet that skips it (`:328`); the Wave 6b bullet still says "L2+" (`:338`) beside the frozen text that says the fallback may run at level 1 (`:328`). The plan's "tests pin them" (task package `:21`) is true only for the plan gate line (its whole line is a key in `tests/skills/test_worker_contract.py:3329`, so a reword means editing that registry too). It is false for the Wave 4 sentence, which a test holds only by a substring (`test_static_grep.py:728-733`), and for the Wave 6b level label (no test in `tests/` holds the string "L2+ decline fallback" or "Wave 6b (L2+"; grep this run).
- **The rule got a bullet instead of a home.** The sibling cross-cutting option `--worktree` has its own section (`SKILL.md:257-270`); `--frozen-head` is spread over twelve places (command five, skill four, ref one, user guides two) with no section that owns it. The design's "one new Wave 0 bullet" and the test pin `len(bullets) == 1` (`test_static_grep.py:907`) hold that shape in place.

Refs were not merged or dropped, no logic was pushed into a script, and nothing the top skills have (Will Do and Will Not Do, input and output contract, per-wave ref loading) is missing from pr-submit because of this unit.

## 4. Missing: what the unit needs and its design did not say

1. **The proof pull request of piece 2 should use piece 1.** The identity design was written before `--frozen-head` existed and says only "Fixes that `--monitor 3` proposes for a comment line are not wanted: if it would push one, stop the run" (identity design `:352`). The runbook copied that without the "if it would push one" clause (`branch-protection.md:129`). Neither design names the link, and nobody added it when 1311 merged. Adding the flag alone is not enough. The proof command needs `--frozen-head` and `--timeout 1800` (the release script's frozen command carries `--timeout 1800`, `release.sh:537`), and `--timeout` (default 600 s, `SKILL.md:237`) does not extend the 300 s silence window after which a quiet bot counts as absent (`refs/augment-poll.md:119`). A frozen run cannot ask a bot to review again, so a repeat of the proof after a vendor fix (runbook step R3, `:93`) must close the first proof pull request and open a new one from a fresh head. The cost: the proof no longer tests the level 3 draft path (at level 3 the skill opens the pull request as a draft and holds it there until its final check, `SKILL.md:241`) that fix pull requests into staging take; a second proof is the owner's choice. Finding CR-01.
2. **A frozen run must survive `--resume`, and a run should say that it was frozen.** Release-testing design section 19 never mentions resume. A resumed run typed without the flag gets the default level 3 (`SKILL.md:233`) and may edit, commit, push, reply and resolve on the frozen pull request: a lost `--frozen-head` fails open, while a lost `--worktree` fails closed (`:325`, `pr_head_mismatch`). The backstops cover the scripted promotion merge and the scripted release merge only: `promote.sh:487` and `release.sh:582` merge only with `--match-head-commit`, and the release heads are protected branches (`protect-staging.json` `pull_request` rule; `branch-protection.md:18`). The promotion's hand merge (`promote.sh:482-485`) and the release button merge (`release.sh:620-622`) are not pinned. The promotion head `promote-<sha7>` is not protected, so a fix commit lands there; the scripted merge then refuses and the promotion stops, but a merge by hand would land it. Either way the frozen promise is broken. Separately, no result-block field and no run-log entry says a run was frozen (`SKILL.md:274-295`, `:242`); the release-testing record (row R1) and any later audit can only infer it from the report text. Recording the flag reverses issue 1276's "No new state or rebase guard is needed", so it is the owner's call: keep the documented limit, or reuse the existing `run_started` event and fold the flag one way on resume, as the run log already folds its effective round clamp and draft ownership (`run_log.py:219-239`, `:286-293`). Finding CR-02.
3. **What a level 1 run does when Augment declines a large pull request.** Release-testing design decision D19.3 (the decision on review findings during a promotion, including this decline and fix pull requests into staging) calls this case "likely" for a promotion (`:542`) and cites `refs/auggie-fallback.md:35` for posting one review comment; what is missing is a rule for the level. The skill gates Wave 6b at "L3" (`SKILL.md:315`) and "L2+" (`:338`); the reference model runs it at any armed level (`fsm.py:1202-1207`); the frozen bullet says it "may" run (`:328`). A model following `:338` runs no fallback at level 1, and the skill names no outcome for a decline it does not handle. Finding CR-03.
4. **Slice 2 needs its own issue.** The identity design says slice 2 is "Own issue, independent of 1b and 1c, after 1a" (`:180`) and lists hole 5 (`:162`), but no issue exists (three searches, section 1). Its parts are still open: `reflect/config.py:44` defaults to `integration`; `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md:5` still says the review rule applies to pull requests "into `integration` or `master`", which the design asked to fix first (`:182`) because it is wrong the day `staging` exists; test T1 is absent. Finding CR-07.
5. **The parity tests have no negative case for the paths that matter.** No case adds an extra check name to the proof head (the code checks only missing names, `scripts/staging_parity.py:639-654`; a V3 probe with one staging-only check returned PASS and "the same names"). No case gives a 2xx answer whose body does not parse (a fake `(200, None)` for the organization-secret read returned PASS, `:542-557`). No case makes the installed hooks stale or missing (the fixture always copies the current source, `tests/identity/conftest.py:182-190`). Findings CR-05, CR-06, CR-08.
6. **The proof step never says to push its head.** `branch-protection.md:129` says only "Cut the head branch from the staging tip with one trivial commit" (the same words in identity design `:337`), and `/sc:pr-submit` opens the pull request with `gh pr create --head`, which does not push; the skill assumes "the branch is already published when `gh pr create` runs" (`SKILL.md:322`). An unpushed head makes the create fail with nothing opened, so this fails closed; it predates the unit. Finding CR-16.

Checked and not missing: the release skills already read the roles file with the HANDOFF line (`src/superclaude/skills/sc-release-testing-protocol/SKILL.md:39`); the parity script covers every inventory row (design `:331`); the hook version guard and its claim check were bumped together (`orca_worktree.py:1021-1022,1165-1170`).

## 5. Reuse

What was searched (this run): Grep `class ForbiddenCommand|class Gh\b|def _gh\(|"--method", "GET"` over `src/**/*.py` and `scripts/**/*.py`; Grep `Forbidden|read_only|READ_ONLY` in `src/superclaude/cli/issue_watch`; Grep `branch_roles|branch-roles.conf` over `src scripts tests .github`; Grep `frozen` over the pr-submit command, refs and user guides; Read of `src/superclaude/cli/estimate/survey.py:60-110`.

Reused well:
- Piece 1 reuses the level 1 ceiling and the `PROPOSED` state (`fsm.py:1023-1032`; `refs/state-machine.md:95-97` "adds no new state, gate or override") and the existing run-log events for findings (`SKILL.md:299`). This is the cheapest correct shape.
- Piece 2: the parity script reuses `roles()` (`staging_parity.py:32,691`), `APPROVERS_BRANCH` (`:33`) and `render_branch` and `compare_bodies` from `scripts/apply_org_rulesets.py` (`:128-136`); the release skills read the file with the HANDOFF line rather than a second reader (`sc-release-testing-protocol/SKILL.md:39`); `apply_org_rulesets.py` and `complexity_facts.py` call `roles()` (Grep hit list).

Should reuse and does not:
- **The proof pull request does not use `--frozen-head`** (`branch-protection.md:129`). Finding CR-01.
- **The run log's restriction fold is not reused for the flag.** The run log already folds an effective round clamp and draft ownership across a resume (`src/superclaude/pr_submit/run_log.py:219-239`), and its clamp fold is one-way (`:286-293`); the same pattern would carry `--frozen-head` across `--resume` if the owner chooses to record it. Finding CR-02.
- **The branch-name pattern is copied, and one loader exists three times.** `branch_roles.py:11-12` copies the hook's pattern (`launch-level-pre-push.sh:32`, `L2_RE_BR`) with only a comment as the link; `apply_org_rulesets` is loaded by hand in `scripts/staging_parity.py:128-136`, `tests/identity/test_github_files_and_floors.py:37-43` and `tests/org_rulesets/conftest.py:24` (low stakes). Finding CR-09.

Checked and correctly not reused:
- **No shared read-only `gh` guard fits the parity script.** The enrichment lead says `src/superclaude/cli/issue_watch/github.py` holds a `ForbiddenCommand` allow-list; the file on disk has no `Forbidden`, `read_only` or `READ_ONLY` text (Grep, this run), so the lead is wrong for this tree. `estimate/survey.py:67` `class Gh` is a retry wrapper with no method check. `scripts/complexity_facts.py:217-222` `_gh` is a read-only guard, but it allows only `issue view` or `pr view`, and `scripts/worktree_cleanup.py:1571-1576` refuses command shapes (`RefusedCommand`); neither accepts the `gh api repos/...` GET paths the parity script needs. So the parity script's own guard (`:65-108`) stays right, and it is narrow enough for a one-off script.
- **CI polling for the consumers of a frozen run.** `promote.sh` and `release.sh` call pr-submit's own `poll-ci-checks.sh` (`promote.sh:366-375`, `release.sh:545-555`), so the frozen run's skipped CI wait is not rebuilt elsewhere.

## 6. Every size, line-count or file-count cap found

Groups A and B are reported as found; none of them is a limit this review accepts. Group C is the repository's real guidance, which stays. No source file and no test of the unit holds a line-count or file-count assertion (Grep of `tests/identity`, Read of all ten frozen tests). In the table, "the guide" is `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, and D19.6 is the release-testing design's size and shape table for the frozen option (`:548-556`).

| Group | Where | Words (quoted) | Kind | Bound? |
|---|---|---|---|---|
| A. Size, line or file-count cap | issue 1276 body, "Fix approach" | "Estimate: about 15 lines of code plus protocol text, docs and 10 tests, under 400 changed lines in all." | size estimate | no (303 insertions, 9 deletions) |
| A. Size, line or file-count cap | release-testing design `:548` (D19.6) | "About fifteen lines of code plus text and tests" | code size | no (`fsm.py` 39 added, 6 removed) |
| A. Size, line or file-count cap | issue 1268 body, "Fix approach" | "keep the diff under 100 changed lines (an estimate)" | diff size | not yet (no change made under it) |
| A. Size, line or file-count cap | identity design `:19` | "about 12 lines of `configparser`" | code size | no (58) |
| A. Size, line or file-count cap | identity design `:34`, `:68`, `:323` | "about 160 lines" | script size | no (720) |
| A. Size, line or file-count cap | identity design `:38` | "Model skill for style: `sc-closeout-protocol` (127 lines, 13 files, 3 scripts) ... Nothing here comes near that ceiling." | skill-size ceiling | no (no skill text in piece 2) |
| A. Size, line or file-count cap | identity design `:198`, `:200`, `:206`, `:210` | "about 40 lines", "about 90 lines", "about 50 lines", "about 50 lines" (T3, T2, T1, T5) | test size | no (128, 90, not built, 217) |
| A. Size, line or file-count cap | identity design `:212` | "Size against the ceilings ... 1 module (about 12 lines of code), 1 script (... about 160 lines ...), 5 test files counting `__init__.py` (about 230 lines in all)" | totals | no (`tests/identity` is 639 lines) |
| B. Scope or shape rule that acted like a cap | issue 1276 body, "Fix approach" | "Allowed files: the six source/documentation paths and five test paths listed under Components Affected" | file-count scope | yes (section 3) |
| B. Scope or shape rule that acted like a cap | issue 1276 body, "Fix approach" | "Stop and ask first if the implementation needs another source file" | file rule | yes (a contributing cause of the resume gap, section 3) |
| B. Scope or shape rule that acted like a cap | release-testing design `:554` (D19.6) | "one new Wave 0 bullet after the existing ones ... (PS-1b; do not reword Wave 4 or Wave 6, tests pin them)" | text shape | yes (one bullet, placed last) |
| B. Scope or shape rule that acted like a cap | task package `:21` | "Do not reword the existing Wave 4, Wave 6 or Wave 6b bullets ..., the existing Wave 0 plan gate bullet or the Wave 0 merge-guard bullet: tests pin them. New text goes in new bullets, rows and lines." | text scope | yes (two contradictions kept) |
| B. Scope or shape rule that acted like a cap | task package `:23` | "No run-log event, state or persisted field is added, so nothing records the flag for a resumed run." | scope | yes (resume gap) |
| B. Scope or shape rule that acted like a cap | task package `:24` | "Edit only under `src/superclaude/`, `docs/user-guide/` and `tests/pr_submit/`." | folder scope | no effect traced in this review |
| B. Scope or shape rule that acted like a cap | `tests/pr_submit/test_static_grep.py:907` | `assert len(bullets) == 1` | count pin on the frozen bullet | holds the one-bullet shape |
| C. Real guidance (not invented, not for removal) | the guide `:53-54` | "~80-150 lines", "~200-500 lines" (column "Typical Size") | command and skill size | pr-submit is 132 and 408 lines; within it |
| C. Real guidance (not invented, not for removal) | the guide `:686` | "max ~400-500 lines" | SKILL.md main text | pr-submit SKILL.md is 408 lines |
| C. Real guidance (not invented, not for removal) | the guide `:688` | "at most 2-3 refs loaded" | refs loaded at one time | kept as guidance |
| C. Real guidance (not invented, not for removal) | the guide `:785` | "(~80-150 lines)" | thin command | pr-submit command is 132 lines |
| C. Real guidance (not invented, not for removal) | the guide `:787` | "under 500 lines" | SKILL.md size | pr-submit SKILL.md is 408 lines |

Excluded from the table: the IronFlow research note (`/home/coder/workspaces/IronFlow/.dev/brainstorms/20261206-multi-coordinator-desk/ic-skill-rules-and-models.md:67`) is in another repository, and no issue or design of the unit cites it.

Not caps, and kept: `tests/identity/test_staging_parity.py:45` (`len(statuses) == 21`) checks the named 21-item inventory, not a size. The operational limits (review rounds, the conflict-file limit, poll intervals, branch-name length) and the parity script's read bounds govern runtime safety: `staging_parity.py:92` (`first:20` project workflows; 7 exist per identity design `:314`), `:577`, `:589`, `:643` (`per_page=100`), `:615` (`per_page=30` closed pull requests, then the newest merge by `merged_at`). Issue 1379 (open; filed to remove invented size caps from tests) lists hard ceilings only in release-prep and release-testing tests outside this unit.

## 7. Graded findings

Graded by what changes if the text is corrected. IDs are neutral (CR-01 onward, then OI-1 for the open item) and do not encode the grade. The dispute record names each variant's own finding ID: V1 used B, M and N numbers, V2 used F-numbers, V3 used QA-numbers. The evidence was re-read by the variants and, where the debate's Scoring Matrix marks it, by the debate orchestrator.

| ID | Grade after debate | Piece | Claim | Evidence (path:line) | Consequence if corrected | Dispute record |
|---|---|---|---|---|---|---|
| CR-01 | **Blocking** (Safety: acts outside the declared scope; Decision: changes named step R6 and R3's repeat rule) | 2, uses 1 | The staging runbook's proof opens with plain `/sc:pr-submit --monitor 3`. Its only guard ("If `--monitor 3` proposes a fix ... stop the run") keys on a level 1 state: level 1 proposes, but level 3 applies, commits and pushes with no operator step. The design's "if it would push one" was dropped. | `docs/developer-guide/branch-protection.md:129`, `:93`, `:96`, `:100`, `:135-144` (proof evidence P1 to P8, the eight things the proof must show, and the clean-up); `SKILL.md:334` ("At L1 ... PROPOSE ... At L2+ the skill applies the diagnosed edits ITSELF"), `:335` ("Only L3 proceeds to Wave 6"), `:336`, `:340`; `refs/troubleshoot-dispatch.md:71-72` ("a warning only"); identity design `:311`, `:337` ("one trivial commit"), `:352`; release-testing design `:540`, `:542`; `promote.sh:638`; merge times 1290 09:42, 1311 17:11 on 2026-12-11 (`git log -1` of `b0de334c1`, `cdcf8f2f1`); `.github/rulesets/protect-staging.json:6` (only `refs/heads/staging` protected) | Add `--frozen-head` and `--timeout 1800` to the proof command at `branch-protection.md:129` (and the design copy, identity design `:337`); keep `--monitor 3` typed (release-testing design `:540`); delete the stop sentence; rewrite R3's "run R6 again" (`:93`) so a repeat after a vendor fix closes the first proof pull request and opens a new one from a fresh head (a hand-posted review comment only if the owner records that it does not prove review on open); state that `--timeout` does not extend the 300 s silence window (`refs/augment-poll.md:119`); state the cost: the level 3 draft path of fix pull requests into staging goes untested (a second proof is the owner's choice); add a test in `tests/docs/test_branch_protection_rulesets.py` that the proof command carries `--frozen-head`. Harm is small: the proof head is a throwaway that cannot merge (`:129`). | V1 Blocking; V2 none, then Note, then Medium, then Blocking (Round 2.6: the correction also changes R3); V3 none, then Blocking. Unanimous after Round 2.6. |
| CR-02 | **Medium** | 1 | `--resume` loses the flag (nothing records it) and the result block has no frozen field. A lost flag fails open to the default level 3, unlike `--worktree`, which fails closed. | `SKILL.md:233` ("defaults to 3"), `:242` ("nothing in the run log records it"), `:243`, `:274-295`, `:325` (`pr_head_mismatch`); `run_log.py:219-239`, `:286-293`; `models.py:46`; `tests/pr_submit/test_run_log.py:175`, `test_codex_reviews.py:441` (`len(EventType) == 45`); `promote.sh:487`, `release.sh:582`; task package `:23`; issue 1276 "No new state or rebase guard is needed" | Owner's call first, because it reverses issue 1276's "No new state" line: either keep the documented limit, or reuse `run_started` (no new event type), add the step that writes it, fold it one way in `rebuild_state` like the clamp fold, let either source freeze the run on a mismatch, read it before Wave 0, add `frozen_head` to the Output Contract, then drop "Type it again with `--resume`" from `SKILL.md:242`, `commands/pr-submit.md:58` and `docs/user-guide/commands.md:635`. No public clamp helper. | V1 M2, V2 F-03, V3 QA-6: Medium in all three. Fix narrowed in Round 2 (no helper) and amended in Round 2.6 (fault-finder items INV-004 and INV-005: reuse the start event; the owner decides). |
| CR-03 | **Medium** | 1 | The fallback review's level is stated three ways: wave map "(L3)", bullet "L2+", frozen bullet "may still run at the clamped level" (level 1); the reference model runs it at any armed level. The first two disagreed before the unit; the unit added the third. | `SKILL.md:315`, `:338`, `:328`; parent `SKILL.md` lines 292 and 311 (`git show cdcf8f2f1^1:...`); `fsm.py:1202-1207`; release-testing design `:542`; `refs/auggie-fallback.md:28`, `:35`; `test_static_grep.py:275-279` (a pin that checks presence only); `commands/auggie-review.md:53-54` | State one level in both `SKILL.md:315` and `:338` (the reference model's "any armed level" matches the frozen intent) and say what a level 1 run reports after a decline. Optional, the owner's choice: a frozen-only `--no-remediation-offer` clause on the fallback call (safe for the tests, since the pin checks presence only). | V1 M3, V2 F-01: Medium; V3 no finding (layout only). Attribution corrected in Round 2 (the first conflict predates the unit); fault-finder item INV-010 keeps both lines in the fix. |
| CR-04 | **Medium** | 1 | The frozen rule is one Wave 0 bullet placed after the plan gate bullet it overrides, which still says "every ordinal"; the Wave 4 bullet still says "fix these? y/n" with no frozen exception; a test pins the late order. | `SKILL.md:323` ("(every ordinal"), `:328` ("apply it before the Wave 0 bullets above run"; 276 words), `:334`, `:242`, `:257-270` (`## Worktree binding` as the sibling shape); `test_static_grep.py:907` (`len(bullets) == 1`), `:917`, `:919-922`, `:728-733`; `tests/skills/test_worker_contract.py:3329` | Cheapest: append one clause to `SKILL.md:334` ("frozen: report per the Wave 0 frozen head bullet"), which keeps the only Wave 4 pin (a substring); leave the plan gate line (a whole-line registry key) and rely on `:328`. Larger option: a before-Wave-0 step or a `## Frozen head` section, which needs the order pin and the registry key changed. | V1 M1 (placement), V2 F-06 (Wave 4): Medium; V3 no finding. Unanimous Medium. |
| CR-05 | **Medium** | 2 | Parity item `ci-checks` checks only that the reference names are present (`want - got`), a weaker rule than the equality of the `Tests` workflow's names that proof item P2 asks for. Its PASS text "the same names" is false for a typical correct proof (8 names against 6), and an empty reference list passes with nothing compared. | `scripts/staging_parity.py:576-581`, `:636-655` (`:639`, `:649`, `:654`); identity design `:331`, `:344`, `:345`; `branch-protection.md:136-137`; `.github/workflows/test.yml:1-7`, `:12`, `:50`, `:83`, `:145`, `:192`; V3 probe ("PASS", "3 checks, the same names"); V2 probe (8 against 6 gives PASS; one missing name gives FAIL); pull request 1311 head has 8 check runs, 7 distinct names | Compare the `Tests` workflow's job names for equality on both heads (read `actions/runs/<id>/jobs`, or match check suites to the `Tests` run), compare sets, keep "every workflow ran", reword the PASS line to what is checked, and reject an empty reference (or pick the newest merged pull request whose `Tests` ran: the owner's call). Add regression cases for an extra `Tests` job and an empty reference. | V3 QA-3 Blocking; V1 and V2 no finding, then Note, then Medium. Ruling Medium: no input that can occur today changes the verdict when corrected (no staging-only job; every workflow lists `[master, integration, staging]`); the missed direction cannot weaken protection; the owner also reads P2 directly. |
| CR-06 | **Medium** | 2 | `gh_read` ignores gh's exit code, so a 200 status line with a cut body gives `(200, None)`. The organization-secret item discards the body and passes on the status; two items decide from the body (`required_checks`, `classic_protection`). | `scripts/staging_parity.py:73-76`, `:79-89`, `:106`, `:271-299` (`:276`, `:278-283`, `:295`, `:297`), `:469`, `:503`, `:539`, `:542-557`; identity design `:312`, `:327`, `:333`; `branch-protection.md:95`, `:100`, `:118`; live: `gh api --include` gives exit 1 with "HTTP/2.0 404 Not Found" on `branches/integration/protection` (V1, V2, V3, fault-finder); organization secrets give 403 to the `maintain` login (V2) | In `gh_read`: a non-zero exit, or a body that does not parse, is a failed read (status 0) only when the reported status is 2xx or missing; 4xx and 5xx keep their status (the items that treat 404 as a normal answer must keep working); keep an `isinstance` test at `:542`; never copy `gh_graphql`'s `200 if returncode == 0 else 0` (`:106`). Add a `(200, None)` regression case. This becomes Blocking-grade the day any branch gets classic protection. | V3 QA-4 Blocking; V1 Medium; V2 Note, then Medium. Ruling Medium: the case that can occur (a cut 200 on organization secrets) gives a PASS that is right in substance (only admin access matters there, and a non-admin gets 403); the cases that decide from the body cannot occur while no branch has classic protection. |
| CR-07 | **Medium** | 2 | Design slice 2 (typed branch names out of installed text, test T1, hole 5) has no issue, while issue 1268's summary says "a rename is one edit". | identity design `:162`, `:180-184`, `:192`; `src/superclaude/cli/reflect/config.py:44` (`_DEFAULT_BASE_BRANCH = "integration"`), `:259`; `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md:3`, `:5`; no `tests/identity/test_no_typed_names.py`; issue searches (V1 three, V2 one, V3 three) found none; `grep -rnw integration src/superclaude/{commands,skills,cli}` gives 97 lines in 53 files (V2, Round 1) | File the slice 2 issue from identity design `:180-184` before `staging` is created, and link it from the rename section `branch-protection.md:71-80`. | V1 M4, V2 F-10: Medium; V3 discussed it, no grade. Unanimous Medium. |
| CR-08 | **Medium** | 2 | No test makes the installed hooks stale or missing: the fixture always copies the current source. | `tests/identity/conftest.py:182-190`; `tests/identity/test_staging_parity.py` (no `installed-hooks`, `hooks_dir` or `stamp` text); `scripts/staging_parity.py:408-433` | Add missing-hook, old-stamp and missing-staging-floor cases to T5. | V3 QA-7: Medium; V1 and V2 conceded it in Round 1. Unanimous. |
| CR-09 | **Medium** | 2 | The branch-name regex is copied from the hook with only a comment as the link; the `apply_org_rulesets` loader exists three times (low stakes). | `src/superclaude/cli/branch_roles.py:11-12`; `launch-level-pre-push.sh:32`; `scripts/staging_parity.py:128-136`; `tests/identity/test_github_files_and_floors.py:37-43`; `tests/org_rulesets/conftest.py:24` | A three-line test that the Python pattern equals the hook's `L2_RE_BR`; optionally one shared loader in `tests/identity/conftest.py`. | V2 F-12: Medium; V1 (regex only) and V3 agreed. Unanimous. |
| CR-10 | **Note** | 1 | Issue 1276 ("Keep ... CI waiting") and release-testing design D19.2 ("waits for CI") describe level 1 without its arming condition. Level 1 never waited after `proposed`, before or after the unit, so "Keep" is met. The frozen bullet's CI sentence is a necessary condition, not the full list. | `src/superclaude/pr_submit/ci.py:79-87` (identical at `cdcf8f2f1^1`); parent `fsm.py:1052-1056`; parent `SKILL.md:313`; `SKILL.md:328`, `:341` (`pr_conflicting`); release-testing design `:540`, `:548`; `promote.sh:366-375`, `release.sh:545-555`; commit `79801d3ba` (3 files, 3 lines, text only); `refs/run.md:19` | Correct design D19.2's sentence when the design is next edited; add the `pr_conflicting` skip to the frozen bullet's CI sentence. | V1 N3 Note; V2 F-02 Medium, then Note; V3 QA-1 Blocking, then Note (after reading the parent commit). Unanimous Note. |
| CR-11 | **Note** | 1 | At `--monitor 0` the create path rebases a behind branch locally, while the Will Not lines say "at any `--monitor` value". The pull request head is not changed, because `gh pr create --head` never pushes. | `SKILL.md:242`, `:322`, `:376`, `:387`; `commands/pr-submit.md:127`; `gh pr create --help` ("Use `--head` to explicitly skip any forking or pushing behavior"); `promote.sh:638`, `release.sh:537` (both type `--monitor 3`); issue 1276 "No new state or rebase guard is needed"; release-testing design `:540` ("No rebase clamp is needed") | Add "the local checkout may be rebased at level 0; the pull request head is not" to `SKILL.md:376` and `commands/pr-submit.md:127`. | V1 N2, V2 F-05: Note; V3 QA-2 Blocking, then Note. Unanimous Note. |
| CR-12 | **Note** | 2 | The parity item `installed-hooks` reads the hooks of the machine that runs the script; runbook steps R5 and R6 do not name that machine. | `scripts/staging_parity.py:417-433`, `:687-689`; `branch-protection.md:86`, `:90`, `:94`, `:95-96`, `:98` ("sign in as the `maintain` account again") | Add "on the machine that runs the agents" to R5 and R6, or pass `--hooks-dir`. | V1 M5 Medium, then Note; V2 Note; V3 Medium. Ruling Note: R8 places the GitHub CLI of steps R4 to R8 on the agents' machine, R0 checks that machine by hand, and the item fails closed on stale hooks. |
| CR-13 | **Note** | 1 | The command's Will Not line lacks "merge the base into the PR head", which the skill's line has. | `commands/pr-submit.md:127`; `SKILL.md:376` | Add the words. | V1 N1; V2 and V3 agreed. Unanimous. |
| CR-14 | **Note** | 1 | The installed skill names "item PS-1b of the design", a design not installed anywhere else; about ten exact doc phrases are pinned by one test. | `SKILL.md:328`; `tests/pr_submit/test_merge_guard_protocol.py:1047` | Wording only. | V2 F-08; V1 and V3 agreed. Unanimous. |
| CR-15 | **Note** | 2 | The identity design still carries its size words ("about 12", "about 160", "about 50", "Nothing here comes near that ceiling"). | identity design `:19`, `:34`, `:38`, `:210`, `:212`, `:323`; issue 1379 (open) body | Route to issue 1379; the owner says there whether the identity design text is covered. | V2 F-15; V1 (cap table only) and V3 (recommendation) agreed. Unanimous. |
| CR-16 | **Note** | 2 | The runbook never says to push the proof head before `/sc:pr-submit` opens the pull request with `gh pr create --head`, which does not push; an unpushed head fails closed. | `branch-protection.md:129`, `:144`; identity design `:337`; `SKILL.md:322` ("the branch is already published when `gh pr create` runs") | Add "push the head branch" to the proof step. | Fault-finder only (LOW); not debated; predates the unit. |
| OI-1 | **Open item, not graded** | 2 | Issue 1268's five live items are not done: install on the agents' machines, create `staging`, apply its ruleset, parity run to `PARITY_OK items=21`, the proof pull request. | live: `branches/staging` HTTP 404, `rules/branches/staging` `[]`; installed hooks `~/.claude/hooks/launch-level-guard.sh:10` version 5 and `launch-level-pre-push.sh:2` version 3 against source 6 and 4; `branch-protection.md:84`, `:86-100`; identity design `:358-370` (the owner's admin login) | Report beside the verdict; keep issue 1268 open; do not call staging ready; run the runbook (with CR-01's fix) after the guards are installed. | V1 and V2 pending live work; V3 QA-5 Blocking, withdrawn in Round 1. Unanimous. |


Where the leads disagree with the files: the frozen bullet is 276 words (`wc -w` of `SKILL.md:328`), not "about 330"; `src/superclaude/cli/issue_watch/github.py` holds no `ForbiddenCommand` allow-list (Grep, this run); the clamp is at `fsm.py:161-163`, one line later than the lead's `:160-162`; `estimate/survey.py:67` is a retry wrapper, not a guard; and the `fsm.py` change is 39 added and 6 removed lines, not 45. Every other lead re-read held, including the 21 parity items, the hook stamps, the four byte-equal mirrors, the live 404 and `[]`, and the 17 and 72 test passes.

## 8. Verdict and recommended changes

**Verdict: FAIL.** 1 Blocking (CR-01), 8 Medium (CR-02 to CR-09), 7 Notes (CR-10 to CR-16), 1 open item (OI-1).

Each piece on its own is close to sound. Piece 1 does all nine acceptance items of issue 1276 with the cheapest correct design (no new state, the level 1 ceiling reused) and fits the skill's own style. Piece 2's code matches its design item for item, except two parity paths that are weaker than the design (CR-05, CR-06); it grew past the design's size figures where requirements needed it, and its five unticked items are live admin work, not code defects (OI-1). The failure is at the seam between the pieces: the staging proof was written before `--frozen-head` existed and was never updated, so its only guard against a fix push keys on a level 1 state, while the level 3 run it starts applies, commits and pushes with no operator step (CR-01). The invented line figures did not bind either piece; the scope rules that came with them did, and they contributed to CR-02, CR-03 and CR-04.

Recommended changes, in this order (nothing is done in this run):

1. **CR-01:** in `docs/developer-guide/branch-protection.md:129` (and the design copy at identity design `:337`, and the proof command in issue 1268 item 9 when it is next edited), open the proof with `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800 ...` and remove the "proposes ... stop the run" sentence. Rewrite R3 (`:93`) so a repeat after a vendor fix closes the first proof pull request and opens a new one from a fresh head. Say that `--timeout` does not extend the 300 s silence window (`refs/augment-poll.md:119`), and record that the level 3 draft path of fix pull requests into staging goes untested (a second proof is the owner's choice). Add a test in `tests/docs/test_branch_protection_rulesets.py` that the proof command carries `--frozen-head`.
2. **CR-06:** in `gh_read` (`scripts/staging_parity.py:73-76`), treat a non-zero exit or a body that does not parse as a failed read only when the reported status is 2xx or missing; 4xx and 5xx keep their status; keep the `isinstance` test at `:542`; add a `(200, None)` regression case.
3. **CR-05:** make `ci-checks` compare the `Tests` job names of both heads for equality as sets, reword its PASS line to what is checked, and reject an empty reference (or pick the newest merged pull request whose `Tests` ran: the owner's call). Add cases for an extra `Tests` job and an empty reference.
4. **CR-08:** add missing-hook, old-stamp and missing-staging-floor cases to T5.
5. **CR-04:** append one frozen clause to the Wave 4 bullet (`SKILL.md:334`). The larger option, a before-Wave-0 step or a `## Frozen head` section, needs the order pin (`test_static_grep.py:919-922`) and the registry key (`tests/skills/test_worker_contract.py:3329`) changed.
6. **CR-03:** give Wave 6b one level in both the wave map (`SKILL.md:315`) and its bullet (`:338`), matching the reference model, and state what a level 1 run reports after a decline.
7. **CR-02 (the owner's call):** either keep the documented limit, or record `--frozen-head` by reusing `run_started`, fold it one way in `rebuild_state`, let either source freeze the run, read it before Wave 0, add `frozen_head` to the Output Contract, and then drop "Type it again with `--resume`" from `SKILL.md:242`, `commands/pr-submit.md:58` and `docs/user-guide/commands.md:635`.
8. **CR-07:** file the slice 2 issue from identity design `:180-184` (hole 5, the merge-gate text, the installed-text names, test T1) before `staging` is created, and link it from `branch-protection.md:71-80`.
9. **CR-09:** add a three-line test that the Python branch-name pattern equals the hook's `L2_RE_BR`; optionally one shared loader in `tests/identity/conftest.py`.
10. **Notes:** CR-10 correct design D19.2's CI sentence when that design is next edited, and add the `pr_conflicting` skip to the frozen bullet's CI sentence; CR-11 add "the local checkout may be rebased at level 0; the pull request head is not" to `SKILL.md:376` and `commands/pr-submit.md:127`; CR-12 name the agents' machine in R5 and R6, or pass `--hooks-dir`; CR-13 add "merge the base into the PR head" to `commands/pr-submit.md:127`; CR-14 reword the PS-1b reference in `SKILL.md:328`; CR-15 route the identity design's size words to issue 1379; CR-16 add "push the head branch" to the proof step.
11. **OI-1:** keep issue 1268 open, do not call staging ready, and run the runbook (with CR-01's fix) after the guards are installed on the agents' machines.

What was checked and found sound, so no finding: the parity script's read-only guard; its rule that an item that raises is never a pass (two paths that do not raise are weaker, CR-05 and CR-06); the 21 items against the design; the reader's error cases; the hook stamp bump and claim-check pin; the four plugin mirrors; the worker stance of pr-submit; the docs rows in both user guides; the absence of size assertions in the unit's tests; the consumers' own CI polling and their scripted pinned merges.

Not checked: the full repository suite and `make verify-sync` (not re-run here; CI results on the merged heads were read instead); the vendor dashboards of the review bots; whether gh exits non-zero when a stream breaks after a 2xx status line (the CR-06 fix does not depend on it); whether a bot reviews an already-open pull request after its vendor setting is enabled; and no live model run of a frozen pull request exists yet (issue 1276 leaves that to the rehearsal in issue 1267).

## 9. What the debate changed

Grade changes:

- **CR-01, the staging proof (V2):** V2 graded the runbook "follows", then called the point a Note, then Medium, and moved to Blocking in Round 2.6. Its supporting claims "the level 3 path is the faithful one" and that D19.4 (the release-testing design's list of where the freeze is used) covers the proof were dropped: promotions are frozen (`promote.sh:638`), and D19.3 defines a fix pull request by "its fixes may push to it" (`:542`), which the proof is not.
- **CR-10, the CI wait (V3):** QA-1 "Blocking: CI waiting is required behaviour" became a Note. Level 1 never waited after `proposed`, before or after the unit (`ci.py:79-87`, identical at `cdcf8f2f1^1`; parent `fsm.py:1052-1056`); V3 conceded in Round 2.
- **CR-10, the CI wait (V2):** F-02 "Medium" for the CI half became a Note, on the same evidence; V2 conceded in Round 1.
- **CR-11, the level 0 rebase (V3):** QA-2 "Blocking" became a Note, and its claims "A rebase can create replacement commits before opening the PR" and "suppress the rebase when frozen" were dropped: `gh pr create --head` never pushes, and issue 1276 and design `:540` say no rebase guard is needed. V3 withdrew in Round 1.
- **CR-05, the CI-name check (V3):** QA-3 "Blocking" became Medium: no input that can occur today changes the verdict when corrected.
- **CR-06, the unread body (V3):** QA-4 "Blocking" became Medium: the case that can occur gives a PASS that is right in substance, and the paths that decide from the body cannot occur today.
- **CR-12, the parity machine (V1):** M5 "Medium" became a Note: R8 places the GitHub CLI on the agents' machine and R0 checks it.
- **OI-1, the live staging work (V3):** QA-5 "Blocking: required deliverables are absent" became an open item, not graded: the steps are owner-run and need an admin login (identity design `:358-370`). V3 withdrew in Round 1.
- **Issue 1276 items 2 and 9 (V2, V3):** V2's "partly" for item 2 and V3's "partly verified" for item 9 became "delivered": the issue defines item 2 by its reference-model test, and item 9 is shown by CI (`gh pr checks 1311`).

Dropped claims:

- **The bare `returncode` fix (V1, V2):** reading `done.returncode` as written, so that any non-zero exit fails, would break every item that treats 404 as a normal answer (fault-finder INV-008); replaced by the status-aware rule in CR-06.
- **"A real 200 from `gh api --include` carries a body" (V1):** `gh_read` ignores the exit code, so `(200, None)` can happen; V1 withdrew in Round 2.
- **"A level-3 draft proof with a real pre-fix halt" (V3):** no such step exists at level 3 (`SKILL.md:335`); V3 withdrew in Round 2.
- **"Can never fire" (V1):** too strong a description of the runbook's stop sentence, since a model could break off; but no skill step tells it to. V1 conceded in Round 2.
- **The bare CR-01 fix (fault-finder):** "add `--frozen-head`, delete the stop sentence" alone breaks the repeat rule of runbook step R3 (INV-001); amended in CR-01.
- **A public core clamp helper called by Wave 0 (V1):** a helper named in prose is as optional as the prose; V1 withdrew in Round 2.
- **"Release scripts print `--resume <log> --frozen-head`" (V2):** neither script uses `--resume`; V2 withdrew in Round 1.
- **"House limit, not new" for the resume gap (V2):** a lost `--worktree` fails closed, a lost `--frozen-head` fails open; V2 conceded in Round 2.
- **The critique of the design's `refs/auggie-fallback.md:35` cite as "not a level rule" (V1):** the design never claimed it was; the row supports "post one review comment". V1 conceded in Round 1.
- **"The fallback flag cannot change because the string is pinned" (V2):** the pin checks presence only (`test_static_grep.py:278-279`); V2 conceded in Round 2.
- **The IronFlow research note as a cap (V3):** another repository, cited by no issue or design of the unit; V3 conceded.
- **"89 lines in 44 files" (V2):** not reproducible; the count today is 97 lines in 53 files (V2, Round 1).
- **`estimate/survey.py:67` `class Gh` is a read-only guard (V2):** it is a "Bounded-retry wrapper around a runner" (`survey.py:68`); V2 conceded.
- **`complexity_facts.py:217` and `worktree_cleanup.py:1571` `_gh` are plain runners (V1):** both refuse command forms (`:217-222`; `RefusedCommand`, `:1571-1576`); V1 conceded.
- **"`fsm.py` gained 45 lines" (V1) and "+45/-9" (V2):** `git diff --numstat` gives 39 added and 6 removed.
- **"Same pattern as every other pr-submit gate" (V2):** other Wave 0 and Wave 8 decisions call public helpers by name (`SKILL.md:323`, `:325`, `:340`).
- **"A pin on old wording blocked the one-clause edit" at `:334` and `:338` (V2):** only the plan gate line is pinned whole; Wave 4 is pinned by a substring and the Wave 6b label not at all.
- **The backstop covers "promotion, release, merge-back" (V2):** only the scripted promotion merge and the scripted release merge are pinned (fault-finder INV-011).

Process: Round 2.6 ran because the invariant gate (the probe's rule that the debate cannot close while a HIGH-severity item is unaddressed) blocked on INV-001 and INV-008, and it was limited to the flagged items; after it, no HIGH item was unaddressed.
```

### .dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md:1-319

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-review-20261215-055612
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Repair every finding of the conformance review of --frozen-head and the branch-names and staging set-up (issue 1388)

Source: ./source.md
Goal: Every finding of the review (the Blocking CR-01, the Medium CR-02 to CR-09, the Notes CR-10 to CR-16 and the open item OI-1) ends with a repaired text, script or test whose check failed before the change, or with a recorded owner gate or evidence of no change; the staging proof run can no longer push a fix to its own head; and staging is not called ready.

## Constraints

- Add or keep no size, line-count or file-count limit anywhere: no test, constant or sentence that caps a skill, command, reference, plan or diff. Issue 1379 and pull request 1381 remove the existing caps; do not touch those assertions and do not re-add them. Judge the pr-submit skill against the practice of the eight top skills (issue, brainstorm, workflow, implement, pr-submit, post-release, troubleshoot, reflect) and the developer guide checklist, not against figures.
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and confirm with `make verify-sync`. Stage no path of the project's `.claude` mirror except `.claude/settings.json`. Do not edit `CLAUDE.md` (guard tests tied to issue 769 refuse it); any patch it needs goes under `./artifacts/` and is listed in the pull request body as waiting for the issue 769 owner.
- Use `uv run` for every Python and test command. Use no `rm` command: scratch folders come from `mktemp -d` and stay; a test may remove its own temporary files with Python code inside `tmp_path`.
- Shared files (`tests/skills/test_worker_contract.py`, `src/superclaude/core/HOW-WE-WORK.md`, `CHANGELOG.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`) are edited by other workers at the same time: keep every addition on a conflict and merge `origin/integration` before each push.
- Phases 1, 2 and 5 touch the runbook, the parity script, their tests and the disposition records. Phases 3 and 4 touch the pr-submit skill, command, references, user guides and `tests/pr_submit`. The two groups share no file, so they may go out as separate pull requests, each cut from `origin/integration` and never stacked on another pull request's branch, each opened through `/sc:pr-submit --monitor 3`. Nothing is merged.
- Create nothing on GitHub for OI-1: the staging branch, its ruleset, the hook install, the vendor bot settings and the parity run are owner-run admin work and stay OWNER-GATED. Issue 1268 stays open and no text says staging is ready.
- Owner choices taken without asking (recorded under "Answered by the builder" in `.dev/issues/1388/progress.md` with what flipping each would change): CR-02 records the freeze by reusing the existing `run_started` event; CR-03 gives the fallback review the level `L1+` and a frozen run passes `--no-remediation-offer`; CR-04 appends one clause to the Wave 4 bullet and leaves the plan gate line and its registry key alone; CR-05 rejects an empty reference instead of picking another merged pull request; CR-09 adds the pattern test and leaves the three loaders as they are.
- Each task that adds a test first saves the failing run of that test, taken before the fix, as `./artifacts/t<N>-fail-first.log` (N is the task number); the fix task saves the passing run beside it. The final whole-plan checks belong to the executor: the full repository suite, lint (`make lint`), format check, `make verify-sync`, with the actual command output saved under `./artifacts/`.

## Phase 1: The staging proof cannot push a fix

## Task 1: Add the failing runbook tests for the proof step, steps R3, R5 and R6

Covers review findings CR-01, CR-12 and CR-16 (see ./source.md section 7, rows CR-01, CR-12, CR-16, and section 8 item 1).

In `tests/docs/test_branch_protection_rulesets.py` (it already reads the runbook as `_GUIDE`, `docs/developer-guide/branch-protection.md`) add tests that read the proof section, which runs from the heading `### The proof: a throwaway pull request into the staging branch` to the heading `## Other IronbellyOrg repos`, and the step table rows that start with `| R3 |`, `| R5 |` and `| R6 |`. The tests pin these exact phrases, which Task 2 and Task 3 then write into the runbook:

- the proof command contains `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800`
- the proof section does not contain `proposes a fix`
- the proof section contains `does not lengthen the 300 second silence window`
- the proof section contains `level 3 draft path`
- the proof section contains `push the head branch`
- the R3 row contains `new proof pull request` and `fresh head`, and does not contain `run R6 again`
- the R5 row and the R6 row each contain `on the machine that runs the agents`

Run the new tests against the unmodified runbook, keep the output of that run as `./artifacts/t1-fail-first.log`, and confirm every new test fails for the stated reason.

Acceptance criteria:
- The new tests exist in `tests/docs/test_branch_protection_rulesets.py` and every one fails on the unmodified `docs/developer-guide/branch-protection.md`, with the failing output saved at `./artifacts/t1-fail-first.log`.
- The existing tests of that file (`test_guide_has_apply_and_check_commands`, `test_guide_has_other_repos_section`, `test_branch_rulesets`) are not edited and still pass, because they read the same guide text.
- The tests use only text from the runbook and no network, and contain no line, word or file-count assertion.

## Task 2: Rewrite the proof command and step R3 so the proof head cannot change

Depends on: Task 1

Covers review findings CR-01 and CR-16 (see ./source.md section 7 rows CR-01 and CR-16; section 8 item 1).

In `docs/developer-guide/branch-protection.md` change the proof paragraph that starts `Open and watch it with` (under the heading `### The proof: a throwaway pull request into the staging branch`) and the R3 row of the step table:

- The command becomes `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800 --head proof/staging-setup-<yyyymmdd> --base <the staging value> --title "proof: staging setup, do not merge" --body "<text>"`. `--monitor 3` stays typed (the release-testing design names it for a frozen run).
- Delete the final sentence `If `--monitor 3` proposes a fix for a comment line, stop the run and record why.` and say in its place why the flag is there: at level 3 the skill applies, commits and pushes a fix with no operator step, and `--frozen-head` caps the run at level 1 and never changes the head.
- State that `--timeout` (default 600 seconds, raised here to 1800 to match the release script's frozen command in `src/superclaude/skills/sc-release-protocol/scripts/release.sh`) does not lengthen the 300 second silence window after which a quiet review bot counts as absent (`src/superclaude/skills/sc-pr-submit-protocol/refs/augment-poll.md`, the silence window bullet), using the words `does not lengthen the 300 second silence window`.
- Add one sentence for the cost: a frozen proof does not exercise the level 3 draft path (at level 3 the skill opens the pull request as a draft and holds it, as the Required Input row for `--merge-guard` in `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` says), which is the path fix pull requests into the staging branch take; a second proof that tests it is the owner's choice. Use the words `level 3 draft path`.
- Add the instruction to push the head branch before the command runs, with the words `push the head branch`: `gh pr create --head` pushes nothing and the skill expects a published branch (CR-16).
- Rewrite the R3 row: after fixing a vendor setting, close the first proof pull request without merging, cut a fresh head from the staging tip and open a new proof pull request, because a frozen run cannot ask a bot to review again; the same pull request is never re-run. Use the words `new proof pull request` and `fresh head`. A hand-posted `augment review` comment on the old pull request counts only if the owner records in the tracking issue that it does not prove review on open.

Acceptance criteria:
- Every test added in Task 1 for the proof section and the R3 row passes, with the passing run saved at `./artifacts/t2-pass.log`.
- The proof paragraph still holds the exact heading line `## Generator-Constraint Considered` instruction, the trivial-commit instruction for `src/superclaude/cli/swarm/merge.py` and `src/superclaude/cli/pipeline/gates.py`, and the statements that the pull request cannot merge and the agent never merges.
- The evidence table rows P1 to P8 and the clean-up paragraph are unchanged; the other tests of `tests/docs/test_branch_protection_rulesets.py` that read the guide still pass.

## Task 3: Name the machine that runs the agents in steps R5 and R6

Depends on: Task 2

Covers review finding CR-12 (see ./source.md section 7 row CR-12).

In `docs/developer-guide/branch-protection.md` edit the R5 row and the R6 row of the step table so each parity run is run `on the machine that runs the agents`, and add one sentence to the paragraph that starts `**The parity script.**` saying that the `installed-hooks` item reads the hooks of the machine that runs the script (default folder `~/.claude/hooks`, another folder through `--hooks-dir`, an option defined in `scripts/staging_parity.py`).

Acceptance criteria:
- The R5 and R6 tests of Task 1 pass.
- The script paragraph names `--hooks-dir` and `~/.claude/hooks`, and both appear in `scripts/staging_parity.py` (checked with a search before the sentence is written).
- Steps R4 and R8 (the admin sign-in and sign-back) are unchanged.

## Phase 2: The parity script compares what it claims to compare

## Task 4: Make the real GitHub reader treat a cut or failed answer as no answer

Covers review finding CR-06 (see ./source.md section 7 row CR-06; section 8 item 2).

Add the tests first in `tests/identity/test_staging_parity.py`. They call the real `gh_read` from `scripts/staging_parity.py` (the `parity` fixture of `tests/identity/conftest.py` loads the module) with `subprocess.run` replaced by a fake that returns a `CompletedProcess` with a chosen `returncode` and `stdout`, covering: a 200 status line with a body cut off and exit code 1 (expected `(0, None)`); a 200 status line with an unparsable body and exit code 0 (expected `(0, None)`); a 404 with a JSON message body and exit code 1 (expected `(404, {...})`, because items such as `branch_exists`, the protection reads and `codeowners` treat a 404 as an ordinary answer); a 500 with an unparsable body (status stays 500); empty output with exit code 1 (status 0); and a healthy 200 with a JSON body (expected `(200, body)`). Also add a case through `run_parity` with the override `{"orgs/IronbellyOrg/actions/secrets": (200, None)}` expecting the `secrets-and-environments` item is not `PASS`. Run them first and save the failing output as `./artifacts/t4-fail-first.log`.

Then in `scripts/staging_parity.py` change `gh_read` so that a non-zero exit code, or a body that does not parse, is a failed read (status 0, body None) only when the reported status is a 2xx or is missing; a 4xx or 5xx keeps its status and body. Change `secrets_and_environments` at the organization secrets read (`status, _ = gh_read(f"orgs/{ORG}/actions/secrets")`) to keep the body and to treat a 200 whose body is not a dict as unreadable (`_bad`), so a cut 200 can no longer pass. Do not copy `gh_graphql`'s `200 if returncode == 0 else 0` rule (it is a separate reader and is not changed).

Acceptance criteria:
- All new cases pass after the change and failed before it, with both runs saved under `./artifacts/`.
- The 23 callers of `gh_read` in `scripts/staging_parity.py` (`_effective`, `_check_names`, `ci_checks`, `classic_protection`, `_workflow_names`, `ruleset_file`, `secrets_and_environments`, `required_checks`, `codeowners`, `branch_exists`, `coder_monitor`, `default_branch`, `_rulesets`, `repo_wide_settings`, `hooks_and_keys`, `workflows`, `_listing`, `ruleset_bypass`, `actions_settings`, `_is_admin`, `dependency_bots`, `review_bots`, `installed_apps`) keep working: every test in `tests/identity/test_staging_parity.py` that passed before still passes, and `test_the_real_gh_read_refuses_a_call_that_carries_a_method` still passes.
- The script still never lets an item that raises, or an unreadable answer, count as `PASS`, and `PARITY_OK items=21` is still printed only when all 21 items pass.

## Task 5: Make the ci-checks item compare the job names of the Tests workflow for equality

Depends on: Task 4

Covers review finding CR-05 (see ./source.md section 7 row CR-05; section 8 item 3).

In `scripts/staging_parity.py` the `ci_checks` item (with its helper `_check_names`) checks only that the reference names are present (`lacking = sorted(want - got)`) and prints "the same names" even when the proof head has more. Proof evidence P2 in `docs/developer-guide/branch-protection.md` asks for the same names of the workflow `Tests` (defined in `.github/workflows/test.yml`, `name: Tests`).

Add the failing tests first in `tests/identity/test_staging_parity.py` and extend the shared fake in `tests/identity/conftest.py` (`fake_world`): the answer for `actions/runs?head_sha=<sha>` gives each workflow run an `id`, and a new answer for `actions/runs/<id>/jobs` lists the job names of that run. The new cases: an extra job name on the proof head only (expected `FAIL`, naming the extra name); a job name missing from the proof head (expected `FAIL`, naming it); an empty reference set on the latest merged pull request (expected `FAIL`, saying the reference has no `Tests` jobs); an empty set on the proof head (expected `FAIL`); equal sets (expected `PASS`, and the PASS text says how many job names of the `Tests` workflow were equal on both heads and that every workflow ran); unreadable job answers (expected a failure through `_bad`, never `PASS`). Save the failing run as `./artifacts/t5-fail-first.log`.

Then change `ci_checks`: read the runs of each head, keep the runs named `Tests`, read their jobs and compare the two sets of names for equality (union over the runs of that head); keep the existing selection of the latest merged pull request by `merged_at`, the cut-from cut-off and the check that every workflow has a run; replace the PASS text with what is compared. The existing cases that override `check-runs` (`test_the_latest_merge_is_chosen_by_merge_time_not_by_list_order`, `test_a_check_added_to_development_after_the_cut_does_not_fail_a_cut_from_run`) keep their intent and have their overrides moved to the new job answers. If no other caller of `_check_names` remains, remove it.

Update the evidence row P2 of the runbook (`docs/developer-guide/branch-protection.md`) to say the script compares the job names of the `Tests` workflow for equality, and add one pin for that sentence in `tests/docs/test_branch_protection_rulesets.py`.

Acceptance criteria:
- Every new case fails before the change and passes after it; both runs are saved under `./artifacts/`.
- The two moved cases above and `test_every_item_passes_in_a_healthy_world` pass, and the healthy fake world still ends `PARITY_OK items=21`.
- An extra `Tests` job on the proof head and an empty reference are no longer a `PASS`.
- The P2 row of the runbook and the PASS text of the script say the same thing, and the other 20 items are unchanged.

## Task 6: Add the stale and missing installed-hook cases to the parity tests

Depends on: Task 5

Covers review finding CR-08 (see ./source.md section 7 row CR-08; section 8 item 4).

The `hooks_dir` fixture in `tests/identity/conftest.py` always copies the current source hooks, so `installed_hooks` in `scripts/staging_parity.py` is never tested on a bad folder. In `tests/identity/test_staging_parity.py` add cases that change the `hooks_dir` folder before calling `run_parity(*_FULL)`: a hook file removed (Python `Path.unlink` on the copy inside the temporary folder) expecting `installed-hooks` `FAIL` and the message naming that file; a version stamp lowered to an older number (the stamp line matches `# launch-level-guard-version: <n>` or `# launch-level-pre-push-version: <n>`, see `_STAMP`) expecting `FAIL` with both stamps in the message; and a line tagged `identity-floor` with the staging branch name removed expecting `FAIL` with `an identity-floor line lacks staging`. The healthy case stays as it is.

Acceptance criteria:
- The three new cases pass against the current script (they test the existing behaviour) and each one fails when the matching check in `installed_hooks` is temporarily weakened; the weakened-run output is saved as `./artifacts/t6-mutation.log` and the script itself is left unchanged.
- `tests/identity/conftest.py` fixtures other than test-local edits are unchanged, and every other test in the file still passes.

## Task 7: Pin the branch-name pattern to the pre-push hook's copy

Depends on: Task 6

Covers review finding CR-09 (see ./source.md section 7 row CR-09; section 8 item 9).

In `tests/identity/test_roles_file.py` add a test that the pattern `BRANCH_NAME.pattern` of `src/superclaude/cli/branch_roles.py` equals the value of `L2_RE_BR` in `src/superclaude/hooks/scripts/launch-level-pre-push.sh` and in its plugin copy `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`. Read the value through one small helper in the test file that takes the hook text, so a second test can hand it a copy whose pattern is changed and assert the comparison then fails (this shows the pin can fail). Do not merge the three loaders of `apply_org_rulesets` (`scripts/staging_parity.py`, `tests/identity/test_github_files_and_floors.py`, `tests/org_rulesets/conftest.py`): the review calls that optional and the recorded choice is to leave them.

Acceptance criteria:
- Both new tests pass, the real files agree today, and the changed-copy test proves the comparison fails when the patterns differ.
- No file outside `tests/identity/test_roles_file.py` changes in this task.

## Phase 3: The frozen-run text of the pr-submit skill agrees with itself

## Task 8: Add the failing wording pins for the skill and the command

Covers review findings CR-03, CR-04, CR-10, CR-11, CR-13 and CR-14 (see ./source.md section 7 rows CR-03, CR-04, CR-10, CR-11, CR-13, CR-14).

In `tests/pr_submit/test_static_grep.py` (it reads `SKILL.md` of `src/superclaude/skills/sc-pr-submit-protocol/` through `SKILL_DIR`; find how it reads the command file `src/superclaude/commands/pr-submit.md` and use the same way) add tests that pin these exact phrases, which Task 9 and Task 10 write:

- the wave map line for Wave 6b says `Wave 6b: (L1+) decline`, and the Wave 6b bullet starts `- **Wave 6b (L1+ decline fallback`; neither `(L3) decline` nor `L2+ decline fallback` remains
- the Wave 6b bullet contains `At L1 the fallback review's verified findings are only proposed` and `a frozen run passes `--no-remediation-offer` instead of `--remediation-offer``
- `refs/auggie-fallback.md` contains `a frozen run passes `--no-remediation-offer`` as well as the byte-exact `--depth quick --remediation-offer`
- the Wave 4 bullet (it starts `- **Wave 4:**`) contains `With `--frozen-head` the Wave 0 frozen head bullet's report replaces this offer`, and still contains the existing substring that the current test at about line 728 pins
- the Wave 0 frozen head bullet contains `pr_conflicting` and does not contain `item PS-1b of the design`
- the Will Not line that starts `- With `--frozen-head`, at any `--monitor` value` contains `the local checkout may be rebased at level 0; the pull request head is not`
- the command's Will Not line for `--frozen-head` contains `merge the base into the PR head` and the same rebase sentence

Run them against the unmodified files and save the failing output as `./artifacts/t8-fail-first.log`.

Acceptance criteria:
- Every new pin fails on the unmodified skill and command, for the stated reason, with the output saved.
- The existing pins in the same file (the frozen bullet test at about lines 900 to 927, the Wave 4 substring test at about lines 728 to 733, and the auggie-review presence check at about lines 275 to 279) are not edited in this task.
- No new test asserts a line count, word count or file count.

## Task 9: Make the frozen-run text of the skill consistent

Depends on: Task 8

Covers review findings CR-03, CR-04, CR-10 (skill half), CR-11 and CR-14 (see ./source.md section 7 rows CR-03, CR-04, CR-10, CR-11, CR-14; section 8 items 5, 6 and 10).

Edit only `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` and, for the fallback invocation, `src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md`:

- The wave map line `Wave 6b: (L3) decline → auggie fallback` becomes `Wave 6b: (L1+) decline → auggie fallback`; the bullet heading `Wave 6b (L2+ decline fallback, FR-9/FR-10)` becomes `Wave 6b (L1+ decline fallback, FR-9/FR-10)`. The reference model already runs the fallback at any armed level (`_run_fallback` in `src/superclaude/pr_submit/fsm.py`, entered from `run_skill` on `declined`), and at level 1 it ends in the proposed state with `applied_edits` 0.
- In the Wave 6b bullet say what a level 1 run reports after a decline, with the words `At L1 the fallback review's verified findings are only proposed`, and say `a frozen run passes `--no-remediation-offer` instead of `--remediation-offer``. Before writing it, confirm in `src/superclaude/commands/auggie-review.md` that both `--remediation-offer` and `--no-remediation-offer` are declared options; if `--no-remediation-offer` is not, write the sentence without the new flag and record why in `.dev/issues/1388/progress.md`. Keep the existing `--depth quick --remediation-offer` text present, because the pin at about lines 275 to 279 of `tests/pr_submit/test_static_grep.py` checks it.
- Append one clause to the Wave 4 bullet: `With `--frozen-head` the Wave 0 frozen head bullet's report replaces this offer.` Leave the substring the Wave 4 test pins unchanged. Leave the Wave 0 plan gate bullet (it is a whole-line key in `tests/skills/test_worker_contract.py`) unchanged and rely on the frozen bullet's skip, as the review recommends.
- In the Wave 0 frozen head bullet: add that a conflicting pull request skips the CI wait with `pr_conflicting` (the CI sentence names the arming outcomes and now also this skip, matching `src/superclaude/pr_submit/ci.py` `should_arm_ci_wait` and the Wave 8a bullet), replace the words `(item PS-1b of the design, separable)` with a plain reason that the commits of a promotion were gated when they entered the development branch, and make the Wave 6b sentence agree with the Wave 6b bullet (level `L1+`, one review comment, `--no-remediation-offer`).
- In `refs/auggie-fallback.md` (section 2, the invocation block and its flag table) add that a frozen run passes `--no-remediation-offer` in place of `--remediation-offer`. Keep the byte-exact string `--depth quick --remediation-offer` present in the ref and in `SKILL.md`: `tests/pr_submit/test_static_grep.py` (about lines 272 to 290) checks both, and checks that each flag the ref uses is a declared option of `src/superclaude/commands/auggie-review.md` (the table there declares `--remediation-offer` and `--no-remediation-offer`).
- In the Will Not line `- With `--frozen-head`, at any `--monitor` value: ...` and in the Error Handling row `Behind base branch (create path at L1+, or `--pr`)` add that at level 0 the local checkout may be rebased and the pull request head is not (`gh pr create --head` pushes nothing); use the words `the local checkout may be rebased at level 0; the pull request head is not`.

Acceptance criteria:
- Every pin added in Task 8 for the skill passes; the passing run is saved as `./artifacts/t9-pass.log`.
- The whole `tests/pr_submit` folder and `tests/skills/test_worker_contract.py` pass, and `git diff` shows the plan gate bullet line unchanged.
- No sentence of `SKILL.md` says Wave 6b is `L3` or `L2+`, and the three places that name the Wave 6b level (wave map, bullet, frozen bullet) agree.
- Dependents kept working: the user-guide pins in `tests/pr_submit/test_merge_guard_protocol.py` (the test `test_the_user_guides_document_the_frozen_head_flag`) still pass.

## Task 10: Add the missing words to the command's Will Not line

Depends on: Task 9

Covers review findings CR-11 and CR-13 (see ./source.md section 7 rows CR-11 and CR-13).

In `src/superclaude/commands/pr-submit.md` edit the Will Not line for `--frozen-head` (the line that lists edit, commit, push, reply, resolve, re-trigger and draft changes) to add `merge the base into the PR head`, and add the sentence `the local checkout may be rebased at level 0; the pull request head is not`.

Acceptance criteria:
- The command pins of Task 8 pass and the command still passes every other test in `tests/pr_submit` that reads it.
- The command holds no protocol logic added by this task (the thin-command rule of the developer guide): it carries two clauses, not a rule.

## Phase 4: A resumed run keeps the freeze

## Task 11: Fold the freeze out of the run log, one way

Covers review finding CR-02 (see ./source.md section 7 row CR-02; section 8 item 7; the choice to record the freeze is listed under Constraints).

In `src/superclaude/pr_submit/run_log.py` make `RunLog.rebuild_state` return a new key `frozen_head` (default `False`) that becomes `True` when any event of type `run_started` carries `frozen_head: true`, and never goes back to `False` (the same one-way pattern as the `effective_max_rounds` clamp fold, the `MAX_ROUNDS_CLAMPED` branch). Add the key to the key list in the method's docstring. Add no event type: `len(EventType)` stays 45 (the pin is in `tests/pr_submit/test_codex_reviews.py`), and `run_started` already exists as `EventType.RUN_STARTED` in `src/superclaude/pr_submit/models.py`. Check that `RunLog.append` writes and `read_events` returns the extra field.

In `tests/pr_submit/test_run_log.py` add tests first: a log with no `run_started` gives `frozen_head` `False`; a `run_started` with `frozen_head: true` gives `True`; a later `run_started` without the field after one with it keeps `True`; a log written by `append` with the field reads back the same; and every key that existed before is rebuilt exactly as before. Save the failing run as `./artifacts/t11-fail-first.log`.

Acceptance criteria:
- The new tests fail before and pass after, with both runs saved under `./artifacts/`.
- The 50 callers of `rebuild_state` keep working: all of `tests/pr_submit/test_run_log.py`, `test_crash_recovery.py`, `test_idempotency.py`, `test_conflict_e2e.py`, `test_codex_reviews.py`, `test_merge_guard_scenarios.py` and `test_edge_cases.py` pass, and the callers in `src/superclaude/pr_submit/recovery.py` (`resume` and `resolve_crash_window_plan`) are unchanged.

## Task 12: Make the reference model of a resumed run read the recorded freeze

Depends on: Task 11

Covers review finding CR-02 (see ./source.md section 7 row CR-02; section 8 item 7).

In `src/superclaude/pr_submit/fsm.py` make the reference model's run take `frozen_head` from either the typed flag (`SkillArgs.frozen_head`, set by `parse_args`) or the recorded freeze (`rebuild_state()["frozen_head"]`) when the run is resumed (`RunConfig.resume`, and `RunConfig.frozen_head` that `_effective_ordinal` and `_proposal` read). Find how an existing test drives a resumed run (for example the `_resume` helper in `tests/pr_submit/test_crash_recovery.py`) and use it. Do not add a public clamp helper for the skill to call: the skill text (Task 13) reads the rebuilt state itself.

In `tests/pr_submit/test_autonomy_gates.py` (next to `test_frozen_head_requested_at_l3_never_edits_pushes_or_replies`) add tests first: a resumed run whose log records the freeze, typed with the default `--monitor 3` and no `--frozen-head`, ends in the proposed state with the frozen report and zero edits, pushes, replies, resolves, re-triggers and draft calls; a resumed run whose log does not record a freeze behaves exactly as before (level 3 path); a typed flag still freezes a log that records nothing. Save the failing run as `./artifacts/t12-fail-first.log`.

Acceptance criteria:
- The new tests fail before the change and pass after it, with both runs saved under `./artifacts/`.
- `_effective_ordinal`'s dependents (`_run_fallback` and `run_skill` in `src/superclaude/pr_submit/fsm.py`) behave as before for a run that is not frozen: all of `tests/pr_submit/test_autonomy_gates.py`, `test_skill_parse.py` and `test_merge_guard.py` pass.
- The result of the reference model is not described anywhere in the plan's output as proof of a live model run.

## Task 13: Say in the skill, the command, the references and the guides that the freeze is recorded

Depends on: Task 10, Task 12

Covers review finding CR-02 (see ./source.md section 7 row CR-02; section 8 item 7).

Write the pins first. In `tests/pr_submit/test_static_grep.py` and `tests/pr_submit/test_merge_guard_protocol.py` (the existing test `test_the_user_guides_document_the_frozen_head_flag` pins phrases of both user guides; update the pins that name the removed `again with --resume` wording and keep the others) add checks that: the Required Input row for `--frozen-head` in `SKILL.md` no longer contains `Type it again with `--resume`: nothing in the run log records it` and says the freeze is recorded in the run log by the `run_started` event field `frozen_head`; the Wave 0 frozen head bullet no longer ends with `Type `--frozen-head` again with `--resume`.`; the Output Contract table has a `frozen_head` row; the same removal holds in `src/superclaude/commands/pr-submit.md`, `docs/user-guide/commands.md` and `docs/user-guide/flags.md`. Save the failing run as `./artifacts/t13-fail-first.log`.

Then edit:
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`: in the Wave 0 frozen head bullet add the recording step (when the run log is opened, append `run_started` with `frozen_head: true` as its first event; a frozen run at `--monitor 0` opens no log and has nothing to resume) and the resume rule (on `--resume`, read `rebuild_state()["frozen_head"]` from the log before Wave 0 and treat the run as frozen when it or the typed flag says so); reword the Required Input row for `--frozen-head`; add the Output Contract row `frozen_head` (bool, whether the run was frozen) and update the paragraph that starts `A `--frozen-head` run reports`.
- `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` (the paragraph that starts `**Frozen head (`--frozen-head`, issue 1276).**`): say the freeze adds no state or event type and rides on the `run_started` field read by `rebuild_state`; keep it free of shell tokens (the test `test_tn50` stays green).
- `src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md` (the event list near `run_started`): one sentence that `run_started` may carry `frozen_head: true`.
- `src/superclaude/commands/pr-submit.md` (the Options row for `--resume` and the Activation line for `--frozen-head`), `docs/user-guide/commands.md` (the `--frozen-head` row) and `docs/user-guide/flags.md` (the `--frozen-head` row): remove the instruction to type the flag again with `--resume`; keep the one for `--worktree`, which still has no record.

Acceptance criteria:
- The new pins fail before and pass after; both runs are saved under `./artifacts/`.
- `make sync-dev` and `make verify-sync` pass, and `git status` shows no staged `.claude` path other than `.claude/settings.json`.
- The whole `tests/pr_submit` folder, `tests/skills/test_worker_contract.py` and the guide tests that read `docs/user-guide/commands.md` and `docs/user-guide/flags.md` pass.
- No sentence of the five edited files still tells a person to retype `--frozen-head` for a resume, and the `--worktree` sentences are unchanged.
- The `flags.md` row for `--frozen-head` keeps the token `--resume` (it now says the freeze survives `--resume`), because `test_the_user_guides_document_the_frozen_head_flag` in `tests/pr_submit/test_merge_guard_protocol.py` (about lines 1065 to 1095) requires `--resume`, `--monitor 3` and `no value` in that row; the line there that pins `type `--frozen-head` again with `--resume`` in `docs/user-guide/commands.md` is replaced by a pin of the new sentence.

## Phase 5: Findings that live elsewhere get a recorded, linked disposition

## Task 14: File the slice 2 issue and link it from the rename section of the runbook

Depends on: Task 3

Covers review finding CR-07 (see ./source.md section 7 row CR-07; section 8 item 8).

Read slice 2 of the identity design with `git show origin/clayphi/release-identity-file:.dev/designs/20261210-identity-file/design.md` (the slice 2 text near its lines 160 to 195; the design file is not in this checkout). Write its description under `./artifacts/slice2-issue-description.md`: take the typed branch names out of installed text, hole 5 (`_DEFAULT_BASE_BRANCH = "integration"` in `src/superclaude/cli/reflect/config.py`), the review-rule sentence in `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md` that still says `into `integration` or `master``, and test T1 `tests/identity/test_no_typed_names.py`. File it with `/sc:issue --create @./artifacts/slice2-issue-description.md --mode feature --type cli --depth standard` on `IronbellyOrg/IronClaude` (the finding's fix is the missing issue itself, so this is the one issue created besides issue 1388), and record its number and URL in `./artifacts/slice2-issue.md`.

In `docs/developer-guide/branch-protection.md`, section `## Rename a branch role`, add one sentence that typed branch names still in installed text are tracked in that issue, and add a pin in `tests/docs/test_branch_protection_rulesets.py` that the rename section names an issue number (written first, failing first, output at `./artifacts/t14-fail-first.log`).

Acceptance criteria:
- The issue exists on `IronbellyOrg/IronClaude` (its URL is read back with `gh issue view <N> --repo IronbellyOrg/IronClaude`), names the four parts above and does not repeat the review's full text.
- The runbook sentence and the pin pass and the other tests of the file still pass.
- No file of the slice 2 work (`reflect/config.py`, `merge-gate.md`, `test_no_typed_names.py`) is changed by this plan.

## Task 15: Route the identity design's size words to issue 1379

Covers review finding CR-15 (see ./source.md section 7 row CR-15 and section 6 table group A).

The identity design (`git show origin/clayphi/release-identity-file:.dev/designs/20261210-identity-file/design.md`) still carries size words near its lines 19, 34, 38, 210, 212 and 323 ("about 12", "about 160", "about 50", "Nothing here comes near that ceiling"). Read issue 1379 with `gh issue view 1379 --repo IronbellyOrg/IronClaude` (it must be open). Post one comment on it with `gh issue comment 1379 --repo IronbellyOrg/IronClaude --body-file <file>`, the file made under a `mktemp -d` folder, quoting those lines and asking the owner whether the identity design text is covered by that issue. Save the comment text and its URL as `./artifacts/cr15-comment.md`.

Acceptance criteria:
- The comment exists on issue 1379 (URL read back with `gh api repos/IronbellyOrg/IronClaude/issues/1379/comments`), names the six places and quotes only design text, no personal data.
- No design file is edited by this task (the design lives on another branch, so the correction is the issue owner's decision).

## Task 16: Hand the design-side patches and the owner steps to the people who own them

Depends on: Task 15

Covers review findings CR-01 (design copy), CR-10 (design half), CR-02 (the reversal note) and the open item OI-1 (see ./source.md section 7 rows CR-01, CR-02, CR-10, OI-1; section 8 items 1, 7, 10, 11).

Write `./artifacts/owner-handoff.md` with these parts, each quoting the exact old text and the exact new text:
- Identity design, the proof line near its line 337 and the sentence near its line 352 (`if it would push one`): the new proof command with `--frozen-head --timeout 1800` and the restored clause. Also the proof command in the body of issue 1268, item 9.
- Release-testing design (`git show origin/clayphi/release-testing-skill:.dev/designs/20261210-release-testing/design.md`), decision D19.2 near its line 540: the sentence that says level 1 `waits for CI` gains the arming condition (the wait is armed only after a clean review, report-only, max rounds or no response, and a conflicting pull request skips it with `pr_conflicting`).
- Issue 1276: the line `No new state or rebase guard is needed` is reversed for the freeze by the choice to record it through `run_started` (CR-02); say what flipping that choice back to the documented limit would change (the text in five files and the tests of Tasks 11 to 13).
- OI-1, in plain English, one line each: the hook install on the agents' machines, creating the staging branch (a person in their own shell), applying its ruleset (admin), the parity run to `PARITY_OK items=21` (admin), the proof pull request and the vendor settings (app owner); who does each and why code cannot.

Acceptance criteria:
- The file has all four parts, each patch part quotes real old text (checked against the output of the `git show` commands above) and the new text, and no absolute path appears in it.
- Nothing is created on GitHub or in a design branch by this task.

## Phase 6: Comparison with the top skills and the ledger

## Task 17: Compare the repaired pr-submit skill with the eight top skills

Depends on: Task 13, Task 16

Covers the review's guideline-fit conclusion (see ./source.md section 2, the pr-submit part table, and section 3) and the criterion that no size or file-count limit is added.

Read `SKILL.md` of each of `sc-issue-protocol`, `sc-brainstorm-protocol`, `sc-workflow-protocol`, `sc-implement-protocol`, `sc-pr-submit-protocol`, `sc-post-release-protocol`, `sc-troubleshoot-protocol` and `sc-reflect-protocol` under `src/superclaude/skills/`, and the checklist of `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`. Write `./artifacts/top-skills-comparison.md`: for the pr-submit skill after this plan, one row per practice (explicit load points, stop and resume behaviour, the result record and its fields, error rows per scenario, a place that owns a cross-cutting option, proof on a real install) saying where the top skills do it, where pr-submit does it with the file and line, and any gap that remains (for example that no live model run of a frozen pull request exists yet, which issue 1276 leaves to the rehearsal in issue 1267).

Acceptance criteria:
- The comparison names a real file and line for every claim, and contains no line-count, word-count or file-count figure used as a standard.
- A remaining gap is stated plainly as a gap with its owner, not described as fixed.

## Task 18: Write the findings ledger and the answered points

Depends on: Task 17

Covers every finding (see ./source.md section 7 and section 8, and the owner brief that every finding gets a ledger line).

Write `.dev/issues/1388/findings-ledger.md` as a table with columns finding ID, grade, status, evidence, with exactly one row for each of CR-01 to CR-16 and OI-1 (17 rows). Status is `FIXED` (name the file and the test that fails without the fix, or the read with its line), `OWNER-GATED` (say exactly what a person or live system must do and why code cannot) or `NO-CHANGE` (only with evidence that the finding is wrong). Use these outcomes unless the work showed otherwise: CR-01 FIXED (Tasks 1 and 2, the design copy and issue 1268 body wording OWNER-GATED in the hand-off file); CR-02 FIXED (Tasks 11 to 13) with the reversal of the issue 1276 line stated; CR-03 and CR-04 FIXED (Tasks 8 and 9); CR-05 FIXED (Task 5); CR-06 FIXED (Task 4); CR-07 FIXED (Task 14: the issue and the link); CR-08 FIXED (Task 6); CR-09 FIXED for the pattern (Task 7) with the optional loader merge stated as not done; CR-10 FIXED for the skill half (Task 9) with the design half OWNER-GATED (Task 16); CR-11 FIXED (Tasks 9 and 10); CR-12 FIXED (Task 3); CR-13 FIXED (Task 10); CR-14 FIXED (Task 9); CR-15 FIXED as a linked disposition (Task 15, the comment URL); CR-16 FIXED (Task 2); OI-1 OWNER-GATED. End the file with the counts of FIXED, OWNER-GATED and NO-CHANGE.

Also fill the heading `Answered by the builder` of `.dev/issues/1388/progress.md` with every choice listed under Constraints plus the others made during the work (the choice to file the slice 2 issue, the reading of the `Tests` run for CR-05, whether `--no-remediation-offer` was available), each with what flipping it would change, and add one dated line per milestone.

Acceptance criteria:
- The ledger has exactly 17 rows, none blank, every FIXED row names a file and a test (or a read with its line) that exists in the diff, and every OWNER-GATED row names who and why.
- The three counts at the end equal the number of rows of each status and add up to 17.
- `progress.md` has the heading `Answered by the builder` with at least the five choices of the Constraints section.
```

## Coverage slice

| Requirement | Finding or change | Card ID | Status | Grounding |
|---|---|---|---|---|
| INF-018 | change-1 (CR-01) | T1-018 | covered | source.md:222; best task 2 (ratio 0.75); tasks naming the id: [] |
| INF-019 | change-2 (CR-06) | T1-019 | covered | source.md:223; best task 4 (ratio 0.8); tasks naming the id: [] |
| INF-020 | change-3 (CR-05) | T1-020 | covered | source.md:224; best task 5 (ratio 0.7241); tasks naming the id: [] |
| INF-021 | change-4 (CR-08) | T1-021 | covered | source.md:225; best task 6 (ratio 0.7778); tasks naming the id: [] |
| INF-022 | change-5 (CR-04) | T1-022 | covered | source.md:226; best task 9 (ratio 0.6552); tasks naming the id: [] |
| INF-023 | change-6 (CR-03) | T1-023 | covered | source.md:227; best task 9 (ratio 0.85); tasks naming the id: [] |
| INF-024 | change-7 (CR-02 (the owner's call)) | T1-024 | covered | source.md:228; best task 13 (ratio 0.7368); tasks naming the id: [] |
| INF-025 | change-8 (CR-07) | T1-025 | covered | source.md:229; best task 14 (ratio 0.75); tasks naming the id: [] |
| INF-026 | change-9 (CR-09) | T1-026 | covered | source.md:230; best task 7 (ratio 0.7368); tasks naming the id: [] |
| INF-027 | change-10 (Notes) | T1-027 | covered | source.md:231; best task 9 (ratio 0.6341); tasks naming the id: [] |
| INF-028 | change-11 (OI-1) | T1-028 | unmapped by containment | source.md:232; best task 16 (ratio 0.5882); tasks naming the id: [] |
| INF-002 | CR-02 | T1-002 | unmapped by containment | source.md:194; best task 12 (ratio 0.4706); tasks naming the id: [11, 12, 13, 16, 18] |
| INF-004 | CR-04 | T1-004 | unmapped by containment | source.md:196; best task 9 (ratio 0.5789); tasks naming the id: [8, 9, 18] |
| INF-009 | CR-09 | T1-009 | unmapped by containment | source.md:201; best task 18 (ratio 0.4286); tasks naming the id: [7, 18] |
| INF-010 | CR-10 | T1-010 | unmapped by containment | source.md:202; best task 16 (ratio 0.5714); tasks naming the id: [8, 9, 16, 18] |
| INF-014 | CR-14 | T1-014 | unmapped by containment | source.md:206; best task 9 (ratio 0.5882); tasks naming the id: [8, 9, 18] |
