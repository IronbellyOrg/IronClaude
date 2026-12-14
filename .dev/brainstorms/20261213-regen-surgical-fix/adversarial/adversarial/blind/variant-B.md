# Variant 2: design spec for issue 1319

Lens of this variant: the smallest change that makes the owner's rules true, reusing every mechanism the script already has (append-only `route()` arguments, the counter that `place` carries, the `reserve`/`prepare`/`archive`/`place` chain), and deleting the code the new rule makes dead (`REGEN_CAP`). All line numbers were read from disk in this run unless marked UNVERIFIED.

## 1. Route model

**Signature (append-only, so every existing positional and keyword call keeps working):**

```python
FIX_CYCLE_CAP = 2  # blocker fix cycles per run (3 reviews); the Medium pass is outside it

def route(blocking, label_high, medium, regenerated_already=False, forced=None,
          regenerations=0, owner_order=False, fix_cycles=0, medium_pass_used=False):
    # validation: fix_cycles joins the non-negative-int loop (remediate.py:88-95),
    # medium_pass_used joins the bool check of owner_order (remediate.py:96-97)
    first = not (regenerated_already or regenerations or fix_cycles or medium_pass_used)
    if not first:
        if blocking and fix_cycles >= FIX_CYCLE_CAP:
            return "escalate", False
        if forced == "regenerate":
            return "escalate", True
        if forced is not None:
            return forced, True
        if blocking:
            return "surgical", False
        return ("medium" if medium and not medium_pass_used else "none"), False
    if blocking > 6 and not (forced is not None and owner_order):
        return "regenerate", False
    if forced is not None:
        return forced, True
    if blocking == 0:
        return ("regenerate" if medium >= 10 else "medium" if medium else "none"), False
    if blocking <= 3 and label_high <= 5 and medium <= 9:
        return "surgical", False
    return "regenerate", False
```

**Inputs.** `blocking`, `label_high`, `medium`: counts as today (`refs/remediation.md:9-13`). `fix_cycles` (new, CLI `--fix-cycles <n>`, default 0): blocker fix cycles already run in this run before the review being routed; same name and meaning as `mark --fix-cycles` (`remediate.py:642-643`). `medium_pass_used` (new, CLI `--medium-pass-used`): the Medium pass already ran for this package chain. `regenerated_already` (kept): a regeneration ran in this run. `regenerations` (kept): the counter read from the contract of the package being routed (`remediate.py:587-608`). `forced` (kept, choices still `ROUTES = ("none", "surgical", "regenerate")`, `remediate.py:36`; `medium` is not forceable). `owner_order` (kept, meaningful at the first review only).

**"First review" is derived, not passed.** Any one of four signals says "later": a regeneration in this run, a regeneration anywhere up the chain (`regenerations >= 1`), a blocker fix cycle in this run, or a used Medium pass. Every signal fails toward `surgical`, never toward `regenerate`, so a coordinator that forgets one flag can at worst lose a regeneration it was owed, never run a forbidden one. Rejected: a `--review-number` input (a fourth counter the coordinator must keep in step with `fix_cycles`; two counters that can disagree are debt) and a required `--review first|later` (every existing CLI call and test breaks for no added safety).

**Output.** Unchanged shape `{"route": ..., "forced": ...}` (`remediate.py:125-136`). Printed values: `none`, `surgical`, `regenerate`, `escalate` (exists today, `remediate.py:101,111`) and the new `medium`. Rejected: `surgical` plus a `"scope": "medium"` key. A coordinator that reads only `route` would run a blocker brief with no blocker ids; a new value it does not know makes it stop instead.

**`REGEN_CAP` and `regenerations`.** Delete `REGEN_CAP` (`remediate.py:66-68`) and its test (`tests/skills/test_workflow_remediation.py:116-117`): with regeneration allowed only when `regenerations == 0`, the counter can never reach 3 through `route`, so the constant is dead code. Keep the counter, `mark`'s link call (`remediate.py:644-665`) and `place`'s carry (`remediate.py:734-736,762`) unchanged: the counter now means "this chain has been regenerated" and is the cross-run signal that blocks a second regeneration on a `--revise` run. That needs zero writer changes.

**Truth table** (B, H, M = blocking, label_high, medium; fc = fix_cycles; "chain" = `regenerations`; MPU = medium_pass_used; "-" = any value):

| # | Situation | B | H | M | fc | regen. already / chain | MPU | forced | owner | Printed |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | first review, clean | 0 | - | 0 | 0 | no / 0 | no | - | - | `none`, false |
| 2 | first review, 0 blockers, M 1-9 | 0 | - | 3 | 0 | no / 0 | no | - | - | `medium`, false |
| 3 | first review, 0 blockers, M >= 10 | 0 | - | 10 | 0 | no / 0 | no | - | - | `regenerate`, false |
| 4 | first review, small | 2 | 5 | 9 | 0 | no / 0 | no | - | - | `surgical`, false |
| 5 | first review, B 4-6 or H >= 6 or M >= 10 | 4 | 0 | 0 | 0 | no / 0 | no | - | - | `regenerate`, false |
| 6 | first review, B > 6 | 7 | - | - | 0 | no / 0 | no | surgical | no | `regenerate`, false |
| 7 | first review, B > 6, owner order | 7 | - | - | 0 | no / 0 | no | surgical | yes | `surgical`, true |
| 8 | first review, forced | 1 | - | - | 0 | no / 0 | no | regenerate | - | `regenerate`, true |
| 9 | later review after a regeneration | 7 | 9 | 30 | 0 | yes / 1 | no | - | - | `surgical`, false |
| 10 | later review after a surgical cycle | 5 | 0 | 0 | 1 | no / 0 | no | - | - | `surgical`, false |
| 11 | later review, 0 blockers, M >= 10 | 0 | - | 10 | 0 | yes / 1 | no | - | - | `medium`, false |
| 12 | later review, 0 blockers, any M >= 1 | 0 | - | 2 | 1 | no / 0 | no | - | - | `medium`, false |
| 13 | Medium pass used, final review clean of blockers | 0 | - | 4 | 1 | - | yes | - | - | `none`, false |
| 14 | new blocker in the final review, cycles left | 1 | - | - | 1 | - | yes | - | - | `surgical`, false |
| 15 | new blocker in the final review, at cap | 1 | - | - | 2 | - | yes | - | - | `escalate`, false |
| 16 | blockers at the fix-cycle cap | 3 | - | - | 2 | - | - | surgical | - | `escalate`, false |
| 17 | later review, forced regenerate | - | - | - | 1 | - | - | regenerate | yes | `escalate`, true |
| 18 | later review, forced none or surgical | 2 | - | - | 1 | - | - | none | - | `none`, true |
| 19 | old package from a regenerate chain, `--revise` run | 8 | - | - | 0 | no / 3 | no | - | - | `surgical`, false |

**Notes.** The fix-cycle cap prints `escalate` with `forced` false, whatever `forced` says. That follows the clamp convention: false when a rule overrode the order (`remediate.py:84-86`), and S3 forbids a fourth review. A forced `regenerate` after the first review prints `escalate`, true, as today's forced-regenerate-after-regeneration row does (`remediate.py:110-111`; test row `tests/skills/test_workflow_remediation.py:35-39`). `owner_order` does not lift it, because the rule it would break is the owner's own decision. The cap counts surgical blocker cycles only; a regeneration is not a fix cycle (that is today's behaviour, because a regenerated package starts its own surgical loop). So the longest chain is review 1 (regenerate), review 2, cycle 1, review 3, cycle 2, review 4, then `escalate`. Rejected: counting the regeneration as cycle 1, which would cut one surgical cycle after every regeneration, a change nobody asked for.

## 2. State

| Fact | Carrier | Written by | Read by |
|---|---|---|---|
| which review this is | derived in `route()` from the four signals | nobody (derived) | `route` |
| a regeneration ran in this run | coordinator memory, passed as `--regenerated-already` (unchanged) | coordinator | `route` |
| a regeneration ran up the chain | contract key `regenerations` (unchanged) | `mark` link call (`remediate.py:644-665`); `place` carries it (`:736,762`) | coordinator, passed as `--regenerations <n>` |
| blocker cycles used | coordinator count, passed as `--fix-cycles <n>`; persisted at the end by `mark --fix-cycles` (unchanged) | coordinator / `mark` | `route` |
| Medium pass used | **new contract key `medium_pass: used`**, and `remediation_route: medium` on the pass's own package | `place --route medium`; carried forward by every later `place` | coordinator, passed as `--medium-pass-used` |

**Why a contract key for the Medium pass and not only a run flag.** A blocker cycle after the final review places a new package whose `remediation_route` is `surgical` again (`remediate.py:761`), so the route key alone loses the fact. A resumed or `--revise` run would also lose a memory-only flag (dialogue Q14(ii)). The existing `regenerations` carry is exactly this pattern: copy forward from the archived package's contract. Mirroring it costs about 12 lines and adds no new concept. `medium_pass` is not a verdict key, so `mark` stays the one writer of verdict keys (`refs/remediation.md:88`). `place` already writes the route keys `supersedes`, `remediation_route`, `finding_counts` and `regenerations`.

**Script changes.**
- `place(..., route="surgical")`, CLI `--route surgical|medium` (default `surgical`, so every existing call is unchanged). It writes `remediation_route: <route>` instead of the literal at `remediate.py:761`. It writes `medium_pass: used` when `route == "medium"` or the archived contract carries `medium_pass: used`.
- Extract `_read_contract_value(contract, key, pattern)` from `_read_regenerations` (`remediate.py:587-608`: same missing, symlink, duplicate and malformed refusals). `_read_regenerations` becomes a one-line wrapper and its tests stay. `medium_pass` accepts only the literal `used`; anything else refuses with `E-REMEDIATE-CONTRACT` before anything is written, as at `:734-736`.
- `mark` is unchanged: `--route` keeps `choices=("regenerate",)` (`remediate.py:1387`), because the Medium pass is linked by `place`, not `mark`. `gate` is unchanged: it reads only `review_verdict`, `open_blockers` and `reviewed_plan_sha256` (`remediate.py:1019-1022`). The new placed package has no digest, so `gate` refuses it (`:1067-1072`) until the final review's `mark --review-digest`. That alone guarantees that the published plan is the one the final review saw.
- `release` (`PLACE_FILES`, `remediate.py:48-56`) is unchanged: the Medium pass writes the same files.

**Packages written before this change.** No `medium_pass` key means the pass is unused. A contract with `regenerations: 1..3` is a regenerated chain, so its next review is a later review and gets `surgical` (row 19). No contract or no key reads as 0, so the review is a first review. `gate` ignores both keys, so every old package passes or refuses exactly as before.

## 3. Wave 4R sequencing

1. **First review** (Wave 4 reflect). Read `finding_counts`. Read `regenerations` and `medium_pass` from the reviewed package's contract. Run `REM route ... --fix-cycles 0 [--regenerations n] [--medium-pass-used]`.
2. **`none`**: `REM mark --package <pkg> --review-digest`. End.
3. **`regenerate`** (possible only here): section 5 as today (Waves 0 to 3, archive after the Wave 3 gate, link `mark`). Then Wave 4 reviews the new package and the run goes to step 5 with `--regenerated-already --regenerations <n>`, so `regenerate` cannot print again.
4. **`surgical`**: section 2 steps 1 to 6 with the blocker brief. Increment the coordinator's `fix_cycles`. The re-review card gives the next counts.
5. **Route the latest review** with `--fix-cycles <k>` plus the carried flags. `surgical` goes back to step 4. `escalate` goes to step 9. `none` goes to step 8. `medium` goes to step 6.
6. **Medium pass** (only reachable with zero open blockers, after a review or re-review that showed none: REQ-1319004). Run `reserve`, then `prepare`, then the reviser with the Medium brief (Medium ids only), then the Wave 3 gate on the copy, then `archive --superseded-by <new-id>`, then `place --route medium --finding-counts '<json of that review>' --review <REPORT.md>`. `fix_cycles` is not incremented, and the pass is not a fix cycle. Failure paths are the same as the surgical route: `release` before `archive`; `release` then `restore` after a failed `place`. If the review gives `M >= 1` but no Medium id can be read from its findings block, skip the pass. Add one `unresolved` line and treat the route as `none`.
7. **Exactly one final review** (section 4 final-review brief). Route it with `--medium-pass-used --fix-cycles <k>`. Zero blockers prints `none`, whatever M is, and further Medium findings are reported as `follow-up candidates`, never fixed. A blocker prints `surgical` while `k < 2` (back to step 4: the blocker process within the existing caps, and its re-review is routed at step 5 with `--medium-pass-used`, so no second pass). A blocker at `k = 2` prints `escalate`.
8. **Clean end.** One `REM mark --package <final pkg> --fix-cycles <k> --review-digest`, plus the link flags on the regenerate route (`refs/remediation.md:90`). `k` counts blocker cycles only.
9. **`escalate`.** One `REM mark --package <pkg> --review-fail --open-blockers <ids> --fix-cycles <k> --review-digest` (`refs/remediation.md:91`). A session with a user reports the escalation to that user. A worker with no user applies the stop definition, reworded so it covers every `escalate`: blockers open at the fix-cycle cap, or a forced `regenerate` after the first review. Under the stop definition the worker does not push, writes `result.md` `partial`, and ends with `DECISION NEEDED:` (`refs/remediation.md:93`).

`mark` runs once per run at the end, as today. `reserve`, `prepare`, `archive`, `place` and `release`/`restore` are reused unchanged except for `place --route`. The `--unattended` flag changes nothing in steps 1 to 8: the Medium pass needs no person.

## 4. Reviser design

One agent, one allowlist (`tools: Read, Edit, Grep, Glob`, `src/superclaude/agents/workflow-reviser.md:5`). Each brief names one pass. Rejected: a second agent, `workflow-medium-reviser`. It would bring a second pinned allowlist, a second plugin mirror and second fail-closed checks in `refs/remediation.md:63`, and it would break SKILL.md's "the one pinned `workflow-reviser`" (`SKILL.md:117`).

**Exact agent edits** (only these lines change; `tools:` and Safety Constraint are untouched):
- `:3` description becomes: "Restricted reviser for sc:workflow Wave 4R surgical remediation. Repairs only the findings its brief names (the blocking findings, or in the separate Medium pass the Medium findings) of a review report on a private copy of a plan, one finding per Edit call, and returns a fixmap-v1 block. Carries a Read/Edit/Grep/Glob allowlist (no Bash/Write/Task/MCP) so an instruction hidden in the untrusted review report cannot run commands."
- `:14`: "(surgical route or Medium pass)" after "Wave 4R".
- `:15`: "...the review report and the finding ids to repair: blocking ids, or in the Medium pass Medium ids, never both."
- `:19` becomes: "Repair the findings named in the brief, on the copy path given in the brief and nowhere else. A brief names one grade only. If it names both blocking and Medium ids, repair nothing and mark every id `rejected` with that reason."
- `:30` becomes: "Prefer deleting or narrowing text. Cite the finding id on every addition. Leave every finding the brief does not name alone, and every Note finding always."
- `:35`: "one line per blocking id" becomes "one line per finding id named in the brief".

**Brief (refs/remediation.md section 3).** The blocker pass keeps the REVISE prompt unchanged (`:66`). The Medium pass cannot reuse it, because that prompt says "Repair only the blocking findings {{IDS}}" (`src/superclaude/rules/prompts/document_review_loop_prompts.md:54`, and `:21` defines `{{IDS}}` as blocking ids). That shared file serves other loops, so it stays unedited. Add this bullet to section 3, word for word:

> Medium-pass brief (the Medium pass of section 2a only): "Repair only the Medium findings {{IDS}} in the candidate {{CANDIDATE}}. No blocker is open; every listed id is graded Medium. Prefer deleting or narrowing text when the requirements are still met. Add no rule, mechanism or section that a listed finding does not call for, and cite the finding id on every addition. End with the fix map of the REVISE prompt (`fixmap-v1`), one line per listed id." `{{IDS}}` is the ids the review grades `Medium:` (panel path: MAJOR with `blocking` false), and only those.

**Keeping blocking and Medium ids apart.** Each brief's `{{IDS}}` is built from one grade only. The Medium route exists only when B == 0 (code rows), so no open blocker id exists to leak into a Medium brief. After the reviser returns, the coordinator checks that the fixmap ids equal the brief ids. Any other id gets the same treatment as an out-of-copy edit: `release`, keep the old package, escalate.

**Tests and mirror.** `tests/agents/test_workflow_reviser_readonly.py` keeps every pin (`:22-24` tools, `:52-55` byte-equal plugin copy). Add `test_agent_names_one_grade_per_brief`, which asserts "never both" and "every Note finding always" in the agent text. Copy the agent to `plugins/superclaude/agents/workflow-reviser.md` byte for byte.

## 5. Shared wording

Approach: keep S2's opening and the three substrings pinned for `/sc:implement` (`tests/skills/test_implement_severity_static.py:509-511`: "never starts a fix pass", "Medium and Note findings are not rechecked in later rounds", "Only blocking findings produce FAIL."). Add one scoped exception clause, and copy the new S2 into the 11 files listed at `tests/skills/test_review_severity_rule.py:181-193`, which `test_c_s1_s3_copied_verbatim` (`:197-204`) compares whitespace-flattened. With this approach neither severity test file needs an edit. Rejected: loosening `test_c` to pin only an S2 prefix. That would create the drift the pin exists to stop.

**S2, `src/superclaude/output-styles/pragmatic.md:319`, new text** (only the second sentence changes):

> - Minor findings never fail a review: the reviewer records them in its report as notes, the verdict is PASS (with notes), and work proceeds. Everything else is recorded and never blocks, never starts a fix pass and never appears in a reviser brief, except that the `/sc:workflow` plan review repairs its Medium findings in one separate Medium pass after the blockers are gone. A real defect in substance that nothing named rests on is **Medium**. A defect of form only (wording, formatting that changes no value a reader or a program uses, a wrong tag, label, citation or line number on a true statement) is a **Note**. Apart from the unknown-consumer case, the label a reviewer used (CRITICAL, IMPORTANT, MAJOR, High) is information and never the grade. Only blocking findings produce FAIL. Medium and Note findings are not rechecked in later rounds.

"Not rechecked" stays true because the final review does not recheck the repaired Medium ids (section 4 brief below).

**Medium bullet, `pragmatic.md:323`, new second sentence** (the rest is unchanged):

> A Medium finding is a warning: it never fails a review, never triggers a fix pass and never appears in a reviser brief, except in the `/sc:workflow` plan review, where one separate Medium pass repairs the Medium findings after the blockers are gone and one final review follows; the reviewer lists it under `follow-up candidates` with its evidence, [unchanged to the end].

This keeps every substring that `tests/skills/test_review_severity_mapping.py:117-133` pins ("never fails a review", "never appears in a reviser brief", the opening). The Medium bullet has no other copy: a search for its opening hits only `pragmatic.md` and that test.

**The 11 verbatim copies** (rf-qa, rf-qa-qualitative, agent_template_qa, skill_template, the two MDTM templates, the four QA prompts, reflect-reviewer). Each one is a one-line replacement of the S2 line, keeping its own indent (for example, the prompts indent with three spaces, `automated_qa_workflow_qa_prompt.md:12`). The clause names `/sc:workflow`, so it is true wherever it is copied and gives no other loop permission to run a Medium pass. None of these files has a plugin mirror (checked: `plugins/superclaude/agents/` holds only `workflow-reviser.md` of these names).

**Other listed copies:**

| Copy | Decision | Reason |
|---|---|---|
| `refs/remediation.md:3` and `:19` | change (section 6) | they state the workflow rule itself |
| `commands/workflow.md:54,102`, `docs/user-guide/commands.md:829` | change (section 6) | public statements become false |
| `docs/developer-guide/review-severity-rule.md:25` (S2 row) | change: its final clause becomes "...and never start a fix pass, except the one Medium pass of the `/sc:workflow` plan review, after the blockers are gone." | it paraphrases S2; its stale line numbers (`:20` says 241-245, the bullets are at 318-322) are left alone, outside scope |
| `docs/designs/surgical-remediation.md:45` | leave the table and add one line after it: "Superseded in part on 2026-12-12 (issue 1319): with zero blockers, Medium findings now get one Medium pass, and only the first review may regenerate; the live rule is `refs/remediation.md` section 1." | a dated design record; rewriting its table would falsify history, while a note stops a reader acting on it |
| `tests/skills/fixtures/review_severity_sweep_edits.yaml:6` (header comment) | unchanged | `test_ej_fixtures_are_byte_copies_of_the_plan_tables` (`test_review_severity_rule.py:297-305`) requires byte equality with the plan's table |
| `test_review_severity_rule.py:5` docstring | unchanged | it describes the general rule, which still holds outside the workflow exception |

Correction to the enrichment: the SubagentStart hook injects `pragmatic-helper.md`, not `pragmatic.md` (`src/superclaude/hooks/scripts/pragmatic-subagent.js:7`), and the helper holds neither phrase (a count of 0). So the reviser does not see S2 at run time. The reviewer does see it, through its verbatim copy in `reflect-reviewer.md:120`, which is why that copy must carry the exception.

## 6. Other prose

**`refs/remediation.md`.**
- `:3`: "How workflow repairs a reviewed plan. Blocking findings are repaired first; once no blocker is open, the Medium findings get one separate Medium pass and one final review (section 2a). No fix pass touches text for a Note finding, and a plan is never edited in place (the repair is made on a copy and placed as a new package)."
- `:15-23`: replace the table with two ordered tables, "First review" (rows: B > 6 regenerates unless forced with owner order; forced; B == 0 and M >= 10 regenerate; B == 0 and M >= 1 Medium pass; B == 0 none; B <= 3, H <= 5, M <= 9 surgical; otherwise regenerate) and "Later review", meaning any review after a fix cycle, a regeneration (this run or recorded in `regenerations`) or the Medium pass (rows: blockers at 2 fix cycles escalate; forced regenerate escalates; forced; B >= 1 surgical; M >= 1 with the pass unused gives `medium`; otherwise none). `:23` is reworded to "A `regenerate` can only come from the first review."
- `:28` usage line: `REM route --blocking <B> --label-high <H> --medium <M> [--fix-cycles <n>] [--regenerated-already] [--regenerations <n>] [--medium-pass-used] [--owner-order] [--forced none|surgical|regenerate]`.
- `:31`: keep the pinned sentences and append "That rule applies at the first review only." After "Every `route` call also passes `--regenerations <n>`", add "and `--fix-cycles <n>` (blocker fix cycles run so far), plus `--medium-pass-used` when the package contract carries `medium_pass: used` or the pass ran in this run".
- New section 2a, "The Medium pass", holding step 6 of section 3 of this spec, and the sentence: "It sits outside the cap of 2 fix cycles and runs at most once per package chain."
- `:57`: append "The script prints `escalate` at the cap."
- Section 4: add the final-review brief: "Final review after the Medium pass: the same reviewer and brief, with the Medium-pass package as candidate and the archived pre-pass package as baseline. The repaired Medium ids are listed as context only: no prior line, never rechecked. The review surface is the changed hunks, graded by the severity rule. In place of 'review N of 3' the brief says 'the one final review after the Medium pass, outside the 3-review count'."
- `:84`: "Wave 4 reviews the new package and its counts are routed once more with `--regenerated-already`. That review and every later one never regenerates, whatever the counts (a forced `regenerate` prints `escalate`), so a regenerate runs once per run." Delete the cap-of-3 clause.
- `:93`: "...or the route is `escalate` (blockers still open at the fix-cycle cap, or a forced `regenerate` after the first review), the worker does not push...". The rest stays word for word, keeping the two "a worker with no user applies the stop definition" pointers.

**`SKILL.md`.**
- `:95`: "only for blocking findings" becomes "for blocking findings and, once no blocker is open, in one Medium pass". The pinned "findings never change the workflow `status`" is kept.
- `:101`: the regenerate parenthesis becomes "(only from the first review, so once per run)". Add "`medium` repairs the Medium findings on a copy once, after the blockers are gone, then one final review". "Only blocking findings are repaired, at most 2 fix cycles" becomes "Blocking findings are repaired first, at most 2 fix cycles; the Medium pass sits outside that cap". The pinned phrases at `tests/skills/test_workflow_remediation.py:1127-1134` are kept verbatim.
- `:117`: "or change a plan for a Medium or Note finding" becomes "or change a plan for a Note finding, or for a Medium finding outside the one Medium pass".

**`commands/workflow.md`.**
- `:54`: "repairs blocking findings first, for at most 2 fix cycles; once no blocker is open, Medium findings get one separate Medium pass and one final review; Note findings are counted and never repaired. Only the first review can lead to a regeneration; every later review gets a surgical repair."
- `:102`: "edit a plan for a Note finding, or for a Medium finding outside the one Medium pass; ...; regenerate after the first review of a run."

**`docs/user-guide/commands.md:829`.** The same two sentences as `commands/workflow.md:54`.

**`core/WORKER-CONTRACT.md:325`, rule O8, word for word:**

> - 2026-12-03 (O8): no plan is pushed with any open blocker; more than six blockers force a full regenerate at the first review only, and every later review gets a surgical repair whatever the counts (owner decision 2026-12-12, issue 1319, replaced the cap of three regenerations); each `/sc:workflow` run still regenerates at most once.

The pin (`tests/skills/test_worker_contract.py:4593-4599`) changes its limit tuple to `("more than six blockers force a full regenerate at the first review only", "every later review gets a surgical repair whatever the counts", "each `/sc:workflow` run still regenerates at most once")`. The date, id and key phrase are unchanged, so `_check_standing_orders` (`:4632-4645`) still holds.

## 7. Tests

All in `tests/skills/test_workflow_remediation.py` unless named otherwise. "Fails today" means it fails on the current code.

| Test | Asserts | Fails today |
|---|---|---|
| `test_route` rows (`:20-48`) changed | `(4,0,0,regenerated_already)` gives `surgical`; `(0,20,30)` gives `regenerate`; new `(0,0,3)` gives `medium` | yes |
| `test_route_more_than_six_blockers_first_review_only` (renamed from `:63-113`) | first-review rows kept; every `regenerated_already`/`regenerations` row gives `surgical`, false | yes |
| `test_route_later_review_never_regenerates` | for B in 1, 4, 7, 20; H in 0, 6; M in 0, 10; each of the four "later" signals: never `regenerate` | yes (TypeError or `regenerate`) |
| `test_route_medium_pass` | rows 2, 3, 11, 12, 13 of the truth table; `(0,0,0)` gives `none` | yes |
| `test_route_fix_cycle_cap` | rows 15, 16; `FIX_CYCLE_CAP == 2` replaces `test_the_regeneration_cap_is_three` (`:116-117`, deleted) | yes |
| `test_route_forced_regenerate_after_first_review_escalates` | row 17, with and without `owner_order` | yes |
| `test_route_rejects_bad_fix_cycles` / `..._non_bool_medium_pass_used` | ValueError | yes |
| `test_cli_takes_regenerations_and_owner_order` (`:147-155`) | `--regenerations 3` with B 8 gives `surgical`; new `--fix-cycles 2` gives `escalate`; `--medium-pass-used` parses | yes |
| `test_the_link_calls_of_a_regenerate_chain_reach_the_cap` (`:1172-1200`) renamed `..._mark_later_reviews` | the counter still reaches 3; `route(7,0,0,regenerations=3)` gives `surgical` | yes |
| `test_place_medium_route_writes_and_carries_the_flag` | `place --route medium` writes `remediation_route: medium` and `medium_pass: used`; a later surgical `place` carries `medium_pass: used`; a malformed value refuses with nothing written | yes |
| **`test_review_sequences_walk_route`** (scenario) | walks whole sequences through `route()`, carrying `fix_cycles`, `regenerated_already`, `regenerations` and `medium_pass_used` as the coordinator would: (A) M 3 gives medium, final 0/2 gives none; (B) 0/0 gives none; (C) M 10 gives regenerate, then B 7, B 2, B 1 give surgical, surgical, escalate; (D) B 2 surgical, 0/4 medium, final B 1 surgical, 0/5 none; (E) B 8 regenerate, 0/10 medium, final 0/1 none; (F) B 1 surgical, B 1 surgical, 0/3 medium, final B 1 escalate. Asserts `regenerate` appears at most once and only at step 1, and `medium` at most once | yes |
| prose pins `:1091-1124` updated | the new usage line, the regenerate bullet, the stop definition `escalate` wording; asserts "until the counter reaches the cap of 3" is absent | yes |
| `test_remediation_ref_has_medium_pass_and_final_review` | section 2a exists; the Medium brief sentence; "outside the cap of 2 fix cycles"; the final-review brief sentence | yes |
| `tests/skills/test_worker_contract.py` O8 tuple | new limits | yes |
| `tests/agents/test_workflow_reviser_readonly.py::test_agent_names_one_grade_per_brief` | "never both", "every Note finding always" | yes |
| `test_review_severity_rule.py`, `test_implement_severity_static.py`, `test_review_severity_mapping.py` | unchanged; pass through the substring-preserving wording | no edits |

## 8. Files and sync

| File | ~lines | In allowed list |
|---|---|---|
| `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | 45 | yes |
| `tests/skills/test_workflow_remediation.py` | 150 | yes |
| `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` | 35 | yes |
| `src/superclaude/skills/sc-workflow-protocol/SKILL.md` | 3 | yes |
| `src/superclaude/agents/workflow-reviser.md` | 6 | yes |
| `tests/agents/test_workflow_reviser_readonly.py` | 8 | yes |
| `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` | 1 + 4 | yes |
| `src/superclaude/commands/workflow.md` | 2 | yes (named in summary) |
| `src/superclaude/output-styles/pragmatic.md` + 11 copies | 2 + 11 | yes |
| `docs/developer-guide/review-severity-rule.md`, `docs/designs/surgical-remediation.md` | 1 + 1 | yes |
| `docs/user-guide/commands.md` | 1 | **no**: its line 829 becomes false; gap G1 |
| plugin mirrors: `plugins/superclaude/skills/sc-workflow-protocol/{SKILL.md,refs/remediation.md,scripts/remediate.py}`, `plugins/superclaude/agents/workflow-reviser.md`, `plugins/superclaude/commands/workflow.md` | byte copies | the first three yes; the last two **no**, but they are byte-equal today (checked with `cmp`), and the reviser one is pinned |

**Order of work** (each step is test-first, so a failure points at one layer): (1) the `route()` tests, then `route()` and CLI; (2) the `place --route` and carry tests, then `place` plus the reader extraction; (3) the scenario test; (4) `refs/remediation.md` and `SKILL.md` with their pins; (5) the reviser agent and its test; (6) O8 and its pin; (7) S2, the Medium bullet and the 11 copies in one commit; (8) `commands/workflow.md`, the docs; (9) mirrors.

**Verification:** `uv run pytest tests/skills/test_workflow_remediation.py tests/agents/test_workflow_reviser_readonly.py tests/skills/test_worker_contract.py -q`, then `uv run pytest tests/skills/test_review_severity_rule.py tests/skills/test_implement_severity_static.py tests/skills/test_review_severity_mapping.py -q`, then `uv run pytest tests/skills tests/agents -q`, `make lint`, `make sync-dev`, `make verify-sync`. Then `git diff --stat -- tests/skills/test_implement_severity_static.py` must be empty, and `cmp` each src/plugin pair. `make sync-dev` writes only the dev mirror (`Makefile:110-130`); the plugin copies are refreshed by a byte copy from `src/`, which is never staged from the dev mirror.

## 9. Risks and rejected alternatives

1. **The coordinator passes a stale flag.** A forgotten `--fix-cycles` on a later review makes it look like a first review only if every other signal is also absent (no regeneration, no Medium pass). The consequence is then a possible regeneration after a surgical cycle. Mitigation: the scenario test, plus the rule in section 2a that the coordinator prints the four flags with each route call. Rejected: making `route` read the contract itself, which would break "route writes nothing and takes no `--root`" (`remediate.py:1318`).
2. **A clean plan fails because of the Medium pass.** A new blocker in the final review at `fix_cycles == 2` ends in `escalate`, so a plan that passed now carries FAIL. Rejected alternative: auto-rollback (`release` plus `restore` to the pre-pass package). It would work mechanically, because the leaf holds only `place` output (`remediate.py:767-799`), but it changes the owner's "within the existing caps" outcome; listed as OQ-2.
3. **Copies in other loops carry a workflow-only clause.** rf-qa and the QA prompts now mention `/sc:workflow`. A reader could misapply it; the cost is noise, not behaviour, because the clause names its one loop. Rejected: decoupling the copies from canonical S2.
4. **Deleting `REGEN_CAP` removes a named safety constant.** The bound is now structural (`regenerations == 0` is required to regenerate). A hand-made package without the key can still regenerate once per run on every new run. Consequence: unbounded across runs, but each run is started by a person or coordinator. Rejected: keeping the constant as dead code (debt with a misleading test).
5. **The Medium brief is a second brief text.** It lives in `refs/remediation.md`, not in the shared prompts file, so the two briefs can drift in their safety sentences. Rejected: editing `document_review_loop_prompts.md`, which `:66` says is reused as written and which other loops read.
6. **The final review reuses the RE-REVIEW prompt with an overridden count.** The "review N of 3" wording is replaced in the brief. If the reviewer follows the prompt file over the brief, its report header is wrong, but the routing is still decided by the script's flags.
7. **Plugin mirror drift.** No `make` target refreshes `plugins/` from `src/` (UNVERIFIED beyond `Makefile:110-130`), so a missed copy ships the old reviser text. Only the reviser mirror is test-pinned.

## 10. Open questions

- **OQ-1: H >= 6 with zero blockers at the first review.** REQ-1319008 lists "six or more HIGH labels" as a regeneration trigger, but the owner's zero-blocker addition names only M >= 10. This variant routes B 0, H 6, M 0 to `none` (and to `medium` when M >= 1). Settled by: the owner's reading of REQ-1319008's parenthesis.
- **OQ-2: at-cap failure after the Medium pass:** escalate, as this variant does, or roll back to the passing pre-pass package. Settled by: the owner.
- **OQ-3: a `--revise` run on a surgically placed package with no `regenerations` key** counts as a first review here and may regenerate. Settled by: the owner saying whether "first review" is per run or per package chain. If per chain, `route` also needs a "has `supersedes`" signal.
- **OQ-4: how the plugin mirrors are normally refreshed** (a build script, a hook or by hand). Settled by: reading `scripts/build_superclaude_plugin.py` (UNVERIFIED) and the commit that last changed `plugins/superclaude/agents/workflow-reviser.md`.
- **OQ-5: whether reflect's findings block reliably carries Medium ids on both the reflect and the panel path.** Settled by: reading a real Wave 4 report with Medium rows; the skip-and-record fallback of step 6 covers a miss.
- **OQ-6: overlap with issue 905** (opt-in Medium repair). Out of scope here; settled by the coordinator closing or narrowing 905 after this merges.
