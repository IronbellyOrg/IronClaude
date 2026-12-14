# Variant 1: design spec for issue 1319

Persona: architect (maintainability and extension scaffolding). Every `file:line` below was read from disk in this run; anything not read is marked UNVERIFIED. Paths are relative to the repository root. `REM` = `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; `REF` = `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`.

Design principle of this variant: **the review state is lineage, not memory.** Whether a review is "first" and whether the Medium pass was used are read by `route` itself from the contract of the package under review (keys that `place` and `mark` already write or carry), so a resumed run, a `--revise` run or a forgetful coordinator cannot reopen a regeneration or repeat the Medium pass. Only the per-run blocker-cycle count stays a caller input, because the 2-cycle cap belongs to one review loop.

## 1. Route model

### 1.1 Signature (Python) and CLI

```python
ROUTES = ("none", "surgical", "regenerate")          # values --forced accepts (unchanged)
PRINTED_ROUTES = ROUTES + ("medium", "escalate")     # every value route can print
MAX_FIX_CYCLES = 2                                   # replaces REGEN_CAP

def route(blocking, label_high, medium, *, first_review, cycles=0,
          medium_pass_used=False, forced=None, owner_order=False):
    """Return (route, forced). Rows R1-R11, first match wins; REF section 1 holds the same table."""
    # validation: counts and cycles non-negative ints (bool refused); first_review,
    # medium_pass_used, owner_order bools; cycles <= MAX_FIX_CYCLES; forced in ROUTES or None;
    # first_review with cycles > 0 or medium_pass_used -> ValueError (inconsistent state)
    if blocking and cycles >= MAX_FIX_CYCLES: return "escalate", False            # R1
    if forced is not None and owner_order: return forced, True                    # R2
    if first_review and blocking > 6: return "regenerate", False                  # R3
    if forced == "regenerate" and not first_review: forced = None                 # R4
    if forced is not None: return forced, True                                    # R5
    if blocking == 0:
        if medium == 0: return "none", False                                      # R6
        if first_review and medium >= 10: return "regenerate", False              # R7
        return ("none" if medium_pass_used else "medium"), False                  # R9 / R8
    if first_review and (blocking >= 4 or label_high >= 6 or medium >= 10):
        return "regenerate", False                                                # R10
    return "surgical", False                                                      # R11
```

`first_review` is keyword-only and required: every old positional call (`REM:126-134`) fails loudly instead of silently getting first-review behaviour. `regenerated_already` and `regenerations` leave `route` (today `REM:71-79`).

CLI (replaces `REM:1318-1334`):

```text
REM route --blocking <B> --label-high <H> --medium <M> --package <dir> --cycles <n> [--owner-order] [--forced none|surgical|regenerate]
```

- `--package <dir>` (required): the package under review. `_cmd_route` reads its `return-contract.yaml` through a new `_read_lineage(contract)` (the generalisation of `_read_regenerations`, `REM:587-608`): `first_review` = the contract has no `remediation_route` key (also true when the contract does not exist yet, which is the normal state before Wave 5, `SKILL.md:109`); `medium_pass_used` = the contract has `medium_pass: used`. A malformed value (a `remediation_route` other than `surgical|regenerate|medium`, a `medium_pass` other than `used`, a duplicated key) refuses with `E-REMEDIATE-CONTRACT`; a package path that is not a real directory refuses with `E-REMEDIATE-SOURCE`. `route` still writes nothing.
- `--cycles <n>` (required, 0 to 2): blocker fix cycles this run already used. A surgical blocker pass and a regeneration each count one; the Medium pass counts none.
- `--forced`, `--owner-order`: unchanged choices. `--regenerated-already` and `--regenerations` are removed.
- Printed: `{"route": <one of PRINTED_ROUTES>, "forced": <bool>}`, the same JSON shape as today (`REM:135`), so the CLI tests that compare whole dicts keep their form.

### 1.2 Truth table

F = first review (no `remediation_route` on the package), C = `--cycles`, U = `medium_pass_used`. "any" = not consulted.

| # | Situation | F | C | U | B | H | M | forced / owner | Printed | Row |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | first review, clean | y | 0 | n | 0 | any | 0 | - | `none`, false | R6 |
| 2 | first review, few Medium | y | 0 | n | 0 | 20 | 3 | - | `medium`, false | R8 |
| 3 | first review, 0 blockers, 10+ Medium | y | 0 | n | 0 | any | 10 | - | `regenerate`, false | R7 |
| 4 | first review, small | y | 0 | n | 3 | 5 | 9 | - | `surgical`, false | R11 |
| 5 | first review, B 4-6 or H 6+ or M 10+ | y | 0 | n | 4 / 1 / 1 | 0 / 6 / 0 | 0 / 0 / 10 | - | `regenerate`, false | R10 |
| 6 | first review, more than six | y | 0 | n | 7 | any | any | - | `regenerate`, false | R3 |
| 7 | more than six, forced, no owner order | y | 0 | n | 7 | any | any | surgical | `regenerate`, false | R3 |
| 8 | more than six, owner order | y | 0 | n | 7 | any | any | surgical + owner | `surgical`, true | R2 |
| 9 | later review after a surgical cycle | n | 1 | n | 7 | 9 | 12 | - | `surgical`, false | R11 |
| 10 | later review after a regeneration | n | 1 | n | 7 | any | any | - | `surgical`, false | R11 |
| 11 | later review, 0 blockers, any Medium | n | 1 | n | 0 | any | 10 | - | `medium`, false | R8 |
| 12 | later review, clean | n | 1 | n | 0 | any | 0 | - | `none`, false | R6 |
| 13 | Medium pass already used | n | 0-2 | y | 0 | any | 4 | - | `none`, false | R9 |
| 14 | final review finds a blocker, cycles left | n | 1 | y | 2 | any | any | - | `surgical`, false | R11 |
| 15 | blockers at the cap (any review) | n | 2 | any | 1+ | any | any | any, even owner | `escalate`, false | R1 |
| 16 | 0 blockers at the cap, Medium | n | 2 | n | 0 | any | 5 | - | `medium`, false | R8 |
| 17 | forced regenerate at a later review | n | 1 | n | 3 | any | any | regenerate | `surgical`, false | R4 then R11 |
| 18 | forced regenerate, owner order, later | n | 1 | n | 3 | any | any | regenerate + owner | `regenerate`, true | R2 |
| 19 | forced none (`--remediate none`) | any | <2 | any | any | any | any | none | `none`, true | R5 |
| 20 | forced surgical, later review | n | 1 | n | 5 | any | any | surgical | `surgical`, true | R5 |
| 21 | inconsistent input | y | 1, or U = y | | | | | | `ValueError` / exit 1 | validation |
| 22 | old package, `regenerations: 3`, `remediation_route: regenerate` | n | 0 | n | 9 | any | any | - | `surgical`, false | R11 |

Decisions in the table, each with the rejected alternative:

- **`REGEN_CAP` is removed** (`REM:66-68`). A regeneration needs F, and every regenerated package carries `remediation_route: regenerate` (`REM:650-652`), so a lineage regenerates at most once without an owner order; a counter cap of 3 can never be reached. Rejected: keep it as a guard; it would be dead code with a pinned constant that misleads (`tests/skills/test_workflow_remediation.py:116-117`).
- **The `regenerations` key stays, audit only.** `mark` keeps writing it (`REM:653-665`) and `place` keeps carrying it (`REM:734-736`, `:762`), so existing contracts and the ten `mark`/`place` counter tests stay valid; `route` no longer reads it. Rejected: delete the writers; it churns about ten passing tests for no behaviour.
- **The cap moves into `route` (R1).** Today the cap lives only in prose (`REF:57`). R1 runs before every forced row, including an owner order, because S3 forbids a fourth review (`src/superclaude/output-styles/pragmatic.md:320`). Rejected: let an owner order buy a fourth review; an owner who wants more repair re-runs with `--revise`, which starts a new loop at C = 0.
- **A regeneration counts as a fix cycle.** Otherwise review 1, regenerate, review 2, two surgical cycles, review 4 breaks "never a fourth review" (`pragmatic.md:320`). Rejected: reset C after a regeneration. Open question Q1.
- **`owner_order` keeps its meaning** (`REM:85-86`): with `forced` it wins over every row except the cap, including a forced `regenerate` at a later review (row 18). Without an owner order a forced `regenerate` at a later review is dropped and printed `forced: false` (R4), the same way today's more-than-six rule prints false (`REM:100-101`). Open question Q2.

## 2. State

| Fact | Source of truth | Writer | Read by |
|---|---|---|---|
| Is this the first review? | `remediation_route` absent from the contract of the package under review | `place` (`surgical` or `medium`), `mark --route regenerate` (`regenerate`) | `route --package` |
| Was a regeneration run? | `remediation_route: regenerate` on the package, or any later package (it then has `surgical`/`medium`): either way F is false | as above | `route --package` |
| Was the Medium pass used? | new additive key `medium_pass: used` | `place --pass medium` sets it; `place --pass blocker` and the regenerate link of `mark` carry it forward | `route --package` |
| Blocker cycles used in this run | caller count, passed as `--cycles` | the coordinator, after each surgical blocker pass or regeneration | `route` R1; final `mark --fix-cycles <n>` |
| Final verdict | `review_verdict`, `open_blockers`, `fix_cycles`, `reviewed_plan_sha256` | `mark` only (unchanged, `REF:88`) | `gate`, `/sc:implement` |

New and changed flags and keys:

- `route`: `--package` (new, required), `--cycles` (new, required); `--regenerated-already`, `--regenerations` removed.
- `place`: `--pass blocker|medium` (new, default `blocker`). `blocker` writes `remediation_route: surgical` exactly as today (`REM:758-763`); `medium` writes `remediation_route: medium` and `medium_pass: used`. Both carry `regenerations` and `medium_pass` from the old contract through one `LINEAGE_KEYS = ("regenerations", "medium_pass")` loop, so a future lineage key is added in one place. The revision log gains a `- pass: <blocker|medium>` line.
- `mark`: no new flag. Its regenerate link (`REM:644-665`) carries `medium_pass` from the superseded package with the same archive-then-to-do lookup it already uses for `regenerations`. `mark` stays the one writer of verdict keys; `medium_pass` and `remediation_route` are lineage keys, written by the same two writers as today.
- `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:20` becomes `remediation_route: surgical | regenerate | medium`; a new line documents `medium_pass: used`; the `regenerations` comment (`:27`) says "audit only; `route` does not read it".

Packages written before this change: a contract without `medium_pass` reads as unused; a contract without `remediation_route` reads as a first review; one with `regenerations: 3` and `remediation_route: regenerate` routes surgically (row 22). `gate` reads only `review_verdict`, `open_blockers` and `reviewed_plan_sha256` (`REM:1019-1022`), so it is unaffected. No other skill reads the workflow `remediation_route`: the reflect and troubleshoot `remediation_route` fields are separate contracts with the value `plan` (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:382`, `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:81`).

Rejected: (a) a per-run `--review-number` from the coordinator; it is lost on resume and trusts the coordinator's memory, which is the failure the issue describes. (b) `route` reading `--cycles` from the contract too; a `--revise` run must start a new loop, and the contract would carry the old loop's count.

## 3. Wave 4R sequencing

1. **First review** (Wave 4, or the given report under `--revise`). Run `REM route ... --package <pkg> --cycles 0`.
2. **`none`**: go to step 9.
3. **`regenerate`** (first review only): REF section 5 as today; then the link `mark` (`REF:83`); C += 1; review the new package (Wave 4); route it with `--cycles C`. Its contract now has `remediation_route: regenerate`, so it can only print `none`, `medium`, `surgical` or `escalate`.
4. **`surgical`** (blocker pass): `reserve`, `prepare`, reviser with the **blocker brief** (blocking ids only), Wave 3 gate on the copy, `archive`, `place --pass blocker`, re-review (REF section 4), C += 1, route the re-review with `--package <placed> --cycles C`. Repeat while the route is `surgical`.
5. **`escalate`**: blockers open at C = 2. Final `mark --review-fail --open-blockers <ids> --fix-cycles 2 --review-digest`; a session with a user reports; a worker applies the stop definition (step 10).
6. **`medium`** (only reachable with B = 0, so the blocker process has finished and its last review showed no blocker): `reserve`, `prepare`, reviser with the **Medium brief** (Medium ids only), Wave 3 gate on the copy, `archive`, `place --pass medium`. C is not changed. `fix_cycles` is not touched. On a gate failure or a failed `place`, the same `release` / `restore` undo as the surgical route (`REF:53`).
7. **Final review** (exactly one): `reflect-reviewer`, read-only, with the Medium final-review brief (section 4). Route it with `--package <placed> --cycles C`; the placed contract has `medium_pass: used`, so the route is `none` (R9), `surgical` (R11, a new blocker with cycles left) or `escalate` (R1).
8. **A blocker in the final review**: step 4 with the remaining budget (2 - C cycles). Its re-review can never print `medium` again (U carries forward), so the loop ends at `none` or `escalate`. Medium findings of the final review, and of any later review, are listed as follow-up candidates and are not repaired.
9. **Mark once**: `mark --package <final pkg> --fix-cycles C --review-digest` (plus the repeated link flags on the regenerate route, `REF:90`). `gate` then compares `reviewed_plan_sha256` with the plan the last review saw, so the plan published is the plan the final review read.
10. **Unattended / worker stop**: the stop definition (`REF:93`) changes its trigger to "the plan gate refuses, or `route` prints `escalate` (blocking findings still open after 2 fix cycles)". A worker never asks about Medium findings; it records them (`pragmatic.md:323`, "only records the list").

Use of each subcommand in the Medium pass: `reserve`, `prepare`, `archive`, `release`, `restore` unchanged; `place --pass medium`; `mark` not called until step 9; `gate` unchanged.

## 4. Reviser design

One agent, two briefs, same allowlist. Rejected: a second agent (`workflow-medium-reviser`); it doubles the pinned allowlist, the byte-pinned plugin twin and the SKILL statement that only two Wave 4R sub-agents exist (`SKILL.md:117`).

`src/superclaude/agents/workflow-reviser.md` changes (frontmatter `tools: Read, Edit, Grep, Glob` at `:5` untouched):

- `:3` description, new text: "Restricted reviser for sc:workflow Wave 4R surgical remediation. Repairs only the finding ids its brief names (the blocking findings of a blocker pass, or the Medium findings of the one Medium pass) on a private copy of a plan, one finding per Edit call, and returns a fixmap-v1 block. Carries a Read/Edit/Grep/Glob allowlist (no Bash/Write/Task/MCP) so an instruction hidden in the untrusted review report cannot run commands."
- `:15`: "Never auto-activates; always invoked with a brief that names the pass (`blocker` or `medium`), the copy path, the review report and the finding ids."
- `:19` Role: "Repair the findings whose ids the brief names, on the copy path given in the brief and nowhere else. A blocker-pass brief names blocking ids only; a Medium-pass brief names Medium ids only and is given only when no blocking finding is open."
- `:30` Method 2: "Prefer deleting or narrowing text. Cite the finding id on every addition. Leave every finding the brief does not name alone: Note findings always, Medium findings in a blocker pass. If the brief names ids of both kinds, edit nothing and reject every id with the reason `mixed brief`."
- `:35` Output: "one line per id in the brief" replaces "one line per blocking id".

REF section 3 changes:

- `:66` gains a pass split: "Blocker pass: the REVISE prompt ... `{{IDS}}` is the blocking finding ids only" (unchanged text). "Medium pass: the REVISE prompt is not used, because it says to leave Medium findings alone (`src/superclaude/rules/prompts/document_review_loop_prompts.md:54`); use this brief: 'Medium pass. Repair only the Medium findings {{IDS}} in the candidate {{CANDIDATE}}; no blocking finding is open. Prefer deleting or narrowing text when the requirements are still met. Add no rule, mechanism or section that a listed finding does not call for, and cite the finding id on every addition. Report the bytes added and deleted per finding id. End your output with the fixmap-v1 block, one line per listed id, applied or rejected with one sentence of reason (a rejected reason starts with declined <id>). Leave Note findings and every unlisted finding alone. Return the candidate once and do not award yourself a PASS.'"
- New check after the reviser returns, beside the digest check of `:63`: "every `fixmap-v1` id is in the brief's id set and every brief id has one line; otherwise `release` and escalate." This is what keeps blocking and Medium ids apart mechanically: the Medium brief is only written when the route is `medium` (B = 0), and the fix map is checked against the brief.
- REF section 4 gains the **Medium final-review brief**: candidate = the placed plan, baseline = the archived plan, coordinator-supplied `diff -w` as today (`REF:73`); scope = the hunks the Medium pass changed; there is no prior blocker list; every finding is graded by the review severity rule; the report's first line is `review: final` (this overrides the RE-REVIEW header rule for this one review, see risk K4). The old Medium ids are not re-graded, so "Medium and Note findings are not rechecked in later rounds" (`pragmatic.md:319`) stays true; a botched Medium fix shows up as a new finding on a changed hunk.

Plugin mirror: `plugins/superclaude/agents/workflow-reviser.md` is byte-compared by `tests/agents/test_workflow_reviser_readonly.py:52-55`. `make sync-dev` writes only the project dev copy, not `plugins/` (`Makefile:108-167`), so the twin is refreshed by a byte copy from `src/` (which tool, if any, owns `plugins/` is UNVERIFIED; see Q5). The four existing tests of that file pass unchanged; one test is added (section 7).

Runtime note: the docs say the SubagentStart hook injects `pragmatic-helper.md`, which does not carry S1-S5 (`docs/developer-guide/review-severity-rule.md:57`), and a grep of `src/superclaude/output-styles/` for "reviser brief" hits only `pragmatic.md`. Whether the installed hook sends more is UNVERIFIED; the design is safe either way, because the new S2 names the Medium-pass exception.

## 5. Shared wording

Constraint: canonical S2 must keep its opening (`tests/skills/test_review_severity_rule.py:69-75`), the substrings "never starts a fix pass", "Medium and Note findings are not rechecked in later rounds" and "Only blocking findings produce FAIL." (`tests/skills/test_implement_severity_static.py:508-511`, unchanged), and be copied verbatim into the eleven files (`test_review_severity_rule.py:181-204`). The Medium bullet must keep "is Medium", "never fails a review", "never appears in a reviser brief" and the ask-once sentences (`tests/skills/test_review_severity_mapping.py:117-133`). So the approach is an **appended, named exception clause**, not a rewrite.

S2 (`pragmatic.md:319`): only one sentence changes. Old: "Everything else is recorded and never blocks, never starts a fix pass and never appears in a reviser brief." New:

> Everything else is recorded and never blocks, never starts a fix pass and never appears in a reviser brief, except that the `/sc:workflow` plan review repairs Medium findings in one separate Medium pass after no blocking finding is open.

Medium bullet (`pragmatic.md:323`): old "A Medium finding is a warning: it never fails a review, never triggers a fix pass and never appears in a reviser brief; the reviewer lists it under" becomes:

> A Medium finding is a warning: it never fails a review and, outside the `/sc:workflow` plan review, never triggers a fix pass and never appears in a reviser brief; that plan review repairs Medium findings once, in a separate Medium pass after no blocking finding is open, and its single final review reports any Medium finding it finds without repairing it; the reviewer lists it under

(the rest of the bullet is unchanged). S4 is untouched, so `test_p1` (`test_implement_severity_static.py:512-516`) holds.

Copies:

| Copy | Action | Reason |
|---|---|---|
| The 11 files of `S1_S3_FILES` (`test_review_severity_rule.py:181-193`): `agents/rf-qa.md:109`, `agents/rf-qa-qualitative.md:109`, `agents/reflect-reviewer.md:120`, `templates/documents/agent_template_qa.md:162`, `templates/documents/skill_template.md:830`, `templates/workflow/01_mdtm_template_generic_task.md:645`, `templates/workflow/02_mdtm_template_complex_task.md:656`, `rules/prompts/automated_qa_workflow_qa_prompt.md:12`, `rules/prompts/doc_code_analyst_qa_prompt.md:28`, `rules/prompts/documentation_expert_qa_prompt.md:29`, `rules/prompts/recruiting_expert_qa_prompt.md:28` | Same one-sentence edit, verbatim | Pinned verbatim; the clause names `/sc:workflow`, so an rf-qa reader is not told to run a Medium pass |
| `refs/remediation.md:3` and `:19` | Rewritten (section 6) | The workflow's own rule |
| `docs/designs/surgical-remediation.md:45`, `:155-158` | Body unchanged; one dated note added under the routing table: "Changed by issue 1319 (owner decision 2026-12-12): regeneration only after the first review, then surgical; a Medium-only pass and one final review; current rule in `refs/remediation.md` section 1." | A proposal dated 2026-11-17 (`:5`); rewriting it would falsify the record |
| `docs/developer-guide/review-severity-rule.md:25` | Row unchanged; one sentence added after the table naming the workflow Medium-pass exception; one paragraph added after "The `/sc:implement` exception" | The table is a snapshot "at tag v6.0.0" (`:22`); its recipe (`:104-110`) is followed |
| `docs/user-guide/commands.md:829`, `src/superclaude/commands/workflow.md:54,102` | Changed (section 6) | Public statements of the old rule |
| `document_review_loop_prompts.md:54` ("Leave minor and Medium findings alone") | Unchanged | It serves `/sc:spec-panel` and the workflow blocker pass; the Medium pass uses its own brief |
| `pragmatic-helper.md` | Unchanged | Carries neither sentence (grep, this run) |
| `tests/skills/fixtures/review_severity_sweep_edits.yaml:6` | Unchanged | A YAML comment, not a pinned row; no row's `new` text holds S2 (grep, this run) |

`test_review_severity_rule.py` and `test_review_severity_mapping.py` need no edit. Scan hazards for the new prose: no "if findings remain/exist" without "blocking" on the line (sweep F1, F6, `test_review_severity_rule.py:409-416`), no "after 3 ... cycles" (`:310-314`).

## 6. Other prose

- **REF section 1** (`REF:15-31`): the table becomes R1-R11 of section 1.2 with the same row ids; `:23` (regenerated-already, cap of 3) is replaced by "A regenerate happens only on a first review: a package whose contract has `remediation_route` is never regenerated without an owner order." The usage line `:28` becomes the CLI of section 1.1; `:31` replaces "Every `route` call also passes `--regenerations <n>`" with "Every `route` call passes `--package <dir>` (the package under review; `route` reads its `remediation_route` and `medium_pass`) and `--cycles <n>`". The clamp sentence keeps its pinned wording with "on the first review" inserted after "More than six blocking findings".
- **REF `:3`**: "How workflow repairs a reviewed plan. Blocking findings are repaired first; once no blocking finding is open, Medium findings get one Medium-only pass; Note findings are never repaired; a plan is never edited in place."
- **REF section 2** `:57`: "At most 2 fix cycles (3 reviews in all, counting the first review); a regeneration counts as one cycle. The Medium pass and its final review sit outside this cap."
- **REF new section 2a "The Medium route"**: steps 6-8 of section 3 of this spec.
- **REF section 5** `:84`: replaced by "Wave 4 reviews the new package; its contract now carries `remediation_route: regenerate`, so `route` never regenerates it again and every later review is surgical, whatever the counts."
- **REF section 6** `:88`: add `medium_pass` to the lineage keys `place` carries; `:93` stop trigger as in step 10.
- **`SKILL.md:95`**: "only for blocking findings, or for Medium findings in the one Medium pass, and only on a copy". **`:101`**: route list gains `medium`; "once per run, except that more than six blockers ... cap of 3" becomes "only on the first review"; "Only blocking findings are repaired, at most 2 fix cycles" becomes "Blocking findings are repaired first, at most 2 fix cycles; then one Medium pass and one final review, outside that cap"; "Every `route` call passes `--regenerations <n>` ... the contract now stores that counter" becomes "Every `route` call passes `--package <dir>` and `--cycles <n>`". **`:109`** Wave 5 keep-list gains `medium_pass`. **`:115`/`:117`**: "change a plan for a Note finding, or for a Medium finding outside the one Medium pass".
- **`commands/workflow.md:54`**: "After that review, Wave 4R routes the findings (`none`, `surgical`, `medium`, `regenerate` or `escalate`): blocking findings are repaired first, for at most 2 fix cycles, and a plan is regenerated only after its first review; once no blocking finding is open, Medium findings get one Medium-only pass and one final review, and Note findings are never repaired." **`:102`**: "edit a plan for a Note finding, or for a Medium finding outside the one Medium pass; edit a plan outside the surgical route or beyond 2 fix cycles; regenerate after a plan's first review."
- **`docs/user-guide/commands.md:829`**: the same facts as `workflow.md:54` in the guide's sentence form.
- **Rule O8** (`src/superclaude/core/WORKER-CONTRACT.md:325`), word for word:

> - 2026-12-03 (O8): no plan is pushed with any open blocker; a full regenerate is chosen only after the first review of a plan (four or more blockers, six or more HIGH labels, ten or more Medium findings, or more than six blockers), and every later review is repaired surgically, whatever the counts (changed 2026-12-12, issue 1319); once no blocker is open, a plan with Medium findings gets one Medium-only pass and one final review, outside the 2-cycle cap.

  The date and id stay, because `_check_standing_orders` requires `- 2026-12-03 (O8):` and exactly one bullet per order (`tests/skills/test_worker_contract.py:4632-4642`). The pin row (`:4592-4601`) keeps its key phrase and gets three limits: "a full regenerate is chosen only after the first review of a plan", "every later review is repaired surgically, whatever the counts", "gets one Medium-only pass and one final review". Rejected: a new order O10; it adds a bullet and a row for a change to an existing order.

## 7. Tests

All in files the issue allows. "Fails today" = fails on the current code.

| Test (file) | Asserts | Fails today |
|---|---|---|
| `test_route_rows` (remediation), parametrized, ids `R1`..`R11` and rows 1-22 of 1.2 | each printed `(route, forced)` | yes (`first_review` keyword) |
| `test_route_issue_cases` (remediation) | B7 after a regeneration -> `surgical`; M10 after a regeneration -> `medium`; B0 M3 -> `medium`; B0 M0 -> `none`; first B0 M10 -> `regenerate`; U and B0 M4 -> `none` | yes |
| `test_route_rejects_inconsistent_state` | first + C > 0, first + U, C = 3, non-bool flags -> `ValueError` | yes |
| `test_route_scenarios` | a small driver applies each printed route to state (regenerate: F off, C+1; surgical: F off, C+1; medium: F off, U on) and walks: A `[B5 first, B7, B0M2, B0M1]` -> regenerate, surgical, medium, none; B `[B0M3, B1, B0M4]` -> medium, surgical, none; C `[B2, B2, B1]` -> surgical, surgical, escalate; D `[B0M10, B0M10, B0M10]` -> regenerate, medium, none; E `[B1, B1, B0M3, B1]` -> surgical, surgical, medium, escalate | yes |
| `test_cli_route_reads_lineage_from_the_package` | no contract -> first; `remediation_route: surgical` -> later; `medium_pass: used` -> U; bad `medium_pass` -> exit 1 with `E-REMEDIATE-CONTRACT`; missing `--package` or `--cycles` -> exit 2 | yes |
| `test_cli_old_package_with_regenerations_3_routes_surgical` | row 22 through the CLI | yes |
| `test_place_medium_pass_writes_route_and_marker`, `test_place_blocker_pass_carries_the_marker`, `test_mark_regenerate_link_carries_the_marker` | the lineage keys, one line each | yes |
| `test_remediation_ref_rows_match_route` | the set of `R<n>` ids in REF section 1 equals the set in the `route` source comments | yes |
| `test_workflow_wording_states_the_medium_pass` | the new clauses in `pragmatic.md` S2 and Medium bullet, `workflow.md:54`, `commands.md:829`; "counted and never repaired" absent | yes |
| Updated: `test_route`, `test_route_more_than_six_blockers_are_bounded`, `test_cli_*` (`:20-184`), the REF and SKILL pins (`:1091-1134`), `test_the_link_calls_of_a_regenerate_chain_reach_the_cap` (`:1172-1200`, route assertion becomes `surgical`); `test_the_regeneration_cap_is_three` deleted | new behaviour | n/a |
| `test_agent_names_both_passes_and_rejects_a_mixed_brief` (`tests/agents/test_workflow_reviser_readonly.py`) | "Medium pass", "mixed brief", "one line per id in the brief"; tools still exactly four | yes |
| O8 row (`tests/skills/test_worker_contract.py:4592-4601`) | new limits | yes |

Untouched and must pass: `tests/skills/test_implement_severity_static.py`, `test_review_severity_rule.py`, `test_review_severity_mapping.py`.

## 8. Files and sync

Order: tests first (red), then `remediate.py`, then REF / SKILL / return-contract / command, then the reviser, then O8, then S2 and the Medium bullet with the 11 copies, then docs, then the plugin twins.

| File | Lines (rough) | In the issue's list? |
|---|---|---|
| `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | +55 / -30 | yes |
| `.../refs/remediation.md` | ~40 | yes |
| `.../refs/return-contract.md` | ~4 | **no**: it documents the contract keys this change adds; leaving it stale breaks the single source |
| `.../SKILL.md` | ~5 | yes |
| `src/superclaude/commands/workflow.md` | 2 | yes |
| `src/superclaude/agents/workflow-reviser.md` | 5 | yes |
| `src/superclaude/core/WORKER-CONTRACT.md` | 1 | yes |
| `src/superclaude/output-styles/pragmatic.md` + 11 copies | 2 + 11 | yes |
| `docs/designs/surgical-remediation.md`, `docs/developer-guide/review-severity-rule.md`, `docs/user-guide/commands.md` | 2 + 4 + 1 | yes |
| `tests/skills/test_workflow_remediation.py` | +170 / -70 | yes |
| `tests/skills/test_worker_contract.py`, `tests/agents/test_workflow_reviser_readonly.py` | 4, +12 | yes |
| `plugins/superclaude/` twins: `skills/sc-workflow-protocol/{SKILL.md,refs/remediation.md,refs/return-contract.md,scripts/remediate.py}`, `agents/workflow-reviser.md`, `commands/workflow.md` | byte copies | return-contract twin **no**, same reason |

Verification: `uv run pytest tests/skills/test_workflow_remediation.py tests/agents/test_workflow_reviser_readonly.py tests/skills/test_worker_contract.py tests/skills/test_review_severity_rule.py tests/skills/test_review_severity_mapping.py tests/skills/test_implement_severity_static.py -q`, then `uv run pytest tests/skills tests/agents -q`, `make lint`, `make sync-dev`, `make verify-sync`, and `git diff --stat origin/integration -- tests/skills/test_implement_severity_static.py` (must be empty).

## 9. Risks and rejected alternatives

| # | Risk or rejected alternative | Consequence |
|---|---|---|
| K1 | Counting a regeneration as a fix cycle gives a regenerated plan one surgical cycle, not two | Earlier escalation on hard plans; settled by Q1 |
| K2 | Lineage-based "first review": `--revise` on any repaired package never regenerates, even at 20 blockers | A badly broken repaired plan is patched surgically; the person can re-run `/sc:workflow` from source |
| K3 | `medium_pass: used` carries across runs | A later `--revise` of that lineage gets no second Medium pass; Medium findings are only listed (Q3) |
| K4 | The final review writes `review: final`, which the RE-REVIEW prompt's "Use no other header variant" (`document_review_loop_prompts.md:45`) forbids | A tool that parses `review: N of 3` would miss it; none found in the workflow path (UNVERIFIED beyond grep) |
| K5 | The S2 clause lands in eleven non-workflow files | Noise for rf-qa readers; mitigated by naming `/sc:workflow` |
| K6 | `route` now reads a file | A malformed hand-edited contract stops routing (fail closed); accepted |
| K7 | Rejected: `surgical` plus a `--scope medium` flag instead of a `medium` route | The coordinator branches on the printed route; a hidden flag invites a Medium id in a blocker brief |
| K8 | Rejected: rewording S2 without "never starts a fix pass" | Breaks `test_implement_severity_static.py:509`, which must stay unchanged |
| K9 | Rejected: a guard in `place --pass medium` that refuses a second pass | Second decider beside `route`; R9 already reads the same key |
| K10 | Rejected: `--forced medium` | Widens the user-facing `--remediate` flag, which the issue does not ask for |

## 10. Open questions

- Q1. Does a regeneration consume one of the 2 fix cycles? Settled by an owner answer, or by an existing transcript of a regenerate run that shows its `fix_cycles` value.
- Q2. May an explicit owner order still force a regeneration after the first review (row 18)? Settled by the owner; the alternative is R4 before R2.
- Q3. Is the Medium pass once per lineage (this spec) or once per run? Settled by the owner; the per-run form needs a per-run flag instead of `medium_pass`.
- Q4. Issue 905 (opt-in Medium repair) overlaps the default Medium pass; settled by the coordinator closing or narrowing 905.
- Q5. Which tool owns `plugins/superclaude/` (no Makefile target writes it, `Makefile:108-167`)? Settled by the release docs or the maintainer; until then byte copies plus the byte-equality tests.
