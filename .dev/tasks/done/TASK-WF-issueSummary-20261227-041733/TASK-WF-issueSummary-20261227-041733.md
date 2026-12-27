---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-041733
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Start every /sc:implement retry adviser on the sonnet name (issue 1950)

Source: ./source.md
Goal: The retry rules of the implement skill start every adviser call (both advisers of escalation 1, the critique adviser, both advisers of escalation 2 and the substitute for an unreachable other-family model) on the `sonnet` name, on both ladders; the packaged copy is byte-equal; tests pin the new rule and fail on the old text; the reference page says the same.

## Constraints

- The decision is the owner's own, quoted word for word: "A6 -recomment sonnet" (owner, chat to the coordinator, 2026-12-26 22:03 UTC). No task re-opens it.
- Not in scope: executor and reviewer model choice, any agent file (including `src/superclaude/agents/implement-retry-adviser.md`), the reflect skill, and the family pick logic (which rung and which family each adviser is picked from stays as written; only the name the Agent call is started on changes).
- The line-1 record of every advice file keeps its form `model: <id> family: <claude|gpt> rung: <T1|top> launch: <alias>`: `model`, `family` and `rung` still describe the pick, `launch` is the name passed to the call.
- Edit `src/superclaude/skills/sc-implement-protocol/refs/retry.md` in place inside lines 180-209 only: add no line and remove no line anywhere in the file (it has 526 lines), because `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` cites `refs/retry.md:41` and `refs/retry.md:498` by number.
- Reading of the issue's grep proof, recorded here: after the change the word `opus` stays in `retry.md` only where the text names a rung of the fallback ladder that the executor's own model is matched against (the ladder sentence and the table's executor-tier cell) and in the list of the four values the Agent call's `model` accepts. No sentence about starting or picking an adviser names it.
- Never edit files under `.claude/`; `make sync-dev` writes them and they are never staged. `tests/skills/test_model_alias_policy.py` and `tests/skills/test_implement_adviser_family.py` are not edited: their checks (rung variable names; the GPT spawn-path line and the fallback strings) hold unchanged.
- While building, run only the test files a task names. The full `make test` run happens once, before the commit, after asking the coordinator; it is not part of any task.
- Retry advisers started while executing this plan are started on `sonnet` (coordinator direction, 2026-12-25 brief).

## Phase 1: Pin the sonnet launch rule in the launch test

## Task 1: Rewrite the launch pins and the reference resolver of tests/skills/test_implement_launch_alias.py for sonnet

Covers: REQ-1950002, REQ-1950004

Edit `tests/skills/test_implement_launch_alias.py` only. It pins the "Model ladder" section (lines 180-209) of `src/superclaude/skills/sc-implement-protocol/refs/retry.md`. Change it to expect the new rule text that Task 3 writes:

- `RULE_PHRASE` becomes "is `sonnet` for every adviser"; `T3_SENTENCE` becomes "Every adviser on the primary ladder is launched on `sonnet`, and a pick whose id does not start with `claude-` carries `family-fallback`." (M1)
- `_alias_count_ok` counts `opus`, `haiku` and `fable` (instead of `sonnet`, `haiku`, `fable`), so the Launch alias paragraphs may name `opus` only inside the "takes only" phrase.
- The pin `line-181` requires "`sonnet`" and forbids "`opus`" on the line that starts `**Resolving adviser B.**`.
- A new pin `escalations-differ` requires, inside the Launch alias paragraphs, the exact sentence that says what differs between the two escalations when the launch name is the same: "Both escalations start on the same name, also when the executor itself is on `sonnet`, so they differ by their input and their answer, not by model strength: escalation 2's advisers also read the evidence of the failed attempt 3, and every answer's `differs-by:` line must name a decision that differs from every earlier approach."
- The pin `table` additionally requires that every adviser cell of the four worked-example rows names `sonnet`.
- The mutations are mirrored: "rule sonnet to opus" (fails `launch-rule` and `alias-count`), "sentence sonnet to opus" (fails `region-sentence`), plus one new mutation that deletes the words "also when the executor itself is on `sonnet`, " and fails exactly `escalations-differ`. The other three mutations keep their anchors and expected pins.
- The resolver `plan` returns `launch="sonnet"` for every role on both ladders (the pick fields `id`, `source`, `rung` and `family_fallback` are computed as today); `_t2model01_one_rung_up` uses `launch="sonnet"`. `violations` flags any launch that is not `sonnet` on either ladder and drops the "fallback launch is its rung alias" check.
- A new test `test_every_adviser_launches_on_sonnet_also_for_a_sonnet_executor` asserts, for the fallback ladder with executor tier `sonnet` and for the primary `all-claude` environment with executor tier `T2Model02`, that all five roles launch on `sonnet`, that escalation 1's adviser A pick and escalation 2's picks keep `rung` values as the ladder chose them, and that `failed_pins` does not list `escalations-differ`.
- A new negative control `_opus_launch` (every launch set to `opus`) is added to `test_negative_control_is_flagged`.

Acceptance criteria:
- Run before Task 3 changes the rule text, `uv run pytest tests/skills/test_implement_launch_alias.py -q` fails on today's text: at least `test_every_pin_passes_on_the_changed_text` and `test_every_adviser_launches_on_sonnet_also_for_a_sonnet_executor` fail, which is the at-least-one-test-fails-on-today's-text part of the related-tests criterion; the run summary is saved as `./artifacts/t1-red.md` (written with `superclaude evidence capture --kind pytest`).
- The escalations-must-differ rule for an executor that is itself on `sonnet` is pinned by a test: the pin `escalations-differ`, its mutation, and the new sonnet-executor test exist in the file.
- `test_alias_set_matches_doc`, `test_header_never_states_a_served_family` and the three existing negative controls are unchanged in meaning and need no rule-text change to pass.
- `git diff --stat` shows `tests/skills/test_implement_launch_alias.py` as the only file this task changed outside `./artifacts/`.

## Phase 2: Pin the worked-example table rows

## Task 2: Update the four quoted ladder rows in tests/skills/test_task_workspace_lifecycle.py

Depends on: Task 1

Covers: REQ-1950004

Edit only the tuple of four rows at lines 605-610 of `tests/skills/test_task_workspace_lifecycle.py` (the block under the comment "model ladder: both ladder sentences and the four fallback rows, exactly"). The rows must equal, byte for byte, the rows Task 3 writes into `src/superclaude/skills/sc-implement-protocol/refs/retry.md`:

- `` | `haiku` | 1× `sonnet` | 1× `sonnet` (GPT T1 not launchable, family-fallback) | 2× `sonnet` | ``
- `` | `sonnet` | 1× `sonnet` | 1× `sonnet` (GPT T1 not launchable, family-fallback) | 2× `sonnet` | ``
- `` | `opus` (known) | 1× `sonnet` (top rung) | 1× `sonnet` (GPT T1 not launchable, family-fallback) | 2× `sonnet` | ``
- `` | unknown | 1× `sonnet` (top rung) | 1× `sonnet` (GPT T1 not launchable, family-fallback) | 2× `sonnet` | ``

Every other assertion of the file stays as it is.

Acceptance criteria:
- The four quoted rows in the test are the four rows above; no other line of the file differs (`git diff` shows only those four lines).
- Run before Task 3, the test that holds these rows fails on today's rule text with the first new row named in the assertion message; the run summary is saved as `./artifacts/t2-red.md`. This is a second test that fails on today's text for the related-tests criterion.

## Phase 3: Change the rule text and its packaged copy

## Task 3: Rewrite the adviser launch name in the Model ladder section of the source retry.md

Depends on: Task 2

Covers: REQ-1950001, REQ-1950002

Edit `src/superclaude/skills/sc-implement-protocol/refs/retry.md`, lines 180-209 ("### Model ladder" up to "### Cost and caps"), in place, with no line added or removed:

- Line 188: the parenthesis "(`opus` when it resolves to a `claude-` id)" is reworded so it names no alias: "(when its id resolves to a `claude-` id)".
- Line 192: the sentence becomes "Every adviser on the primary ladder is launched on `sonnet`, and a pick whose id does not start with `claude-` carries `family-fallback`." (M1) The rest of the line, including "Worked example with the fallback ladder:", stays.
- Lines 196-199: the four table rows become the four rows listed in Task 2 of this plan (the executor-tier cells `haiku`, `sonnet`, `opus` (known) and unknown stay; every adviser cell names `sonnet`; the note "so the two escalations still differ" leaves the unknown row because the launch name no longer differs).
- Line 201 ("**Resolving adviser B.**"): "the parent spawns adviser B on `sonnet`"; the words "the header form given under Launch alias below", "`family-fallback: <reason>`" and "This never STOPs and never prompts the user" stay.
- Line 207 ("**Launch alias.**"): the two sentences "On the fallback ladder the call's `model` is the rung's own alias. On the primary ladder the call's `model` is `opus` for every adviser: ..." become one rule for both ladders: "On both ladders the call's `model` is `sonnet` for every adviser: adviser A, adviser B, the critique adviser and both escalation-2 advisers." The non-Claude sentence says "is still launched on `sonnet`" and opens "On the primary ladder, or when no model of the other family can be reached, an adviser whose picked id does not start with `claude-`" (M2). The line then carries the sentence pinned by Task 1: "Both escalations start on the same name, also when the executor itself is on `sonnet`, so they differ by their input and their answer, not by model strength: escalation 2's advisers also read the evidence of the failed attempt 3, and every answer's `differs-by:` line must name a decision that differs from every earlier approach." (This restates lines 91-97 of the same file: advisers read the failed attempt's evidence, the answer carries `differs-by:`, and the parent check fails an empty one.) The phrases "takes only `opus`, `sonnet`, `haiku` or `fable`", "never a full model id" and "`family-fallback: <reason>`" stay, and `opus` appears on this line only inside the "takes only" phrase.
- Line 209: the header form stays byte for byte; the clause "the fallback ladder passes the rung's own alias" becomes "the fallback ladder's rungs are Claude aliases and are picks only".

Lines 182-187, 189-191, 193-195, 200, 202-206 and 208 are not changed. The fallback ladder (`haiku`, `sonnet`, `opus`) on line 182 stays: it is what the executor's own model is matched against and what a pick is recorded from.

Acceptance criteria:
- Every adviser call starts on `sonnet`: the ladder table and the sentence that begins "Every adviser on" say so, and the family-fallback rule for adviser B (line 201) names `sonnet`.
- A case-insensitive search for `opus` in the file prints only: line 182 (the ladder rungs the executor's own model is matched against), the executor-tier cell of table line 198, and the "takes only" list of allowed Agent `model` values on line 207. No printed line says an adviser is started or picked on `opus`.
- The text says what differs between the two escalations when the executor itself is on `sonnet` (their input and their `differs-by:` answer), in the sentence quoted above.
- The file still has 526 lines, and lines 41 and 498 are byte-identical to `git show HEAD:` of the same file.
- `uv run pytest tests/skills/test_implement_launch_alias.py tests/skills/test_task_workspace_lifecycle.py tests/skills/test_implement_adviser_family.py tests/skills/test_model_alias_policy.py tests/skills/test_implement_severity_static.py tests/skills/test_implement_unattended_report.py tests/skills/test_worker_contract.py -q` passes except for the two byte-copy tests that Task 4 owns, which this run does not include; the summary is saved as `./artifacts/t3-green.md`.

## Task 4: Carry the same bytes into the packaged copy and the development copy

Depends on: Task 3

Covers: REQ-1950003, REQ-1950004

Make `plugins/superclaude/skills/sc-implement-protocol/refs/retry.md` byte-equal to `src/superclaude/skills/sc-implement-protocol/refs/retry.md` (apply the same six line edits, or copy the file). Then run `make sync-dev` so the project `.claude/` development copy matches; nothing under `.claude/` is staged.

Acceptance criteria:
- `cmp src/superclaude/skills/sc-implement-protocol/refs/retry.md plugins/superclaude/skills/sc-implement-protocol/refs/retry.md` exits 0: the packaged copy is byte-equal.
- `make verify-sync` passes; its output summary is saved as `./artifacts/t4-verify-sync.md`.
- `uv run pytest tests/skills/test_implement_saved_prompt_rule.py tests/skills/test_implement_evidence.py -q` passes.
- The related-tests run passes: `uv run pytest tests/skills/test_model_alias_policy.py tests/skills -q -k "retry or alias or implement"` exits 0; the summary is saved as `./artifacts/t4-related.md`.
- `git status --short` lists no path under `.claude/`.

## Phase 4: Correct the reference page

## Task 5: Update the "Implement retry ladder" bullet of docs/reference/model-aliases.md

Depends on: Task 3

Edit only line 317 of `docs/reference/model-aliases.md` (the bullet "**Implement retry ladder.**" under "## Known consequences"). Replace "Every primary-ladder adviser launches on `opus`; a picked ID not starting `claude-` gets a `family-fallback` note. Otherwise the separate fallback ladder is `haiku`, `sonnet`, `opus`, and advisers launch with their rung's alias (adviser A can therefore launch on `sonnet`)." with text that matches the changed rule: every adviser launches on `sonnet` on either ladder; a picked ID not starting `claude-` on the primary ladder, and the substitute for an unreachable other-family model on either ladder, get a `family-fallback` note (M2); when the four variables are not all set (M2), the separate fallback ladder is `haiku`, `sonnet`, `opus`, used to match the executor's own model and to record the pick. Replace the closing sentence "This documents the existing workaround; it does not change the ladder or assume current machine-local slot values." with one that still says the page assumes no machine-local slot values and names issue 1950 as the source of the `sonnet` rule. The sentences "The two ladders are never mixed." and "Adviser headers distinguish the requested pick from the launch alias and do not establish which backend served it." stay.

Acceptance criteria:
- Line 317 no longer says an adviser launches on `opus` or on its rung's alias; it says every adviser launches on `sonnet` on either ladder, and each statement on it matches lines 182-209 of `src/superclaude/skills/sc-implement-protocol/refs/retry.md` as changed by Task 3.
- `git diff --stat -- docs/` shows one changed line in `docs/reference/model-aliases.md` and no other file under `docs/`.
- `uv run pytest tests/skills/test_implement_launch_alias.py -q -k alias_set_matches_doc` passes (the page's "takes the aliases" line is untouched).
