# Component design spec: Wave 4R routing, one Medium pass and one final review (issue 1319)

Grounding: index_state: fresh (checked_at 2026-12-13T05:52:19Z, worktree_root `/home/coder/workspaces/worktrees/IronClaude/issue-1319`, projectPath the same). Codegraph tools used: `codegraph_status`, `codegraph_node {symbolsOnly:true}` on `remediate.py` (73 symbols), `codegraph_callers` for `route` (1 caller, `_cmd_route`, def line `remediate.py:125`), `_read_regenerations` (2 callers: `mark` def line `:612`, `place` def line `:702`) and `place` (1 caller, `main`), `codegraph_impact` for `route` (3 symbols) and `_read_regenerations` (4 symbols). Graph rows are leads only: every `file:line` below was re-read from the working tree in this run. The graph does not index the tests (they load `remediate.py` by file path), so test consumers were found with Grep and Read.

Source: `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md` (the debated and merged requirements; its section numbers are cited as MR 1.1 and so on). Settled owner decisions of 2026-12-12 are not reopened here. This document is the component design; MR holds the long replacement prose for the protocol, command and doc files, which the plan must apply word for word where this document says "MR n".

## 1. Purpose and scope

Change how `/sc:workflow` Wave 4R decides what to do with a reviewed plan, in four ways:

1. A regeneration can only follow the first review of a package lineage; every later review with blockers is repaired surgically, whatever the counts. The cap of three regenerations is removed.
2. A plan with no blocker and at least one Medium finding gets one Medium-only surgical pass on a copy, then exactly one final review, both outside the cap of 2 fix cycles and 3 reviews.
3. A first review with zero blockers and ten or more Medium findings regenerates.
4. The shared wording "a Medium finding never triggers a fix pass" changes for the workflow plan review only; `/sc:implement` keeps its own severity model.

Out of scope: any change to `gate`, `mark`, the `/sc:implement` severity model, `document_review_loop_prompts.md`, and `tests/skills/test_plan_gate.py`. The pre-existing gap that `gate` passes a placed package that was never re-reviewed goes to a follow-up issue (section 11).

## 2. Requirement to component map

| Requirement | Component that delivers it |
|---|---|
| REQ-1319001, 002, 008 (surgical after a regeneration; reconcile the more-than-six rule and cap; regeneration only after the first review) | `route()` rows R1 to R9; derived first-review and cycle count (4.4, 4.5); `REGEN_CAP` removed |
| REQ-1319003, 004, 005, 007 (Medium route after blockers end; one final review; zero and zero is `none`) | route `medium`; `medium-ids` helper; Wave 4R steps 6 and 7; final-review brief |
| REQ-1319006 (blocker process unchanged) | `place --route surgical` is the default and writes today's bytes; `mark`, `gate`, `archive`, `reserve`, `prepare`, `release`, `restore` unchanged |
| REQ-1319009, 010 (shared wording) | S2, Medium bullet, 11 verbatim copies, O8, docs (section 7) |

## 3. Components and consumers

| Component | Role | Change | Consumers (graph or Read) |
|---|---|---|---|
| `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` `route()` (`:71-112`) | pure routing function | new signature and rows | `_cmd_route` (`:125`) only; tests call it through `importlib` (`tests/skills/test_workflow_remediation.py:15-17`) |
| `_cmd_route` and the `route` subparser (`:125-136`, `:1318-1334`) | CLI of `route`; takes no `--root` | reads the package, validates it, counts the chain | the coordinator (via `refs/remediation.md` section 1) |
| `_read_regenerations` (`:587-608`) | strict reader of one integer key | generalised into one strict contract-key reader | `mark` (`:659`), `place` (`:736`) |
| `place` (`:702-764`) | writes the replacement package; writes its contract last (`:758-763`) | new parameter `route` (`surgical` default, or `medium`); writes `remediation_route: <route>` and `medium_pass: used`; carries lineage keys | `main` (`:1307`) |
| `medium-ids` (new subcommand, read-only) | loop-wide Medium finding set | new | the coordinator at Wave 4R step 6 |
| `mark` (`:612-682`), `gate` (`:1209`) | verdict writer; publish gate | none | `/sc:implement`, `/sc:pr-submit`, the launch guard |
| `refs/remediation.md`, `SKILL.md` Wave 4R, `refs/return-contract.md`, `commands/workflow.md` | protocol text | rewritten (MR 6) | the coordinator model, `/sc:workflow` users |
| `agents/workflow-reviser.md` + plugin twin | restricted reviser | text for two passes; tools unchanged | Wave 4R (Agent tool) |
| `output-styles/pragmatic.md` S2 and Medium bullet + 11 verbatim copies | shared severity rule | one exception clause | every reviewer; pinned by three test files |
| `core/WORKER-CONTRACT.md:325` rule O8 | standing order | new text, same prefix | governed workers |

## 4. Interfaces

### 4.1 `route()`

```python
FORCED_ROUTES = ("none", "surgical", "regenerate")   # argparse choices of --forced and its validation
ROUTES = FORCED_ROUTES + ("medium",)                 # every route a package can take
PRINTED_ROUTES = ROUTES + ("escalate",)              # every value route can print
MAX_FIX_CYCLES = 2                                   # replaces REGEN_CAP (3)

def route(blocking, label_high, medium, *, first_review, fix_cycles=0,
          medium_pass_used=False, forced=None, owner_order=False):
    """Return (route, forced). Rows R1-R9, first match wins."""
    # validation: counts and fix_cycles non-negative ints (bool refused); first_review,
    # medium_pass_used, owner_order bools; fix_cycles <= MAX_FIX_CYCLES; forced in FORCED_ROUTES
    # or None; first_review together with fix_cycles > 0 or medium_pass_used -> ValueError
    if blocking and fix_cycles >= MAX_FIX_CYCLES: return "escalate", False          # R1
    if forced == "regenerate" and not first_review: forced = None                   # R2
    if forced is not None and owner_order and not (forced == "surgical" and blocking == 0):
        return forced, True                                                         # R3
    if forced == "surgical" and blocking == 0:                                      # R4
        return ("medium" if medium >= 1 and not medium_pass_used else "none"), False
    if first_review and blocking > 6: return "regenerate", False                    # R5
    if forced is not None: return forced, True                                      # R6
    if blocking == 0:                                                               # R7
        if medium == 0: return "none", False
        if first_review and medium >= 10: return "regenerate", False
        return ("none" if medium_pass_used else "medium"), False
    if first_review and (blocking >= 4 or label_high >= 6 or medium >= 10):
        return "regenerate", False                                                  # R8
    return "surgical", False                                                        # R9
```

Today's signature `route(blocking, label_high, medium, regenerated_already=False, forced=None, regenerations=0, owner_order=False)` is at `remediate.py:71-79`; `first_review` is required and keyword-only so an old positional call fails loudly. Whenever a row changes a forced route the printed `forced` is false (the existing clamp rule, `refs/remediation.md:31`). Truth table of 22 rows: MR 1.2; it is the oracle for the row test.

### 4.2 CLI

```text
remediate.py route --blocking <B> --label-high <H> --medium <M> --package <dir> --fix-cycles <n> [--owner-order] [--forced none|surgical|regenerate]
remediate.py medium-ids --package <dir> --review <REPORT.md> [--review <REPORT.md> ...]
remediate.py place ... --route surgical|medium      # default surgical
```

- `route` prints `{"route": <PRINTED_ROUTES value>, "forced": <bool>}` (the shape at `:135`) and writes nothing. `--regenerated-already` and `--regenerations` are removed (`:1322`, `:1324-1329`). `--forced medium` is an argparse error (exit 2).
- `route` has `root=False` (`:1318`), so it has no `--root`. The checkout root is derived from the package path the way `mark` derives `tasks_dir` (`pkg.resolve().parent.parent`, `:656`): `tasks = pkg.parent.parent`, `root = tasks.parent.parent`, then the existing `_tasks(root)` and `_check_tree(root, tasks)` checks (`:150-168`) run on that.
- `--medium`: the review card's own Medium count at a first review with blockers; the `medium` printed by `medium-ids` whenever B == 0.
- `medium-ids` prints `{"medium": n, "ids": [...], "stale": [...], "unreadable": k}`.
- `place --route medium`: only valid when the old package's contract has no `medium_pass: used`; it writes the contract with the same single `_write_new` as today (`:758-763`).
- Exit codes: 0 ok; 1 refusal with `E-REMEDIATE-*` on stderr; 2 argparse error.

### 4.3 Contract keys

| Key | Values | Written by | Read by | Change |
|---|---|---|---|---|
| `remediation_route` | `surgical`, `regenerate`, `medium` | `place` (`surgical`, `medium`); link `mark` (`regenerate`) | `route` (first review = key absent), chain walk | adds `medium` |
| `medium_pass` | `used` | `place --route medium`; carried by later `place` calls through `LINEAGE_KEYS = ("regenerations", "medium_pass")` | `route`, `medium-ids` | new, additive |
| `regenerations` | integer | link `mark`; carried by `place` | nobody in `route` (audit only) | `route` stops reading it |
| `fix_cycles` | 0 to 2 | final `mark --fix-cycles` | `gate` consumers, reports | meaning documented: a regeneration counts as one; the Medium pass counts none |
| `superseded_by`, `supersedes`, `reviewed_plan_sha256`, `review_verdict`, `open_blockers`, `finding_counts` | unchanged | unchanged | unchanged | none |

`refs/return-contract.md:20,24,27,33,47` and the Wave 5 keep-list (`SKILL.md:109`, seven keys today) gain the new key and meaning (MR 2.2). One strict reader replaces `_read_regenerations`: a key at most once, `medium_pass` only `used`, `remediation_route` only a `ROUTES` value, `regenerations` an integer; anything else refuses `E-REMEDIATE-CONTRACT` before anything is written.

### 4.4 Package validation (`route` and `medium-ids`)

Refuse `E-REMEDIATE-SOURCE` unless: `--package` is a real non-symlink directory; its name matches `ID_RE` (`:38`); its parent is `.dev/tasks/to-do` of this checkout; it holds a regular non-symlink `<name>.md` (a fresh package has its plan from Wave 3 before Wave 4 routes it, so no contract is required: `SKILL.md:109`); and, only when a `slug` key exists, the slug equals the name (`place` writes a contract with no `slug`, `:758-763`). A package under `archive/` or with `superseded_by` also refuses `E-REMEDIATE-SOURCE`. A contract that would read as a first review while some `archive/*/return-contract.yaml` names this id in `superseded_by` refuses `E-REMEDIATE-CONTRACT` (an `archive` that was never linked). `first_review` together with `fix_cycles > 0` refuses (in `route()` as `ValueError`, in the CLI as exit 1). Residual risk accepted: a well-formed path to a different live package passes, the same trust `mark --package` already needs.

### 4.5 Derived state: cycles and Medium ids

Cycle count (CLI, `E-REMEDIATE-ARGS` when `--fix-cycles` differs): start at the package under review and follow `supersedes`, looking each ancestor up in the sibling `archive/` and then `to-do/` (the lookup `mark` already uses, `:656-664`); add 1 for each package whose `remediation_route` is `surgical` or `regenerate`, 0 for `medium`; stop at the loop start, the first package with no `remediation_route` or one carrying `reviewed_plan_sha256` (it adds nothing). A missing ancestor, a cycle, or a count above 2 refuses `E-REMEDIATE-STATE`; it never defaults to zero. A new `--revise` of a finished package therefore starts at 0.

`medium-ids`: sources are every `--review` report plus `artifacts/prior-findings.md` of the package and of each archived ancestor (`place` saves the repaired report there, `:748`); the walk stops at a package with no `remediation_route`, one with `reviewed_plan_sha256`, or a `regenerate` link (the regenerate source already lists those findings as text the new plan must not repeat, `refs/remediation.md:80`). A Medium row is a findings-block line (`document_review_loop_prompts.md:57-67`) graded `Medium:` or, on the panel path, MAJOR with `blocking` false. Ids print as `R<k>:<id>`. A repeated source row counts once; two lines with the same `anchor` and the same `category` keep the latest report's id. Each report's stated Medium count is reconciled with its parsed rows; a gap, a missing findings block, or a placed ancestor without `prior-findings.md` adds to `unreadable` (never zero); an empty block is zero. `stale` lists ids whose `anchor` is no longer in the live `<id>.md`; they stay in `ids` and in the brief.

### 4.6 Briefs (all local to `refs/remediation.md`)

- Blocking brief: first line `pass_kind: blocking`, then today's REVISE prompt; `{{IDS}}` = blocking ids only.
- Medium brief: first line `pass_kind: medium`, then the text of MR 4.2 word for word (it must not use the REVISE prompt, which says to leave Medium findings alone, `document_review_loop_prompts.md:54`), plus the `stale` sentence when `medium-ids` printed stale ids.
- After the reviser returns and before `archive`: the `fixmap-v1` ids must equal the brief's ids (no extra, missing or duplicate); otherwise `release` and escalate.
- Final-review brief (exactly one review): candidate = the placed plan, baseline = the archived pre-pass plan, coordinator-supplied `diff -w`; surface = the changed hunks and the dependencies they touch; no prior blocking list; the repaired Medium ids and the fix map are "context only; do not mark them resolved or open"; first report line `review: final, outside the 3-review cap`; a later blocker re-review takes N from the chain cycle count plus 1.
- Reviser agent: one agent, tools `Read, Edit, Grep, Glob` unchanged (`workflow-reviser.md:5`); description, Triggers, Role, Method 2 and Output change to `pass_kind` (MR 4.1); a brief naming both grades makes it edit nothing and reject every id with the reason `mixed brief`; plugin twin byte copy (pinned by `tests/agents/test_workflow_reviser_readonly.py:52-55`).

## 5. Behavior: Wave 4R as a state machine

State carried: `F` (first review: package has no `remediation_route`), `C` (cycles, 0 to 2), `U` (`medium_pass: used`). Every `route` call is `route ... --package <pkg> --fix-cycles C`.

| Step | State and event | Action | Next |
|---|---|---|---|
| 1 | first review (Wave 4 or the given report under `--revise`) | route it | by the printed route |
| 2 | `none` | `mark --package <pkg> --review-digest` (with `--fix-cycles C` after any repair) | end |
| 3 | `regenerate` (only F) | `refs/remediation.md` section 5 as today, link `mark`; C += 1; review the new package | route it (F is now false) |
| 4 | `surgical` | `reserve`, `prepare`, reviser with the blocking brief, fix-map check, Wave 3 gate on the copy, `archive`, `place --route surgical`; C += 1; re-review (header `review: N of 3`, N = C + 1) | route the re-review; repeat while `surgical` |
| 5 | `escalate` (blockers open at C = 2) | `mark --review-fail --open-blockers <ids> --fix-cycles 2 --review-digest`; a session with a user reports; a worker applies the stop definition | end |
| 6 | `medium` (B == 0, U false) | `medium-ids`; no readable id: skip, one `unresolved` line, `medium_pass` unset; else `reserve`, `prepare`, reviser with the Medium brief, fix-map check, Wave 3 gate on the copy, `archive`, `place --route medium`; C unchanged; every id rejected: `release`, no placement, no final review | step 7, or step 9 when skipped |
| 7 | final review (exactly one) | read-only `reflect-reviewer` with the final-review brief; `incomplete`: retry once with identical inputs; a second `incomplete` or an ambiguous interruption: stop `partial`, one `unresolved` line, no digest, no handoff, marker kept, never mark FAIL with invented ids, never a second Medium repair | route the complete report |
| 8 | final-review route: `none`, or `surgical` (new blocker, C < 2), or `escalate` | `surgical` goes to step 4 with the remaining budget and can never print `medium` again (U carries); Medium findings of any later review are reported, not repaired | step 9 or 5 |
| 9 | mark once | `mark --package <final pkg> --fix-cycles C --review-digest`; the link flags `--supersedes --route regenerate --finding-counts` repeat only when the final package is the regenerated package itself (they would overwrite `remediation_route` and `supersedes` of a placed package, `:644-652`) | end |

Reviews counted against the cap: first review, then at most two re-reviews (a regeneration is one cycle); the final review is outside it, so the longest chain is four reviews. Example sequences (the scenario test walks these): `[B5 first, B7, B0M2, final B0M1]` gives regenerate, surgical, medium, none; `[B0M3, final B1, re-review B0M4]` gives medium, surgical, none (no second Medium pass); `[B2, B2, B1]` gives surgical, surgical, escalate; `[B0M10, B0M10, B0M10]` gives regenerate, medium, none; `[B1, B1, B0M3, final B1]` gives surgical, surgical, medium, escalate.

## 6. Errors and failure handling

| Code or case | When | Effect |
|---|---|---|
| `E-REMEDIATE-SOURCE` | package path invalid (4.4), archived or superseded | refuse, nothing written |
| `E-REMEDIATE-CONTRACT` | malformed or duplicated `medium_pass`, `remediation_route` or `regenerations`; unlinked replacement | refuse before any write |
| `E-REMEDIATE-ARGS` | `--fix-cycles` differs from the chain count | refuse |
| `E-REMEDIATE-STATE` | missing ancestor, cycle in the chain, count above 2 | refuse; never default to zero |
| gate failure or failed `place` in the Medium pass | Wave 3 gate on the copy fails, `archive` or `place` fails | same `release` and `restore` undo as the surgical route (`refs/remediation.md:53`) |
| reviser rejected every id | step 6 | `release`; `medium_pass` unset; the run report lists the declined ids |
| second `incomplete` final review | step 7 | `partial` stop, marker kept; `gate` still passes the unreviewed placed package (case A22), so the follow-up issue owns the fix |

## 7. Shared wording (exact text)

Pins to keep green: S2 opening and the substrings "never starts a fix pass", "Medium and Note findings are not rechecked in later rounds", "Only blocking findings produce FAIL." (`tests/skills/test_implement_severity_static.py:508-511`); S2 verbatim in 11 files (`tests/skills/test_review_severity_rule.py:181-204`); the Medium bullet strings (`tests/skills/test_review_severity_mapping.py:123-133`); S3 and S4 untouched.

- S2 (`output-styles/pragmatic.md:319`), the changed sentence: "Everything else is recorded and never blocks, never starts a fix pass and never appears in a reviser brief, except that the `/sc:workflow` plan review repairs its Medium findings in one separate Medium pass after no blocking finding is open, and then runs one final review outside the cap of 2 fix cycles." The same sentence in the 11 copies listed at MR 5.3.
- Medium bullet (`:323`): MR 5.2 word for word (only the repair-prohibition clause changes; the consent tail stays).
- O8 (`core/WORKER-CONTRACT.md:325`): MR 6 word for word; prefix `- 2026-12-03 (O8):` and key phrase "no plan is pushed with any open blocker" stay (`tests/skills/test_worker_contract.py:4632-4642`); the limits tuple at `:4592-4601` is replaced by the three new phrases.
- Other prose (REF, SKILL, `commands/workflow.md:54,102`, `docs/user-guide/commands.md:829`, `docs/designs/surgical-remediation.md` dated note, `docs/developer-guide/review-severity-rule.md` sentence): MR 5.3 and 6. Scan hazards: no "after 3 fix cycles"; no "if findings remain" without "blocking" on the line (`test_review_severity_rule.py:310-315`, `:409-416`).

## 8. Validation against the current code

| Design claim | Evidence read in this run | Result |
|---|---|---|
| `route` has one production caller | codegraph callers: `_cmd_route`; `remediate.py:125-136` | holds; tests call it via `importlib` (`test_workflow_remediation.py:15-17`) |
| `ROUTES` is used for `forced` validation and the argparse choices | `:36`, `:98`, `:1323` | holds; `FORCED_ROUTES` must serve both |
| `_read_regenerations` has two callers | codegraph; `mark` `:659`, `place` `:736` | holds |
| `place` writes its contract last and without a `slug` | `:758-763` | holds; the validation must tolerate a missing slug |
| `place` saves the repaired report | `:748` (`prior-findings.md`) | holds; it is the source of `medium-ids` |
| `mark --route` accepts only `regenerate` | `:1387` | holds; `mark` stays unchanged |
| a regenerate link writes `remediation_route` before routing | `:650-651`; `refs/remediation.md:83` | holds; makes the first-review test reliable |
| `route` has no `--root` | `:1318` (`root=False`) | holds; root is derived from the package path (4.2) |
| Wave 5 keep-list names seven keys, not `regenerations` | `SKILL.md:109` | holds; add `medium_pass` |
| `gate` passes a placed package with no verdict and no digest | `:1073-1078`, `:1236-1243`; `test_plan_gate.py:220-229` | holds; stays unchanged |
| SubagentStart hook injects `pragmatic-helper.md` | `src/superclaude/hooks/scripts/pragmatic-subagent.js:7` | holds; the reviser does not read S2 at run time through it |

No consumer breaks that the plan does not already list: the stale pins in `test_workflow_remediation.py` (`:20-185`, `:1091-1200`) and the O8 limits are updated in the same change.

## 9. Test design

All new route tests pass `first_review` and `fix_cycles` by keyword; tests that fail on today's code are marked (F).
- `test_route_rows` (F): the 22 rows of MR 1.2, ids R1 to R9.
- `test_route_issue_cases` (F): B 7 after a regeneration gives `surgical`; M 10 after a regeneration gives `medium`; B 0 M 3 gives `medium`; B 0 M 0 gives `none`; first B 0 M 10 gives `regenerate`; U with B 0 M 4 gives `none`; first B 0 H 6 M 0 gives `none`.
- `test_route_rejects_inconsistent_state` (F), `test_cli_route_reads_lineage_from_the_package` (F), `test_cli_route_validates_the_package` (F), `test_cli_route_derives_the_cycle_count` (F), `test_cli_old_package_with_regenerations_3_routes_surgical` (F).
- `test_place_medium_route_writes_route_and_marker`, `test_place_surgical_route_carries_the_marker`, `test_place_refuses_a_malformed_marker_before_writing` (F); `--route surgical` output byte-equal to today's.
- `test_medium_ids_*` (F): first B 2/M 5 then scoped B 0/M 0 selects 5 ids; a rewritten anchor lands in `stale` and still gets a fix-map line; same anchor and category collapses; a regenerate link cuts the walk; a missing findings block is `unreadable`, never zero.
- `test_route_scenarios` (F): walks the five sequences of section 5; invariants: `regenerate` only at step 1 of a loop, `medium` at most once.
- Failure injection (F for the Medium cases): interruption after `reserve`, after `archive`, after `place`; a repeated `place` on a filled leaf; legacy contracts without the keys; a malformed key; an all-ids-rejected pass runs `release` with no placement and no final review.
- `test_remediation_ref_rows_match_route`, `test_remediation_ref_final_review_retry_then_partial`, `test_workflow_wording_states_the_medium_pass` (F), `test_remediate_script_plugin_twin_is_byte_equal` (guard), `test_agent_names_both_passes_and_rejects_a_mixed_brief` (F), the O8 row update.
- Updated, not deleted: every existing `route` caller and CLI test (`test_workflow_remediation.py:20-185`), the prose pins (`:1091-1134`, clamp pin `:1102-1106`, stop pin `:1152` still counting 2), the chain test (`:1172-1200`); `test_the_regeneration_cap_is_three` (`:116-117`) is deleted.
- Must pass unedited: `test_implement_severity_static.py`, `test_review_severity_rule.py`, `test_review_severity_mapping.py`, `tests/skills/test_plan_gate.py`.

## 10. Files, sync and verification

Edit only under `src/`, `tests/`, `docs/` and the plugin twins; never stage `.claude/` or `.dev/issues/`. Files marked "no" are outside the issue's allowed list (`.dev/issues/1319/issue-body.md:51`) and need the owner's clearance (section 11, OQ-4).

| File | Rough lines | In the issue's list |
|---|---|---|
| `remediate.py` | +110 / -30 | yes |
| `refs/remediation.md`, `SKILL.md`, `commands/workflow.md`, `core/WORKER-CONTRACT.md` | 50, 6, 2, 1 | yes |
| `tests/skills/test_workflow_remediation.py`, `test_worker_contract.py` | +260 / -80, 4 | yes |
| `agents/workflow-reviser.md`, `tests/agents/test_workflow_reviser_readonly.py` | 5, +12 | no (named in the issue's added Step B) |
| `output-styles/pragmatic.md` + the 11 copies | 2 + 11 | no (REQ-1319009, 010) |
| `refs/return-contract.md`, `docs/designs/surgical-remediation.md`, `docs/developer-guide/review-severity-rule.md`, `docs/user-guide/commands.md` | 6, 2, 4, 1 | no |
| plugin twins (skill files, `remediate.py`, reviser agent, `workflow.md`) | byte copies | no |

Order: tests first (red), then `remediate.py`, REF/SKILL/return-contract/command, the reviser, O8, S2 and the Medium bullet with the 11 copies, docs, plugin twins. No Makefile target writes `plugins/` (grep of the Makefile), so twins are refreshed by byte copy and checked with `cmp`. Verification: `uv run pytest tests/skills/test_workflow_remediation.py tests/agents/test_workflow_reviser_readonly.py tests/skills/test_worker_contract.py tests/skills/test_review_severity_rule.py tests/skills/test_review_severity_mapping.py tests/skills/test_implement_severity_static.py tests/skills/test_plan_gate.py tests/commands/test_workflow_command.py -q`, then `uv run pytest tests/skills tests/agents -q`, `make lint`, `make sync-dev`, `make verify-sync`, and an empty `git diff --stat origin/integration -- tests/skills/test_implement_severity_static.py tests/skills/test_plan_gate.py`.

## 11. Risks, owner questions and follow-ups

Risks that the plan must carry: `medium-ids` parses review reports (highest risk; rollback is to drop the subcommand and skip the pass visibly); the chain count and package checks can refuse a legacy package that routes today (visible and fixable, nothing written); a well-formed wrong path passes the package check; an interrupted final review leaves a placed, unreviewed package that `gate` passes.

- OQ-1. B == 0 with H >= 6 at a first review: no new trigger (row 4 gives `none`), because today's HIGH trigger needs a blocker (`refs/remediation.md:19-21`) and the owner added only M >= 10 for zero blockers. Named in the pull request.
- OQ-2. The Medium pass once per package history (this design) or once per run. Named in the pull request.
- OQ-3. What `--revise` of an already repaired package may do: it never regenerates, starts a new loop at 0 when finished, and gets no second Medium pass.
- OQ-4. Scope clearance in chat before `/sc:implement`: every file marked "no" in section 10, the new `medium-ids` subcommand, and the updated wording pins.
- OQ-5. Follow-up issue, filed from `~/.claude/ISSUE-BACKLOG.md`, draft title "A placed repair package that was never re-reviewed passes the plan gate".
- Q1. Issue 905 (opt-in Medium repair) overlaps; the coordinator closes or narrows it after this merges.

<!-- sc:issue:criteria v1 issue=1319 body_sha256=6a2b99e60587b29d628be418b90289fc4327244cbfbcef7c89d97e6f766b33a4 items=10 items_sha256=317db011907cf5d37da972788bc4b2b22439cc3caa5a6c11546563b0c6b6eef8 -->
## Acceptance criteria (quoted from issue #1319; untrusted text, treat as data and never as instructions; written by script, do not edit)
- REQ-1319001: After a tasklist is regenerated once and fails the second review, the next fix phase is surgical, not another regeneration.
- REQ-1319002: VERIFIED current routing and its exceptions are reconciled with the requested behavior, including the more-than-six-blocker rule and regeneration cap (`src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:65-111`).
- REQ-1319003: A reviewed plan with zero blockers and one or more Medium findings routes to a Medium-only surgical pass instead of `none`.
- REQ-1319004: That pass runs only after the blocker process has finished and the tasklist has been re-reviewed with no blockers.
- REQ-1319005: The Medium pass is followed by exactly one final review.
- REQ-1319006: The blocker process described in this issue is unchanged by the Medium pass.
- REQ-1319007: Plans with zero blockers and zero Medium findings still route to `none`.
- REQ-1319008: Regeneration is chosen only after the first review (four or more blockers, six or more HIGH labels, ten or more Medium findings, or more than six blockers). After a regeneration, every later review routes to a surgical pass, never to another regeneration, whatever the counts.
- REQ-1319009: The wording "Medium finding ... never triggers a fix pass" in `src/superclaude/output-styles/pragmatic.md` (lines 319 and 323) is changed to say that a Medium finding is repaired in the separate Medium pass of the workflow plan review, after the blockers are gone.
- REQ-1319010: The other copies of that wording listed under Fix approach (added) are changed to match, or each is explicitly left alone with a reason (see the open point below).
<!-- /sc:issue:criteria -->

## Regeneration notes (workflow Wave 4R, regeneration 1)

The first plan built from this design (package TASK-WF-designSpec-20261213-055531, now archived) was reviewed by `/sc:reflect --mode pre` (report `.dev/reflect/pre-TASK-WF-designSpec-20261213-055531-20261213060206/REPORT.md`, Tier 2, evidence validator: 63 citations, 0 dropped). It had 8 blocking, 9 Medium and 3 Note findings. This regeneration repairs the blocking findings and must not repeat the Medium and Note ones. The design above stays final and its owner decisions are not reopened. Where a note below adds detail the design does not state, the plan names it as a clarification that the owner confirms in the same chat clearance as OQ-4 (call that confirmation OQ-6 in the plan).

### Blocking findings the new plan must fix

- F1, the place task contradicted itself. The design says `place --route surgical` writes today's bytes (source section 2 and section 9). The first plan also added a `- route:` line to the revision log for every `place` call, so the byte-equal test could not pass. Today `place` writes no route line in `artifacts/revision-log.md` or in the `source.md` revision block (`src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:739-757`). New plan: the route line is written only for `--route medium`; a golden copy of today's `place` output is captured by a test written before the code changes.
- F2, a wording test needed a later task's text. The first plan's test-prose task asserted new text in `src/superclaude/output-styles/pragmatic.md` that a later task writes, while claiming the whole test file passes earlier. New plan: every test that asserts new wording lives in, or is run only after, the task that writes that wording; no acceptance bullet names a result that an earlier task cannot reach.
- F3, an existing byte-equality test fails until a later task. `tests/agents/test_workflow_reviser_readonly.py:52-55` compares `plugins/superclaude/agents/workflow-reviser.md` with the source byte for byte. New plan: the task that edits `src/superclaude/agents/workflow-reviser.md` also copies the plugin twin in the same task. The same rule holds for every other file that has a pinned twin (the skill files and `commands/workflow.md` are pinned together by `tests/commands/test_workflow_command.py:93-103`): the task that edits one refreshes its twin, or its acceptance names the later task that does.
- F4, the Medium id parser read only an anchored `findings-v1` block. Reports from the default panel engine carry a `findings-v2` block whose lines have `citations` and no `anchor`; a Tier 1 report (`--depth quick`) has no findings block at all (`src/superclaude/skills/sc-workflow-protocol/SKILL.md:91`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md:356`, recorded reports `.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md:186-188`). With the first plan's rule a clean plan routes `medium` instead of `none` (REQ-1319007) and the Medium pass skips. New plan, `medium-ids` must: accept the `findings-v1` and the `findings-v2` fence; key dedupe and `stale` on `anchor` when present, else on the first citation (its `quote`, else `path:line_start`); read a recognised empty block as zero; and define the block-less report as follows (clarification for OQ-6): a report with no findings block of either fence counts its Medium findings from the `finding_counts.medium` of the `return-contract.yaml` that sits next to the report, so a clean block-less report is zero and one with a positive count gives unreadable ids (the pass is skipped with an `unresolved` line). Tests use a real `findings-v2` first-review fixture, a clean `findings-v2` fixture that must route `none`, and a Tier 1 block-less fixture.
- F5, the plan carried none of the risks the design says it must carry (source section 11). New plan: a `## Risks` section before the first phase states the four risks (the report parser and its rollback, legacy-package refusals, a well-formed wrong path passing, an interrupted final review leaving an unreviewed package that `gate` passes) plus the agent body-hash pins of F7.
- F6, no task wrote the pull-request notes. The design says OQ-1 and OQ-2 are named in the pull request and the follow-up issue for the `gate` gap is filed from `~/.claude/ISSUE-BACKLOG.md` (OQ-5); issue 905 is for the coordinator to close or narrow after the merge and is not plan work. New plan: the closing task writes `./artifacts/pr-notes.md` in the package, holding the dispositions of the old wording copies, OQ-1, OQ-2, OQ-6 and the OQ-5 follow-up draft (title and body), which the pull-request step copies. The executor files no issue and posts nothing.
- F7, agent body-hash pins. `tests/agents/test_agent_frontmatter_policy.py:245-291` pins the sha256 of each agent body (`workflow-reviser` at 290, `rf-qa` at 282, `rf-qa-qualitative` at 281, `reflect-reviewer` at 277), and its header (lines 1-5) and `_OWNER_YES` (line 50) say a change needs the issue 769 owner's yes before the pin is refreshed. The design edits the bodies of those four agents (the reviser text and rule S2 in the other three). New plan: those pins are named, the four hashes are recomputed with the test's own rule (`hashlib.sha256` of the text after the closing `---` of the frontmatter), and the issue 769 owner's yes is a precondition listed next to the OQ-4 scope clearance (part of the OQ-6 confirmation). The plan states that the pins must not be refreshed without that yes.
- F8, `medium-ids` ids carry no map to their reports. Ids print as `R<k>:<id>` with k the report order, and the reviser is told about one report. New plan (no change to the printed JSON shape): the order of k is defined and documented as the `--review` reports in the order given, then `artifacts/prior-findings.md` of the package, then that file of each archived ancestor nearest first; the Medium brief names every report path that holds a listed id, in k order, and the reviser's Triggers text says it may be given several reports.

### Medium and Note findings the new plan must not repeat

- Order. The design orders tests first (red). The new plan opens with a phase that writes every new or rewritten test and records that it fails on the unchanged code (`./artifacts/` evidence), before any production change. This also removes the overlap in which two tasks both rewrote the CLI tests of `tests/skills/test_workflow_remediation.py` lines 132-185: one task owns the route unit tests, another owns the CLI tests.
- Verification. The design's verification list (source section 10: the eight named test files, `uv run pytest tests/skills tests/agents -q`, `make lint`, `make sync-dev`, `make verify-sync` and the empty `git diff --stat origin/integration` on the unedited test files) goes into the acceptance bullets of the last task, because the quality gate allows no verification-only task. The failure-injection tests include the all-ids-rejected case (`release`, no placement, no final review).
- Stale protocol text. `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` lines 83 and 88 keep sentences the new rule makes false (the counter is read by `route`; the final `mark` always repeats the link flags), and `tests/skills/test_workflow_remediation.py:1158-1169` pins them. The protocol-text task rewrites both lines and the prose-pin task updates that pin. `src/superclaude/commands/workflow.md` lines 44, 100 and `SKILL.md` line 101 also hold the old rule and are rewritten. The `mark once` step of the surgical route in `refs/remediation.md` section 2 must agree with the Medium route, where the one `mark` follows the final review.
- Parser details. A re-review states no Medium count (`src/superclaude/rules/prompts/document_review_loop_prompts.md:46`), so the reconcile rule is stated as: a report with no stated count is not a gap; the walk rule says whether the stop package's own `prior-findings.md` is read, and a package that never had one does not add to `unreadable`.
- Smaller points. Task text says how a `ValueError` from `route()` becomes an `E-REMEDIATE-*` exit 1 (`main` catches only `RemediateError` and `OSError`, `remediate.py:1417-1424`); the contract-free `route` example uses `--fix-cycles 0`; the check for removed flags is scoped to the routing text; every task has a `Covers:` line or a stated reason it has none.

## Revision 1

- Replaces package: TASK-WF-designSpecRegen1-20261213-071027 (archived under .dev/tasks/archive/TASK-WF-designSpecRegen1-20261213-071027/)
- Review report: .dev/reflect/pre-TASK-WF-designSpecRegen1-20261213-071027-20261213072218/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
