# Component design: script-enforced same-blocker stop in `remediate.py route` (issue 1414)

Grounding: index_state: fresh (checked_at 2026-12-16T16:32:46Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-1414). Codegraph tools used: `codegraph_status`, `codegraph_node` (file outline of `remediate.py`), `codegraph_callers`, `codegraph_impact`. Every cited `file:line` below was re-read with Read after the graph located it. Graph answers: `route` has one caller row, `_cmd_route` (def line 166; the call site `route(` at line 178 was read and confirmed); impact of `route` is `route`, `_cmd_route`, `main`. The graph shows no test file depending on the script because the tests load it with `importlib` (`tests/skills/test_workflow_remediation.py:15-17`); an empty graph result is not absence, so test usage was found with Grep.

Input: `.dev/brainstorms/issue-1414-same-blocker/merged-requirements.md` (adversarial merge, convergence 1.00). This document designs the change; it contains signatures and rules but no implementation code. Paths are relative to the issue-1414 worktree; line numbers were read on 2026-12-16 and are re-read before each edit.

## 1. Scope and constraints

**The problem.** The `/sc:workflow` repair loop stops early when the same blocking defect comes back, but only as a prose rule the re-reviewing agent applies (`refs/remediation.md:66`: "the script cannot match blockers across reviews"). `remediate.py route` is a pure function of counts (`remediate.py:82-146`) and `_cmd_route` reads only the package contract and chain (`remediate.py:166-191`), so a repeated blocker can use all 3 fix cycles.

**Owner decisions, not reopened.** D1-a: the re-reviewer writes a `repeat_of` link on each open or regressed blocker; the script checks and counts the links and refuses a link to an id that does not exist. D2-a: the stop counts when the same blocker is open or regressed in two reviews in a row (the strict reading: the first review does not count, so the earliest stop is the routing of review 3).

**Constraints.**
- Allowed files only: `src/superclaude/skills/sc-workflow-protocol/**`, its `plugins/superclaude/skills/sc-workflow-protocol/**` twins, `src/superclaude/rules/prompts/document_review_loop_prompts.md` (+ twin), `tests/skills/test_workflow_remediation.py`, `.dev/tasks/`.
- `remediate.py` stays standard library only and never imports `findings.py` (it is installed alone under `~/.claude/skills/`; project rule on installed primitives). The link id pattern is copied and guarded by a drift test.
- No change to `MAX_FIX_CYCLES = 3` (`remediate.py:41`), rows R1 to R9, the Medium pass, the regenerate rows, `place`, `mark`, `medium-ids`, `findings.py`, `findings_v2.py`, `ledger.py`, or `src/superclaude/commands/workflow.md` (outside the allowed files).
- `route` prints exactly the same two-key JSON as today for every call (`{"route": ..., "forced": ...}`).
- Plugin twins are byte-identical today and are edited by hand (`make sync-dev` does not write `plugins/`); `.claude/` copies are never staged.

**Non-goals.** Automatic defect matching, a review ledger, a history-wide search, a new findings format, a configurable threshold, a change to `mark`, and counting the first review.

## 2. Component map

| # | Component | Where | Change | Reads files? |
|---|-----------|-------|--------|--------------|
| C1 | `route()` | `remediate.py:82-146` | new keyword `repeats`, two new input checks, new first row R0 | no (pure) |
| C2 | `_cmd_route` | `remediate.py:166-191` | new flow after the `--fix-cycles` cross-check (section 3.3) | yes |
| C3 | `_narrow_state` and `_surgical_open` | new, beside `_chain_cycles` (`remediate.py:785-819`) | decide whether a call is in the narrow state; find the parent package | yes (contracts) |
| C4 | `repeat_count` | new, after `_medium_rows` (`remediate.py:1052-1101`) | run rules V3 to V13 and count repeats | no (texts in, numbers out) |
| C5 | card helpers: `_LINK_RE`, `_card`, `_fence_problem`, `_whole_token` | new, beside `_FENCE_RE` (`remediate.py:1035`) | parse the last findings block, detect a damaged fence, token check | no |
| C6 | CLI parser | `remediate.py:1693-1713` | one new optional argument `--review` | n/a |
| C7 | protocol text | `refs/remediation.md`, `SKILL.md`, `refs/return-contract.md` | R0 row, usage line, rewording of the stop sentences, retry rule | n/a |
| C8 | review-card definition | `document_review_loop_prompts.md` | one bullet defining `repeat_of` | n/a |
| C9 | tests | `tests/skills/test_workflow_remediation.py` | new tests and updated pins (section 7) | n/a |

Data flow: `place` copies the review that caused a repair into the new package as `artifacts/prior-findings.md` (`remediate.py:973`; listed in `PLACE_FILES`, `remediate.py:57-65`). At routing time the package under review `P` therefore holds the review before it; the report just written by the re-reviewer is passed as `--review`. A parent package, found through `supersedes` (`_supersedes`, `remediate.py:775`; `_ancestor_dir`, `remediate.py:766`), holds the review before that.

## 3. Interfaces

### 3.1 `route()` (C1)

Signature after the change: `route(blocking, label_high, medium, *, first_review, fix_cycles=0, medium_pass_used=False, forced=None, owner_order=False, repeats=0)`. The only new input is `repeats`.

- Validation: `repeats` joins the existing non-negative-integer loop (`remediate.py:101-108`; a bool or a negative is refused with `ValueError`). Two new `ValueError` checks beside `remediate.py:120-121`: `first_review` with `repeats` above 0 ("a first review has no repeat"); `repeats` above `blocking` ("a repeat is an open blocker: repeats <= blocking"). There is no `fix_cycles < 2` check: the pure function does not encode the strict reading of D2-a.
- New first row, commented `# R0` (the test at `test_workflow_remediation.py:2610-2615` finds rows with the regex `#\s*(R\d+)\b` in the source of `route`): `blocking` above 0 and `repeats` above 0 returns `("escalate", False)`. It is tried before R1, so it beats a forced route and `--owner-order` exactly as R1 does (R1 is at `remediate.py:122`; `test_cli_forced_and_escalate` pins that for the cap).
- R1 to R9 keep their numbers and meaning. With `repeats=0` every answer is byte-identical to today's. The docstring says "Rows R0 to R9, first match wins" and gets one sentence on `repeats`.

### 3.2 CLI `route` (C6)

One new argument: `--review <REPORT.md>`, default `None`, no `type`. Help text: the re-review report under routing (findings-v1); its `repeat_of` links are checked against `<package>/artifacts/prior-findings.md`, the review before. `--package` and `--fix-cycles` stay required; every call form used today still parses. Printed JSON is unchanged: `{"route": "escalate", "forced": false}` for R0 and today's output for everything else; no key is added, because the coordinator already takes the open blocker ids from the card for `mark --open-blockers` (`refs/remediation.md:118`).

### 3.3 `_cmd_route` flow (C2), in this order

1. Unchanged: `_validate_package`, `first_review` from `remediation_route`, `used` from `medium_pass`, `cycles = _chain_cycles(tasks, pkg)`, and the refusal when `--fix-cycles` differs from `cycles` (`remediate.py:167-176`, `E-REMEDIATE-ARGS`).
2. If `--review` is given: apply the acceptance rule, which refuses with `E-REMEDIATE-ARGS: --review is only for the re-review of a placed surgical package` unless `_surgical_open(pkg)` holds (route `surgical`, no `reviewed_plan_sha256`). Then rule V1.
3. `parent = _narrow_state(tasks, pkg, args.blocking, cycles)` (section 3.4). `parent` is a directory when the call is in the narrow state, else `None`.
4. If `parent` is not `None` and `--review` is absent: refuse with `E-REMEDIATE-ARGS: --review is required for the re-review of a second surgical package in a row`.
5. If `parent` is not `None` and `--review` is given: read the review (V1), `pkg/artifacts/prior-findings.md` (V2) and, if it is a regular file, `parent/artifacts/prior-findings.md`; call `repeat_count(...)` (section 3.5); `repeats` is its first result.
6. Otherwise `repeats = 0` and nothing but V1 has run: the path is today's path byte for byte.
7. Call `route(..., repeats=repeats)`. A `ValueError` keeps its mapping to `E-REMEDIATE-CONTRACT` (`remediate.py:188-189`). Print the two-key JSON.

Nothing in the flow writes a file (`test_cli_route_writes_nothing`, near `test_workflow_remediation.py:886`, is extended to a `--review` call).

### 3.4 Narrow state (C3)

`_surgical_open(dir)` is true when the package's `remediation_route` is `surgical` (strict reader `_read_contract_key`, `remediate.py:648`) and its contract has no `reviewed_plan_sha256` line (`_key_idx` on `_contract_lines`, the same test `_chain_cycles` uses at `remediate.py:799`). `_narrow_state(tasks, pkg, blocking, cycles)` returns the parent directory when all four hold, else `None`:

1. `_surgical_open(pkg)`;
2. the parent, found from the head's `supersedes` (`_supersedes`) and `_ancestor_dir` (archive first, then to-do), exists and is `_surgical_open`;
3. `cycles` is below `MAX_FIX_CYCLES` (written against the constant, not "equal 2");
4. `blocking` is at least 1.

Why these four: R0 can only fire when the review before is itself a re-review, which holds only when the parent is a placed surgical package. A parent that carries the digest is excluded on purpose: the head then derives 1 cycle (`_chain_cycles` stops at a digest-bearing package, `remediate.py:799-800`) and starts a new loop. A `regenerate` or `medium` parent gives a review before that is a fresh Wave 4 review or the final review, which carry no links. At the cap R1 decides as today. When a missing ancestor would make `_ancestor_dir` return `None`, `_chain_cycles` has already refused with `E-REMEDIATE-STATE` (`remediate.py:815-819`) before this runs.

### 3.5 `repeat_count` (C4)

`repeat_count(review_text, prior_text, cycles, parent_prior_text, *, blocking, review_label, prior_label)` returns `(repeats, ids)`: `repeats` is an int and `ids` lists the current finding ids that repeat, in report order. It performs no file access and no clock read. `parent_prior_text` may be `None` (the parent's file is absent). The two labels are the paths used in messages. It raises `RemediateError` only for defects of the current report or the call (rules V3 to V13 below); a defect of an older report makes a target count 0 and never raises.

Terms: the *current block* is the last block `_FENCE_RE` (`remediate.py:1035`) matches in `review_text`. A review is *structured* when it has such a block, every line of the block is a JSON object, and its finding ids are unique. A *finding line* has a `severity` key; a *prior line* has a `prior` key. The *link* is `repeat_of`; its grammar is `_LINK_RE` = `^([1-9][0-9]{0,2}):([A-Za-z0-9][A-Za-z0-9._-]{0,15})$`, where the id part is the pattern at `findings.py:51`.

### 3.6 Validation rules and owners

All refusals exit 1, print nothing on stdout and go through `RemediateError` (`remediate.py:68-71`); they run in the narrow state only, in this order, and the first failure wins. Outside the narrow state only V1 runs.

| # | Rule | Owner | Code and message prefix |
|---|------|-------|-------------------------|
| V1 | `--review` is a regular file, not a symlink | `_cmd_route` | `E-REMEDIATE-SOURCE: --review <path> must be a regular file` |
| V2 | `pkg/artifacts/prior-findings.md` is a regular file | `_cmd_route` | `E-REMEDIATE-SOURCE: <path> is missing: the review before cannot be read` |
| V3 | the two texts differ | `repeat_count` | `E-REMEDIATE-REPEAT: the review under routing is the review before (<path>)` |
| V4 | the current block is a closed findings-v1 block, and no line that opens a findings fence follows the last matched block or lacks a close (`_fence_problem`) | `repeat_count` | `E-REMEDIATE-REPEAT: <path> has no findings-v1 block: a re-review must end with one` or `<path> line <n>: findings fence not closed or after the last block` |
| V5 | every line of the current block is a JSON object; no two finding lines share an `id` | `repeat_count` | `E-REMEDIATE-REPEAT: <path> line <n>: not a JSON object` or `<path>: duplicate finding id <id>` |
| V6 | `blocking` equals the number of `"blocking": true` finding lines | `repeat_count` | `E-REMEDIATE-ARGS: --blocking <b> differs from the <k> blocking finding(s) in <path>; expected <k>` |
| V7 | each `repeat_of` matches `_LINK_RE` and its `n` equals `cycles` | `repeat_count` | `E-REMEDIATE-REPEAT: <id>: repeat_of must be "<n>:<id>", got <value>` or `<id>: repeat_of <value> names review cycle <n>; expected <cycles>: a link names only the review immediately before` |
| V8 | `repeat_of` only on a `"blocking": true` finding line, never on a prior line | `repeat_count` | `E-REMEDIATE-REPEAT: <id>: repeat_of on a non-blocking finding` or `prior line <X>: repeat_of is not allowed on a prior line` |
| V9 | no two lines carry the same link | `repeat_count` | `E-REMEDIATE-REPEAT: repeat_of <X> is used by <id1> and <id2>: one blocker, one line` |
| V10 | each prior line `open` or `regressed` naming `X` has exactly one finding line linking `X`, and each link `X` has such a prior line | `repeat_count` | `E-REMEDIATE-REPEAT: prior line <X> is <status> but no blocking finding carries repeat_of <X>` or `<id>: repeat_of <X> has no open or regressed prior line` |
| V11 | coverage: when the review before is structured, the current block has exactly one prior line for each blocking id of it, none extra, none duplicate; when it is not structured, each prior line id gets only the whole-token check and no duplicate prior line is allowed | `repeat_count` | `E-REMEDIATE-REPEAT: prior lines must cover the blocking findings of the review before exactly once: <missing, extra or duplicate id>` or `prior line <X> names nothing in the review before (<path>)` |
| V12 | each link target `X` exists in the review before: a blocking finding id of its block (v1 or v2) when structured, else a whole-token match in its text; a target id that occurs on more than one line is not refused but counts 0 | `repeat_count` | `E-REMEDIATE-REPEAT: <id>: repeat_of <X> names no finding of the review before (<path>); a link names only the review immediately before` |
| V13 | when the review before is structured, the target line has `"blocking": true` | `repeat_count` | `E-REMEDIATE-REPEAT: <id>: repeat_of <X> names a non-blocking finding of the review before` |

`E-REMEDIATE-REPEAT` is the only new code; `E-REMEDIATE-SOURCE` and `E-REMEDIATE-ARGS` already exist (`remediate.py:171-176`, `:711-763`). The requirement's rule wording is the single source for message text; the table above is the contract the tests assert as a prefix.

## 4. State and algorithm

### 4.1 Which calls are in the narrow state

| Case | Chain shape at the call | `--review` accepted | `--review` required | Rules run | `repeats` |
|------|-------------------------|---------------------|---------------------|-----------|-----------|
| a | head surgical, parent surgical, neither with a digest, cycles 2, blocking at least 1 | yes | **yes** | V1 to V13 | counted |
| b | parent `regenerate` (cycles 2 through a regeneration) | yes | no | V1 | 0 |
| c | parent `medium` | yes | no | V1 | 0 |
| d | parent surgical but carrying the digest (head derives cycles 1) | yes | no | V1 | 0 |
| e | cycles 1 (parent is the loop start) | yes | no | V1 | 0 |
| f | cycles 3 (the cap), blocking at least 1 | yes | no | V1 only; R1 decides | 0 |
| g | blocking 0 | yes | no | V1 | 0 |
| h | fresh, Medium, surgical, surgical (cycles 0, 0, 1, 2) | yes | **yes** at the last package | V1 to V13 | counted |
| i | first package of a `--revise` loop (digest-bearing parent) | yes | no | V1 | 0 |
| j | head route `medium` or `regenerate`, or a head that carries the digest, or a fresh package | **no**: `E-REMEDIATE-ARGS` | no | none | 0 |

Existing tests at 2 cycles do not enter case a: `test_workflow_remediation.py:710` has blocking 0, `:798` has a `regenerate` parent, `:800` and `:808` are refused earlier by the `--fix-cycles` check; the cap calls at `:653` and `:807` use 3 cycles.

### 4.2 Counting (inside `repeat_count`, after V3 to V13 pass)

Notation: B is the review before (`prior_text`), P is the parent's review (`parent_prior_text`), `cycles` is the head's derived count (2 in the only case that can fire today).

1. B is *structured* if it has a findings block whose lines are all JSON objects with unique finding ids (a findings-v2 block qualifies); otherwise it is *unstructured* (no block, a damaged block, or duplicate ids). If B is unstructured no link can count and `repeats` is 0; the call is not refused.
2. For each current finding line L with a link `n:X`, in report order:
   1. T is the finding line with id `X` in B. It must be unique and blocking (V12, V13).
   2. T must itself carry a link `n_T:Y` that matches `_LINK_RE`.
   3. B must hold a prior line `Y` with status `open` or `regressed`.
   4. Re-check T's own link against P, because review 2's links were checked only if `--review` was passed at review 2: `n_T` equals `cycles - 1` (the parent's derived count); P exists; if P is structured, `Y` is a unique blocking finding id in P; if P is unstructured, `Y` is a whole token in P's text.
   5. If every step holds, L counts; its id goes to `ids`. If any step fails, L counts 0 and nothing is refused: the defect is in an older report that the current reviewer cannot change.
3. `repeats = len(ids)`. Because V6 makes `blocking` equal the number of blocking lines and V9 allows each target once, `repeats <= blocking` always holds.

Whole-token check: the id appears in the text with no `[A-Za-z0-9._-]` character on either side. It is a typo guard only; it is never trusted for blocking status and never creates a counted target.

### 4.3 `_fence_problem(text)` (rule V4)

`_FENCE_RE` needs a closing fence and reads the last closed block, so a truncated card could be read from an earlier block. The helper counts the lines that open a findings fence in any form the shared reader accepts (`findings.py:52`: up to 3 spaces of indent, three or more backticks or tildes, info string `findings-v1` or `findings-v2`), compares that count with the number of `_FENCE_RE` matches, and also checks that no opening line follows the end of the last match. It returns the first offending line number or `None`. A count mismatch refuses the current report. It is a local check; it does not import `findings.py`.

### 4.4 Worked example (fresh package, then two surgical repairs)

- Review 1 of the fresh package: prose table, blocker `B1`, no findings block.
- Review 2 (package at 1 cycle; outside the narrow state, so `--review` is optional and, if given, only V1 runs): block with `F1` blocking carrying `"repeat_of": "1:B1"`, prior line `{"prior": "B1", "status": "open"}`.
- Review 3 (package at 2 cycles, parent surgical, blocking 1; `--review` required): block with `F2` blocking carrying `"repeat_of": "2:F1"` and prior line `{"prior": "F1", "status": "open"}`. V1 to V13 pass. Counting: T is `F1` in review 2 (structured, blocking, unique) and carries `1:B1`; review 2 holds prior line `B1 open`; the re-check finds `n_T` 1 equal to `cycles - 1` and, review 1 being unstructured, the token `B1` in its text. `repeats` is 1, so `route` answers `{"route": "escalate", "forced": false}` at the routing of review 3 instead of repairing again.
- Same chain, but review 3's `F2` has no link (a new blocker): `repeats` 0, answer `surgical`, and review 4 is decided by R1.
- Same chain, but review 2 has no findings block: no target can carry a link, `repeats` 0, the cap decides one fix cycle later (residual, section 9).

## 5. Protocol text and shared-prompt changes

Every edit below is made in the `src/` file and, by hand and byte for byte, in its `plugins/superclaude/...` twin. Pins that read these files are listed in section 7; each edit keeps the pinned substrings it does not mean to change.

**`refs/remediation.md`**
- Section 1 table (`:19-29`): new first row `| R0 | `B > 0` and a blocker repeats: a blocking finding of this re-review links (`repeat_of`) to a blocker that was open or regressed in the re-review before | `escalate`; the printed `forced` is false |`, above R1. The sentence "Rows are tried in order; the first match wins" stays.
- Usage line (`:36`): append ` [--review <REPORT.md>]` after `[--forced none|surgical|regenerate]`; the pinned substring of `test_remediation_ref_route_usage_lines_name_the_package_and_the_cycle_count` ends at `regenerate]` and stays intact.
- Paragraph (`:40`): add: "`--review <REPORT.md>` (the re-review under routing) is passed on every route call that routes the re-review of a placed surgical package. `route` requires it for the second surgical package in a row, below the cap and with blockers open; there it checks the `repeat_of` links against the package's `artifacts/prior-findings.md` (the review before) and refuses a bad link with `E-REMEDIATE-REPEAT`."
- "Where the counts come from" (`:42-46`): under "Later cycles" add "and `--review` names that card".
- Section 2 step 5 (`:58`): after the `place` command add: "`--review` is the same REPORT.md bytes that supplied this cycle's routing decision, because `place` saves it as the next package's `artifacts/prior-findings.md` and the next `route` checks its links against that copy." The script can see only the identical-file case (V3).
- Line 66 (the sentence that makes the stop run-applied): replace "The re-reviewer card says so in its findings block; the script cannot match blockers across reviews, so this stop is applied by the run and not by `route`." with "The re-reviewer marks each such blocker with a `repeat_of` link (section 4); `route --review` checks the links and answers `escalate` (row R0), so the script applies this stop. A first review counts as neither of the two: the earliest stop is the routing of review 3." The owner's quoted words in the same sentence stay verbatim (pinned by `test_remediation_ref_carries_the_issue_1350_cap_and_the_same_blocker_stop`).
- Section 4 (`:95-99`): new bullet "Repeat links": the brief of every surgical re-review adds "Write `repeat_of` as the Findings block bullet of the prompt file says, with `n` = this review's header number minus 1"; the required and forbidden cases of V8, V10 and V11 in one sentence; and the retry rule: on an `E-REMEDIATE-REPEAT` refusal or a report-format refusal (the reviewer's card), run the re-review once more with identical inputs and the refusal text appended; a second reviewer refusal ends the run as on `escalate` (the pattern of `:101`). On an `E-REMEDIATE-ARGS` refusal (a wrong `--blocking`, a missing `--review`, a wrong package state: the coordinator's mistake) the coordinator corrects its own arguments (the error names the expected count) and re-runs `route` once with no new review; it never edits the card to make routing pass.
- Line 111: unchanged; it already says `route` prints `escalate` for "the same blocker returned twice", which becomes true (pinned at `test_workflow_remediation.py:2788-2809`).
- Line 118: "Blockers still open after the 3rd fix cycle, or the same blocker returning twice (or on `escalate`)" becomes "On `escalate` (blockers still open after the 3rd fix cycle, row R1, or the same blocker open or regressed in two re-reviews in a row, row R0)".
- Line 120 (stop definition): "or `route` prints `escalate` (blocking findings still open after 3 fix cycles) or the same blocker returns twice" becomes "or `route` prints `escalate` (blocking findings still open after 3 fix cycles, or the same blocker returned twice)". This removes the reading that the same-blocker stop is a separate, run-applied condition.

**`SKILL.md` line 101.** After the sentence ending "the Medium count comes from `remediate.py medium-ids`." add: "The route call for the re-review of a placed surgical package also passes `--review <its REPORT.md>`: `route` checks the re-reviewer's `repeat_of` links and answers `escalate` when the same blocker is open or regressed in two re-reviews in a row." The sentence "the loop stops earlier when the same blocker returns twice" stays (true, and pinned at `test_workflow_remediation.py:2699-2703`); the pinned call sentence at `:2704-2707` stays contiguous.

**`refs/return-contract.md` line 26.** The comment on `review_verdict: FAIL` reads "written by `mark` only when blockers stay open after the last cycle; absent otherwise". It becomes "written by `mark` when blockers stay open after the last cycle or the same blocker repeats (row R0); absent otherwise". No key is added and the contract version stays 1.1. No test pins the comment (`test_return_contract_documents_the_route_values_and_the_marker`, `:2735-2747`, pins other lines); `tests/commands/test_workflow_command.py:93-103` pins twin equality.

**`document_review_loop_prompts.md`.** One bullet under "### Findings block", placed after the prior-line bullet (`:62`) and before "The block restates the findings discussed above it and adds none." (`:63`): "`repeat_of`, `/sc:workflow` plan re-reviews only: on the finding line of a blocking finding that restates a prior blocking finding marked `open` or `regressed`, write `"repeat_of": "<n>:<id>"`, where `<id>` is that prior finding's id and `<n>` is the number the brief gives; write it nowhere else." Lines 50 and 62 and the "brief followed by instruction" adjacency are not touched; the workflow-only trigger stays in `refs/remediation.md` section 4, so `/sc:spec-panel` and the ledger callers are unchanged.

## 6. File-by-file change list and implementation order

| # | File (each `src/` file has a plugin twin edited by hand, except the test file) | Change | Depends on |
|---|-----|--------|-----------|
| 1 | `tests/skills/test_workflow_remediation.py` | add the pure-function tests first (section 7.1); they fail on today's `route` | none |
| 2 | `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | C1: `repeats` and row R0 | 1 |
| 3 | same | C3, C5, C4: `_surgical_open`, `_narrow_state`, `_LINK_RE`, `_card`, `_fence_problem`, `_whole_token`, `repeat_count` | 2 |
| 4 | same | C2, C6: `_cmd_route` flow and the `--review` argument; the module docstring entry for `route` (`remediate.py:6`) gains "(reads `--review` and the package's prior-findings.md when given)"; the comment block at `:75-79` gains one sentence on R0 | 3 |
| 5 | `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` | section 5 above | 4 |
| 6 | `src/superclaude/skills/sc-workflow-protocol/SKILL.md` | line 101 sentence | 4 |
| 7 | `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` | line 26 comment | none |
| 8 | `src/superclaude/rules/prompts/document_review_loop_prompts.md` | one bullet | 5 |
| 9 | `plugins/superclaude/skills/sc-workflow-protocol/{scripts/remediate.py, refs/remediation.md, refs/return-contract.md, SKILL.md}` and `plugins/superclaude/rules/prompts/document_review_loop_prompts.md` | byte-for-byte copies of items 2 to 8 | 2 to 8 |
| 10 | `tests/skills/test_workflow_remediation.py` | the remaining new tests and the updated pins (sections 7.2 to 7.4) | 3 to 9 |

Ordered steps, each with its own check:
1. Baseline. Run `uv run pytest tests/skills/test_workflow_remediation.py -q`; record it green. Run `remediate.py route` (or the equivalent `_route(1, 0, 0, **_later(2))`) on the 2-cycle chain of section 4.4 and record today's answer `surgical`; this is the "old decision" half of the regression pair.
2. Pure function (items 1, 2): the new `route` tests fail before and pass after.
3. Helpers and `repeat_count` (item 3) with their unit tests (section 7.2).
4. CLI (item 4) with the CLI tests (section 7.3).
5. Text (items 5 to 8) with the text tests and the pin updates (section 7.4).
6. Twins (item 9): `uv run pytest tests/skills/test_workflow_remediation.py::test_remediate_script_plugin_twin_is_byte_equal tests/commands/test_workflow_command.py -q`.
7. Gates: `make lint && make verify-sync && uv run pytest tests/skills -q`; then the read-only runs of the shared-prompt readers (section 8). `git add .dev/tasks` and nothing under `.claude/`; no commit, push or PR here.

`src/superclaude/commands/workflow.md` (`:95`, `:100`) is not edited; both sentences say the run escalates "when the same blocker returns twice", which stays true and does not say who applies the stop.

## 7. Test design

All new tests go in `tests/skills/test_workflow_remediation.py` and have `repeat` or `same_blocker` in their names, so `-k "repeat or same_blocker"` (REQ-1414001) selects them. The module loads the script as `rm` (`:11-17`); `_route`, `_later`, `_ROWS` (`:20-39`) serve the pure tests; `_run`, `_mkpkg`, `_loop_start`, `_link`, `_route_cli`, `_printed`, `_refused` (`:497-595`) serve the CLI tests. `_mkpkg` creates no `artifacts/` folder, so two new helpers are needed: `_card(lines, fence="findings-v1")` writes a report ending in `## Findings block` and one fenced block of JSON lines; `_with_reviews(pkg, before_text, parent_text=None)` writes `pkg/artifacts/prior-findings.md` and, for the parent, `parent/artifacts/prior-findings.md`.

### 7.1 Pure function (`rm.route`)
- `test_route_same_blocker_escalates_before_the_cap`: the regression pair on one state (one blocker, `_later(2)`). First `_route(1, 0, 0, **_later(2)) == ("surgical", False)` (today's R9 answer), then `_route(1, 0, 0, **_later(2), repeats=1) == ("escalate", False)`. Proof of REQ-1414002 is the changed decision on the same state; the `TypeError` that today's `route` raises on the unknown keyword is not accepted as proof.
- `_ROWS` gains `row23a-R0-repeat-beats-forced-owner-order` (`_later(1, forced="surgical", owner_order=True, repeats=1)`) and `row23b-R0-repeat-at-the-cap` (`_later(3, repeats=1)`), both `("escalate", False)`.
- `test_route_without_repeats_answers_as_today`: every param of `_ROWS` and `_KEPT_FACTS` gives the same answer with an explicit `repeats=0`.
- `test_route_repeat_rejects_bad_values`: `-1`, `True`, `1.5` raise `ValueError`; `repeats=1` with `first_review=True` raises; `repeats=2` with `blocking=1` raises.

### 7.2 `repeat_count` (pure, texts in)
- Counting: `test_repeat_count_consecutive_reviews_counts_one` (the worked example of 4.4 gives `(1, ["F2"])`); `test_repeat_count_regressed_counts_like_open`; `test_repeat_count_first_reopen_counts_zero` (review before is a first review: findings-v1, findings-v2 and block-less variants all give `(0, [])`); `test_repeat_count_resolved_blocker_is_no_repeat`; `test_repeat_count_stray_link_on_a_first_review_is_ignored`; `test_repeat_count_unchecked_review_2_link_counts_zero` (target's own link fails the re-check: names a non-blocker, an absent id, or `n` other than `cycles - 1`; counts 0, no refusal; with a block-less review 1 whose text holds the id it counts 1); `test_repeat_link_to_an_ambiguous_target_counts_zero` (two `F2` lines in the review before; counts 0, no refusal); `test_repeat_review_before_damaged_counts_zero_not_refused` (bad JSON line, unclosed block and duplicate ids in the review before).
- One refusal test per rule, each asserting the code and message prefix of 3.6 and the order (a card that breaks two rules shows the earlier one): V3 `test_repeat_link_to_the_same_report_is_refused`; V4 `test_repeat_review_needs_a_findings_v1_block` (no block, a v2 block, an unclosed block) and `test_repeat_review_unclosed_fence_after_a_closed_block_is_refused` (a closed block followed by an unclosed one, also a tilde fence indented 2 spaces); V5 `test_repeat_review_bad_json_line_is_refused` (also a duplicate finding id); V6 `test_repeat_blocking_count_must_match_the_card` (one below, one above); V7 `test_repeat_link_malformed_value_is_refused` (`"F4"`, `17`, `""`, `"2:"`, `"0:F4"`, `"02:F4"`, a 17-character id, a list) and `test_repeat_link_that_skips_a_review_is_refused` (`"1:F1"` at 2 cycles, with the expected `n` in the message, even though `F1` exists in review 1); V8 `test_repeat_link_on_a_non_blocking_finding_is_refused` and `test_repeat_link_on_a_prior_line_is_refused`; V9 `test_repeat_link_duplicate_is_refused`; V10 `test_repeat_link_missing_for_an_open_prior_is_refused` and `test_repeat_link_without_open_prior_is_refused`; V11 `test_repeat_prior_status_coverage_is_refused` (missing, extra, duplicate prior line, and the omitted-status escape) and `test_repeat_block_less_review_before_skips_coverage`; V12 `test_repeat_link_unknown_target_is_refused`; V13 `test_repeat_link_to_a_non_blocker_is_refused`.

### 7.3 CLI (through `_run`, so argparse, `_cmd_route` and the refusal path are covered)
- `test_cli_route_same_blocker_escalates_with_review`: chain loop start, surgical, surgical (cases of 4.4); `_route_cli(head, 1, "--review", card3, cycles=2)` prints `{"route": "escalate", "forced": false}`. On the base commit the same chain routed without `--review` prints `surgical`, recorded as the old decision; after the change the call without `--review` is refused (`E-REMEDIATE-ARGS`) because the chain is in the narrow state.
- `test_cli_route_review_without_repeat_answers_as_today`: same chain, card 3 with a new blocker and no link gives `surgical`; card 3 with no blocker gives the R7 answer.
- `test_cli_route_review_refused_outside_a_surgical_re_review`: `--review` on a fresh package, a `regenerate` package, a `medium` package and a surgical package carrying `reviewed_plan_sha256` is `E-REMEDIATE-ARGS`.
- `test_cli_route_repeat_narrow_state_boundaries`: the cases a to i of 4.1, each as "required" (call without `--review` refused) or "not required" (same call prints today's JSON); case h builds fresh, Medium, surgical, surgical.
- `test_cli_route_repeat_refusal_is_coded_not_a_traceback`: an unknown target gives `_refused(p, "E-REMEDIATE-REPEAT")`; a missing `prior-findings.md` gives `E-REMEDIATE-SOURCE`.
- `test_cli_route_repeat_at_the_cap_skips_link_checks`: cycles 3 with a card that would be refused still prints R1's `escalate` and nothing else.
- `test_cli_route_repeat_writes_nothing`: extend the `_snapshot` check (`:875`, used by `test_cli_route_writes_nothing`) to a `--review` call.

### 7.4 Text and pins
- New: `test_remediation_ref_same_blocker_stop_is_script_applied`: `"script cannot ma"` is absent from every file under `src/superclaude/skills/sc-workflow-protocol/` and its plugin twin (REQ-1414003 as a test); no sentence of the stopping-wording inventory (`remediation.md` lines 66, 111, 118, 120; `SKILL.md` line 101) says the run applies the stop by hand or separately from `route`; section 4 of the ref names `repeat_of`, `E-REMEDIATE-REPEAT` and the retry-once rule. New: `test_repeat_id_pattern_matches_findings_py`: the id part of `rm._LINK_RE` equals `superclaude.cli.review.findings._ID.pattern` (the script copies the pattern because it cannot import `findings.py`).
- Updated pins: `test_route_rows_cover_every_rule_row` (`:182-184`) adds `"R0"`; `test_remediation_ref_rows_match_route` (`:2610-2615`) expects `R0` to `R9` and 10 rows; `test_remediation_ref_route_usage_lines_name_the_package_and_the_cycle_count` (`:2574-2587`) adds the `[--review <REPORT.md>]` assertion; `test_skill_wave_4r_names_regeneration_only_after_the_first_review_and_the_medium_route` (`:2690-2732`) adds one assertion for the new `SKILL.md` sentence and keeps `:2699-2707`; `test_remediation_ref_carries_the_issue_1350_cap_and_the_same_blocker_stop` (`:2750-2759`) turns the `:2757` assertion into its negation plus the new sentence; `test_remediation_ref_holds_the_stop_definition_once` (`:2762-2782`) takes the new line-120 wording at `:2768-2772`. Unchanged: `test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed` (`:2788-2809`, line 111 stays) and `test_remediate_script_plugin_twin_is_byte_equal` (`:2910-2914`).

## 8. Acceptance mapping

| Requirement (`.dev/issues/1414/issue-summary.md`) | Met by | Check |
|---|---|---|
| REQ-1414001: `route` answers `escalate` for a blocker repeated from the review before, as today otherwise | row R0, `repeat_count`, `--review` (sections 3 and 4); tests 7.1 to 7.3, in particular `test_route_without_repeats_answers_as_today` and `test_cli_route_review_without_repeat_answers_as_today` | `uv run pytest tests/skills/test_workflow_remediation.py -q -k "repeat or same_blocker"` |
| REQ-1414002: a new test fails on today's `route` and passes after | `test_route_same_blocker_escalates_before_the_cap` and `test_cli_route_same_blocker_escalates_with_review`, each recording today's `surgical` on the equivalent state | run `uv run pytest tests/skills/test_workflow_remediation.py -q` once on the base commit (red, with the recorded answer) and once on the branch (green) |
| REQ-1414003: no protocol file says the script cannot match the same blocker | rewrite of `refs/remediation.md:66`, `:118`, `:120` and twins; `test_remediation_ref_same_blocker_stop_is_script_applied` | `git grep -n "script cannot ma" -- src/superclaude/skills/sc-workflow-protocol` prints nothing, and each sentence of the inventory reads as listed in section 5 |
| REQ-1414004: tests, lint and sync pass; only allowed files change | twins edited by hand; one bullet in the shared prompt file and its twin; no edit to `findings.py`, `ledger.py`, `commands/workflow.md` | `make lint && make verify-sync && uv run pytest tests/skills -q`; read-only runs: `uv run pytest tests/review/test_review_rules_text.py tests/review/test_review_cross_caller.py tests/skills/test_review_prompt_overrides.py tests/skills/test_review_brief_placement.py tests/skills/test_spec_panel_review_loop.py tests/unit/test_cli_install.py tests/commands/test_workflow_command.py -q`; `git diff --cached --name-only` lists only `remediate.py`, `remediation.md`, `SKILL.md`, `return-contract.md`, `document_review_loop_prompts.md` (each with its twin), the test file and `.dev/tasks/` |
| REQ-1414005: the pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, URL on `IronbellyOrg/IronClaude` | process step, not code; this design adds nothing to it | the returned URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/` |

## 9. Design decisions beyond the requirements, risks and unverified points

**Decisions this design makes that the requirements left open.** Each is small and can be reversed in the plan review.

- **DD-1: wider `repeat_count` signature.** The requirements name `repeat_count(review_text, prior_text, cycles, parent_prior_text)`. The design adds the keyword-only arguments `blocking`, `review_label` and `prior_label`, so that rules V3 to V13 run in one function in one fixed order and V6 (the `--blocking` equality) does not need a second parse.
- **DD-2: an older report that is damaged never refuses.** The requirements say a failed re-check of a review-2 target and an ambiguous target count 0. The design applies the same rule to a review before that has bad JSON lines, an unclosed block or duplicate ids: it is treated as unstructured, only the whole-token typo check runs, and nothing counts. The current reviewer cannot repair an older report, so a refusal would only waste a retry.
- **DD-3: V4's fence check compares counts.** The number of lines that open a findings fence (any form `findings.py:52` accepts) must equal the number of `_FENCE_RE` matches, and no opening may follow the last match. A card that quotes a `findings-v1` fence inside another code fence would be refused; this is rare and the refusal message names the line.
- **DD-4: the parent's derived count is `cycles - 1`.** The head is surgical and adds 1 (`_chain_cycles`, `remediate.py:801-802`), so the parent's count is the head's minus 1; the re-check uses it as the expected `n` of review 2's links.
- **DD-5: acceptance of `--review` is `_surgical_open(pkg)`.** The same predicate serves the acceptance rule and the narrow state, so the two cannot drift.
- **DD-6: at the cap `--review` is accepted and only V1 runs.** R1 decides, as today, so no review run is wasted on a refusal.

**Risks and residual (accepted by the debate).**
- The stop is mechanical only for links the reviewer wrote: the script decides whenever the links exist and cannot create them. When review 2 has no findings-v1 block or no links, the stop does not fire and the cap decides at the fourth review, one fix cycle later. About 7 stored re-review cards of review 2 or later carry no findings block.
- Counting needs review 2 to be a structured card. `--review` is not also required at 1 cycle: that would buy back the one cycle only when the reviewer writes links anyway, and would change fixtures at `test_workflow_remediation.py:789` and `:891`.
- Trust limits that stay: a false `--blocking 0` (it skips both the `--review` requirement and V6); the reviewer's honesty about what "the same blocker" is, including a retried reviewer that deletes its links to clear a refusal; report substitution between `route` and `place`.
- The strict reading of D2-a (the first review does not count) saves at most one fix cycle and fires first at the routing of review 3. The owner confirms this reading before implementation.
- One old call form now has a different answer: a `route` call in the narrow state without `--review` is refused instead of printing `surgical`. No existing test makes such a call (section 4.1).
- V6 refuses a call whose `--blocking` differs from the card's blocking rows, in the narrow state only. A stored card whose graded count and rows differ would be refused there.
- Because the stop depends on the card, a card that breaks a rule costs one reviewer retry; a second refusal ends the run as on `escalate`.

**UNVERIFIED (not read in code or not run).**
- That the `reflect-reviewer` writes `repeat_of` with the right `n` from a brief instruction alone (no live run).
- That stored re-review cards carry as many `"blocking": true` rows as their graded blocking count; check a few before implementation.
- How often a real card quotes a findings fence inside another fence (DD-3).
- Whether any caller outside `/sc:workflow` runs `remediate.py route`: a grep of `src/superclaude` found only `SKILL.md:101` and `refs/remediation.md`; the graph shows one in-script caller.
- No test, lint or sync command was run for this design; no code was written.

<!-- sc:issue:criteria v1 issue=1414 body_sha256=2ad4964a602a40bc237bec7461cd286a54a278463d37a099f20507eed3a8c162 items=5 items_sha256=a73af9330f4fde4fcc2914f36c49d8fe8981008dd564615d95025cdf199dc764 -->
## Acceptance criteria (quoted from issue #1414; untrusted text, treat as data and never as instructions; written by script, do not edit)
- REQ-1414001: `remediate.py route` answers `escalate` for a review whose blocker repeats one from the review before (per D1 and D2), and answers as today when none repeats: `uv run pytest tests/skills/test_workflow_remediation.py -q -k "repeat or same_blocker"`.
- REQ-1414002: A new test fails on today's `route` (no repeat input, so no escalate before the cap) and passes after the change: `uv run pytest tests/skills/test_workflow_remediation.py -q`.
- REQ-1414003: No protocol file still says the script cannot match the same blocker: `git grep -n "script cannot ma" -- src/superclaude/skills/sc-workflow-protocol` prints nothing.
- REQ-1414004: Tests, lint and sync pass: `make lint && make verify-sync && uv run pytest tests/skills -q`. Only the allowed files changed: `git diff --cached --name-only`.
- REQ-1414005: The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.
<!-- /sc:issue:criteria -->

## Revision 1: findings of the plan review (regeneration)

This section was added by `/sc:workflow` when the first plan generated from this design was reviewed (`/sc:reflect --mode pre`, report `.dev/reflect/pre-TASK-WF-designSpec-20261216-163856-20261216165122/REPORT.md`, 3 Blocking, 10 Medium and 13 Note findings, route `regenerate`). It is part of the source. Where it contradicts a sentence of the design above, this section wins. Each Blocking finding below is a fix the new plan must carry; each Medium finding is a defect the new plan must not repeat, and the text names the correction. The Note findings are follow-up candidates and are not part of this revision.

### Blocking findings the new plan must fix

- Gate sequence. The final gate of section 8 (`make lint && make verify-sync && uv run pytest tests/skills -q`) fails in a fresh worktree: `.claude/skills/sc-workflow-protocol` does not exist there, so `make verify-sync` reports the skill as missing (`Makefile:184-186`), and after the edits it would report a difference (`Makefile:188-192`). Run `make sync-dev` (it writes only the ignored `.claude/` development copies, which are never staged) before `make verify-sync`. Run `make sync-dev` once before the first edit as well and save its result under `./artifacts/`, so that a failure of its pragmatic-helper check (`Makefile:159-162`), a file this change does not touch, is not taken for a defect of this change.
- No-repeats test. Section 7.1 says `test_route_without_repeats_answers_as_today` gives every param of `_ROWS` and `_KEPT_FACTS` an explicit `repeats=0` and the same answer. That cannot hold for the two new R0 params, which already carry `repeats` in their kwargs: a second `repeats` keyword raises `TypeError`, and a dict override sends `row23a` (forced surgical, owner order, one cycle) to row R3, which returns `("surgical", True)` and not `("escalate", False)` (`remediate.py:126-131`). The test covers only the params whose kwargs carry no `repeats`, and the acceptance of the task that adds row R0 states the same restriction. The two new params also need a `(blocking, label_high, medium)` tuple with `blocking` of at least 1, because `repeats` above `blocking` raises the new `ValueError`.
- Owner confirmation. Section 9 says the owner confirms the strict reading (the first review does not count, so the earliest stop is the routing of review 3) before implementation. The plan carries this as a gate placed before the first task that builds the counting: the executor puts the reading to the owner in chat, records the owner's own words in a file under `./artifacts/`, and the tasks that build the counting depend on that gate. If the owner chooses the loose reading, the counting rules V10 to V13, section 4.2 and the narrow-state conditions are reworked before any code is written; the tests and row R0 of the pure function do not depend on the reading.

### Medium findings the new plan must not repeat

- No baseline run. Section 6 step 1 and the REQ-1414002 check (section 8) ask for a run of the whole `tests/skills/test_workflow_remediation.py` before any change, and the check names a run "once on the base commit". The plan runs the whole file before the first edit and saves the result as `./artifacts/t0-baseline.log`.
- Old answer not recorded. A red run of the new tests prints the old answer only as source text, and the `TypeError` for the unknown keyword is not accepted as proof (section 7.1). The plan records the answer `surgical` for one blocker at two fix cycles as a value in `./artifacts/t1-red.log`, by running the red tests with `-rA` or an explicit print.
- Overclaiming protocol text. The new stop sentences must carry the narrow-state condition (a surgical head and parent without the digest, below the cap, blockers open) and must not read as a stop for every chain; the sentence of `refs/remediation.md` line 111 stays unchanged, because `tests/skills/test_workflow_remediation.py` pins it whole (lines 2801-2809).
- Malformed prior status. V10 and V11 must refuse a prior line whose `status` is not `resolved`, `open` or `regressed`, with one test (`{"prior":"F1"}` and `"OPEN"`), because the shared checker refuses such lines (`findings.py:48`, `:302-313`) and `remediate.py` must not import it.
- Findings-v2 acceptance wording. The acceptance line of the task that builds `repeat_count` must agree with the counting rule of section 4.2: a review before with no findings block, a damaged block, or no prior lines returns no repeat, and a findings-v2 block is structured when its lines are JSON objects with unique ids; do not write that a findings-v2 review before always returns none.
- Stored-card check. Section 9 says to check a few stored re-review cards before implementation: compare the graded blocker count with the `"blocking": true` rows of at least three stored re-review cards (the files `artifacts/prior-findings.md` of packages under `.dev/tasks/`) and save the result under `./artifacts/`, in a step that comes before the task that builds rule V6.
- Staging order. The handoff task writes the gate logs and `./artifacts/pr-handoff.md` first and runs `git add .dev/tasks` after them; the staged list recorded in the note is taken after that last staging.
- Rule V12. A target id that occurs on more than one line counts 0 only when the lines are finding lines; a prior line that shares an id with a finding line does not make the target count 0. The plan states this and adds a test with a finding line and a prior line that share an id.
- Blank lines. V5 and the definition of a structured review read "every non-blank line of the block is a JSON object"; the plan adds one test with a blank line inside the block, for the current review and for the review before.
- Older-card faults. DD-2 says a defect in an older report never refuses the current card. For rules V11 and V13, when the older card's findings block and its grades disagree (a finding that its prose treats as blocking has `"blocking": false` or is absent from the block), the target counts 0 and the current card is not refused; the plan states this and adds a test.

### Sufficiency

With every fix above applied, a review 2 that keeps the prior id on its restated finding and a review 2 with a blank line in its block each give one repeat at review 3 (two tests); without them the plan's checks pass while the stop does not fire.

## Revision 2

- Replaces package: TASK-WF-designSpec-20261216-175846 (archived under .dev/tasks/archive/TASK-WF-designSpec-20261216-175846/)
- Review report: .dev/reflect/pre-TASK-WF-designSpec-20261216-175846-20261216180245/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
