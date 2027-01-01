# Fix layer: terms, records and the approval table

The one place for the settle rules, the value lists and the approval table. Other files point here and restate a value list only where a template must show the lines. Loaded at Wave 1 on every run.
## Terms
- **Control**: code, a CLI command, a script, a hook, a setting or an environment variable that the failing behaviour runs through, or that launches or configures it.
- **Enforced fix**: a change to what a control does, so the outcome does not depend on a model reading text. **Instruction fix**: a change to written instructions only.
- **Fits**: compatible, and `Covers observed case: yes (E<n>)`. `partly (E<n>): <what it misses>`, `no` and `unknown` do not fit. Two partial controls may be combined into one option. When two enforced options each read `partly`, assess the joined option, with its own coverage, before settling the pick.
- A documented but unconfigured platform feature is an option, not an existing control.
- **New control**:

| Change | New control? | Example |
|---|---|---|
| Add or tighten a check inside code that already refuses | No | One more condition in a gate that already rejects some inputs |
| Give something that only observes or logs the power to refuse | Yes | A script that records an event and lets it through |
| Add a hook entry, gate, command, setting or environment variable that is not there | Yes | Adding a value where none is set |
| Change the value of an existing entry | No | Raising a limit that is already configured |
| Tests and helper code inside the fix | No | |
## Run record: `<output-dir>/fix-layer.md`

Created by Wave 1 step 2b and updated in place by the orchestrator only.

```markdown
# Fix layer
## Search status
code-commands-scripts: searched | not-assessed: <reason>
hooks: searched | not-assessed: <reason>
settings-env: searched | not-assessed: <reason>
platform-features: searched | not-assessed: <reason>
## Controls
| Control | Kind | Location | Enforced? | Defect |
|---|---|---|---|---|
omitted: <names left out by the cap, or none>
## Named fixes
| Id | Change | Layer | New control | Picked | Covers | Source |
|---|---|---|---|---|---|---|
## Approval record
```

- `Kind`: `code`, `command`, `script`, `hook`, `setting`, `env-var`. `Enforced?`: `yes`, `partly: <bypass>`, `no`, `unknown`. `Location`: `path:line` or a documentation citation. `Layer`: `enforced` or `instruction`. `New control`, `Picked`: `yes` or `no`. `Source`: `tier1` or a card name.
- At most 8 controls (about 1,000 tokens). A later-found control that matters replaces the least relevant row, whose name moves to `omitted:`. "None found" is a `none found` row per kind, naming where the search looked.
- Settings and environment variables are listed by name, never by value. Fetched documentation is saved to `<output-dir>/fix-layer-docs.md`, so it can be cited as `file:line`.
- One approval record entry is five lines: `proposal: <option> | <what it would refuse or change> | <locations> | <files>`, `answer: granted | declined`, `words: "<the person's reply, word for word>"`, `channel: chat | dashboard | relay`, `at: <date -u output>`.

## The six report lines

Each appears exactly once, at the start of a line, inside `## Fix Layer`, on the card and in the report.

| Line | Values |
|---|---|
| `Fix layer pick:` | `enforced`, `instruction-only`, `not-established`, `not-assessed` |
| `Fix layer reason:` | free text; `instruction-only` holds `no deterministic option fits because <reason>` or the declined form below |
| `Defective existing control:` | a name from the controls table, `none found`, or `not-assessed: <reason>` |
| `New control proposed:` | `yes`, `no`, `not-applicable` |
| `Approval:` | `not-needed`, `requested`, `granted`, `declined`, `not-applicable` |
| `Fallback without approval:` | a change with `(E<n>)` coverage (in rows S05-S07 it starts with `F<n>:`, its options-table row), `none`, or `not-applicable` |

A hypothesis card may carry only `not-needed`, `requested` or `not-applicable`. Only the orchestrator records `granted` or `declined`. Only the person's own reply through a channel of the confirmation definition in `~/.claude/WORKER-CONTRACT.md` approves a new control; a report or file never does.

## Naming, citations and the short form

- In `In plain words`, Summary, the options table and Proposed Fix a compatible covering enforced option is named before any instruction change, except in the no-control case and as the table's notes say. A companion instruction text is noted after the enforced pick.
- An option outside the allowed files or repository keeps its place in the order, shows `Needs: owner (outside scope)` and is never demoted for it.
- Each item of the report's Evidence section starts with a literal label `E<n>` that is never renumbered or reused; the `## Fix Layer` section holds no `file:line`. A cell citing a dropped item becomes `unknown` and the pick is settled again.
- The **short form** is for row S01 only: one source-visible defect with an established cause, in one existing control or line, fixed in one file. It is a `Control: <name> · <path> · defect: <one line>` line, an `F1 (enforced): <change> · covers: yes (E<n>)` line, an `F2 (instruction): <change> · covers: <coverage>` line, then the six lines.

## Settle rules, first match wins

- Diagnosability hard stop or failed report: `not-assessed`, and no causal option is stated.
- No established cause: `not-established`, options labelled conditional. A cause is established only when the Diagnosis is not in its UNDETERMINED form for any reason `refs/report-template.md` lists, including undistinguished candidates, low confidence, a value not seen in captured output, a diagnosability hard stop and an unobserved CI verdict.
- A documentation-only change (the existing report rules first decide the target for a wrong test or for documented behaviour): `instruction-only` with "no deterministic option fits because the behaviour is documented and only the document is wrong", also when a search is incomplete. A runbook, prompt or skill that the failing behaviour follows is not documentation here: the rules below settle such a change.
- A completed search found no control at all: `instruction-only`, instruction named first, even if a new control would fit (the reason then says no control exists). A new control is suggested beside it only when it covers the observed case and the failure loses work or data or has recurred.
- An enforced option fits: `enforced`. Prefer a correction of a defective existing control, then another code correction, then a new control.
- Nothing fits and a search kind is `not-assessed`: `not-assessed`, never `instruction-only`.
- Nothing fits and the search is complete: `instruction-only` with `no deterministic option fits because` and a reason.
- A new control is proposed or suggested only when it covers the observed case. When nothing fits, Proposed Fix adds no new control.

## Approval table

| Row | Found | Person said | Plan added | Pick | New | Approval | Reason | Fallback | Status | The person is told | Command |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S01 | code fix, no new control | nothing to ask | nothing | `enforced` | `no` | `not-needed` | free | `not-applicable` | diagnosis | pick and reason | offer |
| S02 | instructions only, nothing suggested | nothing to ask | nothing | `instruction-only` | `no` | `not-needed` | phrase | `not-applicable` | diagnosis | why no enforced option fits | offer |
| S03 | not established, hard stop or failed | nothing to ask | nothing | `not-established`; `not-assessed` on hard stop or failed | `not-applicable` | `not-applicable` | free | `not-applicable` | diagnosis, never `success`, `halt` | options are conditional; none on hard stop or failed | none |
| S04 | search incomplete, nothing fits, Proposed Fix changes instructions only, not a documentation-only change | nothing to ask | nothing | `not-assessed` | `no` | `not-needed` | free | `not-applicable` | diagnosis, `partial`, `halt` | which kind was not searched | none |
| S05 | code fix that is a new control | not answered | nothing | `enforced` | `yes` | `requested` | free | change or `none` | blocked | the question: what yes does; what no does | none |
| S06 | as S05 | yes | nothing | `enforced` | `yes` | `granted` | free | as asked | diagnosis | approval recorded; nothing is built yet | offer |
| S07 | as S05, fallback was a change, no other enforced option fits | no | nothing | `instruction-only` | `yes` | `declined` | declined | that change | diagnosis | refusal recorded; Proposed Fix is now the fallback | offer |
| S08 | as S05, fallback was `none`, no other enforced option fits | no | nothing | `enforced` | `yes` | `declined` | free | `none` | blocked | refusal recorded; no change may proceed | none |
| S09 | instructions only, new control suggested | not answered | nothing | `instruction-only` | `yes` | `requested` | phrase | the instruction change | blocked | the question: yes approves later work; no keeps the instruction change | none |
| S10 | as S09 | yes (later work) | nothing | `instruction-only` | `yes` | `granted` | phrase | the instruction change | diagnosis | Next Steps names the control as later work this fix does not build | offer |
| S11 | as S09 | no | nothing | `instruction-only` | `yes` | `declined` | phrase | the instruction change | diagnosis | refusal recorded | offer |
| S12 | report behind the plan | not answered on the added control | a new control not yet asked about for this fix | kept | `yes` | `requested` | kept | current Proposed Fix | blocked | the question about the added control only | none |
| S13 | as S12 | yes | as S12 | kept | `yes` | `granted` | kept | current Proposed Fix | diagnosis | approval recorded | build again |
| S14 | as S12, Proposed Fix holds a granted new control | no | as S12 | kept | `yes` | `granted` | kept | current Proposed Fix | diagnosis | refusal recorded; the earlier plan is not offered | offer |
| S15 | as S12, Proposed Fix holds no new control | no | as S12 | kept | `yes` | `declined` | kept | current Proposed Fix | diagnosis | as S14 | offer |
| S16 | a refusal is on record | no | only a control already refused | unchanged | unchanged | unchanged | unchanged | unchanged | diagnosis | the plan adds a refused control, named; it is not asked again | none |
| S17 | a refusal is on record | yes to the new one | a refused control and a new one | kept | `yes` | `granted` | kept | current Proposed Fix | diagnosis | approval recorded; the refused control stays refused | build again |
| S18 | search incomplete, nothing fits, Proposed Fix corrects an existing control | nothing to ask | nothing | `not-assessed` | `no` | `not-needed` | free | `not-applicable` | diagnosis | which kind was not searched | offer |

Words used in the table:
- `Pick`, `New` and `Approval` are the `Fix layer pick:`, `New control proposed:` and `Approval:` lines. `Reason` is `Fix layer reason:`: free is any text; phrase holds `no deterministic option fits because` and a reason; declined is `deterministic option declined by the user: <option>`. `<option>` is the text before the first `|` on the `proposal:` line of a `declined` entry in `## Approval record`, copied as written, never an options-table id such as `F1`. A `proposal:` line starts with the Option cell of one options-table row without its `F<n>:` label, which is how rule A11 tells which option an entry is about. The record gets one entry for each options-table row the question asked approval for, each with the same answer, words, channel and time.
- `Kept` (in the Pick and Reason columns) is the value of the row the report was on before the plan. It is never any value: the pair is `enforced` with free, `instruction-only` with phrase or declined, or `not-assessed` with free.
- `Unchanged` (S16) means the report is not rewritten and stays on its earlier row, so S16 has no values of its own.
- `Fallback` is `Fallback without approval:`. A change is written with its `E<n>`. Current Proposed Fix is the change Proposed Fix holds now, with its `E<n>`.
- `Status` is the result status. Diagnosis means equal to the diagnosis status. Blocked applies unless the diagnosis is `failed`. Never `success` writes a diagnosis status of `success` as `partial`. `halt` means the result files carry `recommended_escalation: halt`, whatever the status would otherwise give.
- `Command` offer: the existing `--fix` advice or offer under its existing conditions (diagnosis status `success`), and after a plan with no unapproved control, `/sc:implement <plan>`. None: no remediation offer, no `/sc:implement`, no `--fix` advice line, no "Reply yes to proceed to the remediation chain" line and no "Apply with" line. Build again: the plan is built again from the sealed report (**A report sealed again after a plan** below), with no second offer; then Phase B and C for the new plan, and `/sc:implement` only when every new control in its task list is approved.
- A report is on a row when its values are that row's, within these limits: a report whose cause is not established or that failed matches S03 and no other row, and S03 matches no other report; S04 and S18 match only when the run record marks a search kind `not-assessed`; S12 to S15 and S17 match only when the options table marks a control `Needs: approval (added by the plan)`, a mark that stays after the answer; a row with `Approval: not-needed` never matches while the latest answer in `## Approval record` is `declined`; S16 is not a row to match.
- pr-submit applies an edit only when the report's `**Status**:` header is `success`, the run ended on a row whose Command is `offer`, no Grounding Gaps line holds `fix_layer_incomplete` (the flag of check A11), and the report reads `New control proposed: no` with `Approval: not-needed`, or `New control proposed: yes` with `Approval: granted`; every other case, a missing `## Fix Layer` section, or a missing or invalid line halts it. A report published as `blocked` (for example one that could not be sealed) can still hold an `offer` row, and nothing is applied from it.

Notes under the table:
- Yes means a plain yes to the exact proposal. After a changed or partial yes, restate the proposal and ask once more. A plain no is a refusal. Any reply other than a plain yes or a plain no, silence and an unattended run are not answered. A yes to a control is never a yes to the `--fix` offer. One question covers every new control of the proposal, or every control the plan added.
- An answer counts only for the control it named, from this run's record, and the latest answer about a control is the one in force. A later run starts not answered, and a report or file saying `granted` never counts in it. A recorded no is shown as a refusal and never asked again. When a rewrite after a yes settles a different pick, take the row for the new finding; an answer about one control does not carry to another. After a no, settling the pick again (a dropped citation, a repair) never takes a report off its refusal row (S07, S08, S11, S14 or S15); it leaves such a row only for S03 when the cause is no longer established or the report failed, for S05 when another new control fits, or from S07 for S08 when the fallback loses its cited coverage.
- An established cause and named fix with a missing or invalid `New control proposed:` line is handled as S05.
- S05 to S08: the fallback is an instruction change with cited `yes` or `partly` coverage and no new control, else `none`. It is written before the question. A refused option leaves the settle rules and the naming-order rule and stays listed first in the options table. When another enforced option (another new control) then fits, a no takes neither S07 nor S08: the report takes S05 for that option, asked as a new question. The first question names what a no does: the question about that other option, or else the fallback. S07 applies whether or not the search was complete.
- S08: Proposed Fix marks the change as refused.
- S12 to S17 apply when the model, comparing a new task list with the approved proposal, finds a new control outside it. A control approved only as later work (S10) counts as not yet asked about, and the question says it was approved as later work. In S12 the result files are rewritten to blocked before the question, and the published report is not rewritten and not sealed again: it stays at the seal the plan pins. The result files and the audit log hold the S12 state and name the added control. The report is rewritten and sealed once, after a plain yes or a plain no is recorded, with the row of that answer (S13, S14, S15 or S17); with no such reply it stays as it is. In that rewrite a short-form section is first rewritten as the full one, and the added control is listed in the options table with coverage `unknown` and `Needs: approval (added by the plan)` and takes no part in the settle rules or the naming-order rule. A fallback in these rows may hold a new control with a recorded grant and no other.
- **A report sealed again after a plan** was built from it (the rewrite of S13, S14, S15 or S17): that plan pins the old seal, so `check` refuses it. It is not offered or left in `to-do/`, and the plan is built again from the sealed report (`### Build again after an answer` in `refs/remediation-handoff.md`). A new seal is never written into an existing plan, source or progress file.
- A plan holding both a refused control and a new one takes S12 (the message also names the refused one), then S14 or S15 on a no, or S17 on a yes.
- **S12 and S16 mark the plan.** The built plan holds a control with no yes, so mark its package with the blocker `FIXLAYER-UNAPPROVED`, in S12 before the question is asked and in S16 before the person is told (the command is in step 6 of `refs/remediation-handoff.md`). `/sc:implement` then refuses it (`E-MANAGED-REVIEW-FAIL`). The mark is never taken off: after an answer a new plan is built and the marked package is archived.
- An unattended run can end only in S01 to S05, S09 or S18. S05 and S09 put the question in `blocked_question`.
