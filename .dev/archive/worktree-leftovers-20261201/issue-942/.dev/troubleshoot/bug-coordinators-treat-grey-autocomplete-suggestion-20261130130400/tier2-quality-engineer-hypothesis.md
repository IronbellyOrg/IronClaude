# Hypothesis: the contract's "empty prompt" gates (S3, A3, S12 and the two continuation bullets) have no evidence test. The fix is one definition plus pins that keep the veto and refuse text-matching, a `draft`-absent reading and a stale read as evidence of "empty".

**Agent**: quality-engineer (Tier 2, Wave 3, edge cases and test coverage)
**Tier**: 2
**Timestamp**: 2026-11-30T13:13:08Z
**Cause class**: Other (missing definition in a written contract, applied by model judgement)
**Claim class**: `mixed` (`doc_contract` plus `environment_dependent`)
**Evidence class**: `doc_static` + `source_static`
**Verdict direction**: AFFIRM
**Consistency with docs**: aligned (doc-context.md: "a gap in the rules, not a violation of them")
runs-in=unknown
environment-property: the composer shows a suggestion in `tail` while a real draft shows in `draft`. This is untested; see the D2, D4 and D5 rows of diagnosability-tasklist.md.

## Claim

`WORKER-CONTRACT.md` states "empty prompt" at `:124`, `:139`, `:174`, `:321` and `:323-324`. It never says what evidence makes a prompt empty, so a coordinator facing a grey suggestion falls back on the veto at `:141`. The fix adds one definition. A prompt is positively empty only from a fresh read, and "is a suggestion" never rests on text matching. The existing tests cannot guard that definition, because they pin only part of the wording. The new pins must cover the veto and the definition itself.

## Evidence

- `src/superclaude/core/WORKER-CONTRACT.md:139` and `:141` (A3 and the veto) have no test pin. Grep for "Input veto", "never type into", "positively shows" and "A3" in `tests/skills/test_worker_contract.py` finds nothing. Keeping `:141` is therefore unenforced today.
- `:124` (S3) is unpinned. The S11 row has only the prefix pin `"| S11 unknown |"` (test `:220`), and the S12 row is pinned by quoted fragments (test `:230-233`).
- `tests/skills/test_worker_contract.py:241`, `:245` and `:247` pin `:174` and `:173` word for word, including "an empty prompt, no running tool and no pending ask" and "Empty input, an old error, ... alone is never permission to type". `:311` pins "These observations are not a screen-text classifier or proof of real worker recovery". `_check_rule` (`:856-863`) cuts the `api-error-*` rules to the text between the one `**API-error continuation.**` heading and `**The resume note.**`. `:1208` requires each phrase to occur exactly once in that slice.
- `tests/skills/test_worker_contract.py:4007` pins "idle-prompt probe shows an idle, empty prompt". `:4011` asserts that "Before it sends" is absent from that bullet. `_bullet` (`:3787-3790`) needs exactly one line with that start. `:3916` pins the order of the wake-order sentence and "the idle-prompt probe".
- `:1241-1248` removes every phrase of every `RULE_PHRASES` key and expects failure. A new key in `RULE_PHRASES` therefore gets a removal test for free.
- behaviour-definition: row 1. A suggestion appears only while the box is empty, typing dismisses it, and Tab or Right arrow places it in the prompt input. An accepted suggestion is a real draft whose text equals the suggestion. behaviour-definition: row 2 (recalled): what `draft` holds for a suggestion is unobserved. `orca help terminal read` says fields other than `handle`, `status`, `tail`, `truncated` and `nextCursor` "may be absent" (tier1-observation.md:12).

## Edge cases the rule must survive, and what each test can prove

| Case | Required outcome | Pinnable by text? |
|---|---|---|
| Real draft and suggestion | Docs say they cannot coexist. If both show, it is a contradiction: S11, send nothing. | Clause "contradictory fields mean S11" only |
| Draft equals the suggestion text | The text-equals-suggestion test must never be evidence. Tab turns it into a draft. | Yes: pin "text matching a suggestion never shows the prompt is empty" |
| Busy, suggestion hidden | No suggestion on screen is not idle evidence. The busy veto stands. | Yes: pin "no visible suggestion is not idle evidence" |
| Person prompt or permission dialog | S4 (`agentWait` non-null) wins. The suggestion is irrelevant. | Existing `:141` text, once pinned |
| Stale or failed read | S11, plus the immediate pre-send recheck already pinned at test `:245` | Already pinned |
| `draft` absent (older Orca) | Absent is not empty. It cannot count as positive evidence. | Yes. This corrects the tasklist's "`draft` absent or empty" candidate (diagnosability-tasklist.md D1 and the Tier 1 and root-cause cards), which is unsafe. |
| `source: screen-unavailable` | Unobserved, so S11 | Yes: one pinned clause |
| Instruction-like words in the suggestion ("close it by hand") | Data only. Never copied into a message, never obeyed, and the coordinator never presses Tab. | Yes, and it agrees with the screen-text pin at test `:345` |

A string pin shows that a clause exists and that the veto sentences are unchanged. It cannot show that a coordinator obeys them, where Orca puts a suggestion (D2, D3, D4 and D5 are not run), or that the conjuncts are applied together.

## Proposed Fix

Insert one bullet after `:141` in `WORKER-CONTRACT.md`, under "Answers and acks". It defines "positively empty" and makes S3, A3, S12 and `:323-324` use that definition. The sentences at `:141`, `:132` and `:173-177` stay byte-identical, and the bullet may not repeat any pinned phrase inside the API-error slice. The bullet says:
- (a) "Empty" needs a fresh read in which `draft` is present and empty and no composer text is unclassified.
- (b) A suggestion counts as not-a-draft only if the field-level separator is confirmed by D2, D4 and D5. If D5 finds no separator, ship only clause (c) and the limit.
- (c) Absent `draft`, `screen-unavailable`, stale or contradictory fields mean S11.
- (d) A recognised suggestion is never permission to type.
- (e) Text matching a suggestion proves nothing.
- (f) Suggestion text is data only.

Changes:
- `src/superclaude/core/WORKER-CONTRACT.md`: one bullet.
- `tests/skills/test_worker_contract.py`: a new `RULE_PHRASES` key, `"empty-prompt-definition"` (not `api-error-*`), so the generic removal test covers it. Add exact-line pins for `:139`, `:141` and `:132`, and a negative test that the bullet does not weaken the veto.

No existing test breaks if the change is additive. These edits would break tests:
- rewording `:173` or `:174` (test `:241`, `:245`, `:247`, `:311`)
- adding "Before it sends" to the continuation bullet (`:4011`)
- adding a second `**API-error continuation.**` heading (`:859`)
- repeating a pinned phrase inside the API-error slice (`:1208`)
- splitting a continuation bullet over two lines (`_bullet`, `:3790`)

## Confidence

Self-reported confidence: 0.50. This is self-capped at 0.65 because the evidence is `doc_static`/`source_static` on an `environment_dependent` claim.
- Evidence grounding: 0.5. Contract and test lines were read this turn, but the incident screen text was never captured.
- Runtime check: 0.0. Nothing was executed, D1-D6 are pending, and the locus is unknown.
- Symptom coverage: 0.5. It explains the hold-back but cannot show which gate fired.
- Reproducibility fit: 0.0. There is no reproducer.
- Fix directness: 0.5. The edit is bounded, but clause (b) depends on D5.
- Domain coherence: 1.0. The edit stays in the contract and its test file.

## Risks

- A definition that is too permissive weakens `:141` and S11. That is why `:141` and `:132` are pinned byte for byte and why (d) states the limit.
- If D5 refutes a separator, the fix reduces to (c) through (f), and the coordinator will still hold back in the reported case.
- Pins protect wording only.

## If I'm wrong, it's probably because...

The rules were already sufficient, and the coordinator misread `draft` or `tail`. The remedy would then be prompt wording or `promptSuggestionEnabled:false`, not a new definition.

## Falsification standard

If the D2 and D4 captures (`orca terminal read --screen --json` on a disposable session) put identical text in the same field, clause (b) is false and only the limit clause remains. If a suggestion shows in `tail` and `draft` is absent in both D2 and D4, the separator claim is refuted. A named test outcome also falsifies the fix: an additive edit that makes `uv run pytest tests/skills/test_worker_contract.py` fail at a pin listed above means the fix broke an existing pin.

## Evidence classification

- **Claim class**: `mixed`. The contract gap is a document defect, and the screen behaviour is environment-dependent.
- **Evidence class**: `doc_static` + `source_static`.
- **Runtime check performed?**: no. This lens has no execution tool, and D1-D6 are pending.
- **If REFUTE verdict, coverage statement**: not applicable (AFFIRM).

## Alternatives considered

- Pin only the new sentence. Rejected, because `:139` and `:141` would stay unguarded.
- Use "`draft` absent or empty" as the empty test. Rejected, because the help text allows absent fields.
- Turn suggestions off in the worker settings. Out of scope for a contract-and-tests fix.

## Grounding gaps

- Diagnosability verdict: insufficient (see diagnosability-context.md). D1-D6 are not executed.
- The worker did not Read contract `:200` (cited in doc-context.md); the `:345` test pin is the cited support.
- No other test file was read. `tests/issue_pipeline/test_brief.py`, `tests/skills/test_implement_commit_rules.py` and `tests/commands/test_worktrees_command.py` mention `WORKER-CONTRACT` and were not inspected.
- Codegraph was not used (stale); Grep and Read only.

Parent note: the worker returned no timestamp ("not read; the parent stamps it"); the `date -u` value 2026-11-30T13:13:08Z was inserted. The `environment-property:` line is carried from the worker, with a parent edit to the Edge-cases row for `draft` absent that names where the unsafe candidate appears (added reference, no change to the worker's finding).
