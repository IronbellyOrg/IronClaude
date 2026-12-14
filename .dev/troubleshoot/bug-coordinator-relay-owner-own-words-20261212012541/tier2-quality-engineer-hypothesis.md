# Hypothesis: the relay text accepts two relay forms the owner's story refuses (no date in `<what>`, any coordinator), and the pin test never reads the `<what>` rule, so none of this can fail it

**Agent**: quality-engineer (run as `troubleshoot-analyst`)
**Tier**: 2
**Timestamp**: 2026-12-12T01:34:00Z
**Cause class**: Other (incomplete rule text plus a pin test that checks only part of it; a documentation defect, not a code defect)
**Claim class**: `doc_contract`
**Evidence class**: `source_static`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: conflicts
runs-in=worker Claude session

Producer citation: `producers.md` has 0 rows. The producer-citation check is skipped for that reason. The claims rest on `file:line` citations the worker read. The worker could not run the tests; every statement about which assertions pass or fail comes from reading `tests/skills/test_confirmation_channels.py` against the live text.

## Claim

Option (b) is the primary claim. The reported refusal cannot recur, because today's text accepts a relay that quotes the person's words and names the scope. Two relay forms are still accepted today although the story refuses them. One has no date in the Ruling line's `<what>` field. The other comes from any coordinator, not the one that owns the worker. The text also never says which session records the Ruling when the worker's brief says `--unattended`. The pin test (option c) reads only the WC-3 definition. It never reads the `<what>` rule, so it cannot catch any of these. That is a consequence of the missing requirements, not a separate defect.

## Evidence

- E1 Date. `WORKER-CONTRACT.md:60` says clause (c) is recorded with "the time". `WORKER-CONTRACT.md:64` says "...the relaying coordinator's name, or the answer row id (dashboard) and the date". "And the date" can attach to the dashboard alternative alone. `ledger.md:68` says `<what>` carries "the person's words as relayed and the relaying coordinator's name". `qa.md:256` says the same. The `ledger.md:208` relay example has no date. A worker that follows `ledger.md:68` records no date, and nothing refuses that.
- E2 Owner. `WORKER-CONTRACT.md:60` says "from the coordinator's own chat session". That keeps out a relay of a relay, because the coordinator must hold the person's words itself. It does not say which coordinator may relay. `WORKER-CONTRACT.md:79` already names the worker's "own coordinator" as "the owning Run mailbox", but WC-3 never uses it. Correction to the Tier 1 card: WC-18 (`WORKER-CONTRACT.md:387-396`) governs a coordinator asking another project's coordinator, so it does not cover a second coordinator of the same project. Correction to the Tier 1 calibration note: `WORKER-CONTRACT.md:67` and `:79` block `--to` on the worker's own sends. They do not say who may send into the worker's terminal, and `:467-468` shows coordinators using `orca terminal send`.
- E3 Unattended. `WORKER-CONTRACT.md:12` says the mode is selected only by the flag. `:59` says a Ruling halt is reported blocked whatever the policy line says. `:64` and `:66` say the agent in the session that holds the confirmation records the Ruling, and an answer after the worker settled is carried by a new Task. A Task dispatched by a coordinator carries `--unattended` in its `Command:` line. Nothing says whether that Task, or only an attended session, records the Ruling. The grep over `src/superclaude/skills/sc-implement-protocol` found "unattended" only in `SKILL.md:75` and `commit-step.md:89,98`, none on the Ruling. This part is a scope question for #733's UI-20.
- E4 Test blind spot. In `tests/skills/test_confirmation_channels.py` only `WORKER-CONTRACT.md` is read for content. `ledger.md` is read only by `test_no_rule_text_lets_a_coordinator_relay_count` (line 240) and the regex test (lines 251-258). The paragraph pin `_ruling_paragraph` (lines 196-203) returns only the `qa.md` line that starts "A Ruling counts only when it is eligible", which is `qa.md:254`. Nothing pins `ledger.md:68`, `qa.md:256`, the relay example at `ledger.md:208` or the plugin `ledger.md` mirror. The plugin `qa.md` is compared only through that one paragraph (line 217).

## Case table (live text and live test)

Today and Should are decided from the text at HEAD 8ba750f63.

| # | Relay form | Today | Should | Text that decides it | Pinned by |
|---|---|---|---|---|---|
| 1 | Bare "approved" | refused | refused | `WC-3:60`, `:62` (no quote, "generic go-ahead") | `NEVER_COUNTS` (test lines 39-49), `RELAY_QUOTES` (line 37) |
| 2 | Quote, no scope | refused | refused | `WC-3:62` "not specific to the exact scope"; `ledger.md:68` | `NEVER_COUNTS` line 42 |
| 3 | Quote and scope, no date | accepted (`ledger.md:68`, `qa.md:256` ask for no date) | refused, per the story | `WC-3:60` "the time", `:64` ambiguous | nothing |
| 4 | Paraphrase or coordinator summary | refused | refused | `WC-3:62` "own word, inference or summary" | `NEVER_COUNTS` line 41, test lines 132-146 |
| 5 | Dashboard answer row id | counts only once the answer path is released | same | `WC-3:63` | `TIMING` (lines 50-53), `NO_RELAY_GATE` (line 38) |
| 6 | Relay from another coordinator | accepted if it quotes and names scope | refused | no limit at `WC-3:60` | nothing |
| 7 | Own coordinator after a Run rebind, quoting its own chat | accepted | accepted | `WC-3:60` "own chat session" | nothing |
| 8 | Former coordinator after a rebind | accepted | refused (not the Run's coordinator now) | no limit | nothing |
| 9 | Relay quoted from another task's scope | refused | refused | `WC-3:62`, `qa.md:254` | `NEVER_COUNTS` line 46 |
| 10 | Relay delivered as a file | refused | refused | `WC-3:62` "any file", `:64` | `NEVER_COUNTS` line 43 |
| 11 | Silence, "continue" | refused | refused | `WC-3:62`, `qa.md:254` | `NEVER_COUNTS` lines 44-45 |
| 12 | Relay to a brief with `--unattended` | not decided by the text | story: the unattended run never writes the Ruling | `WC-3:59`, `:64`, `:66` | nothing |
| 13 | Person's words generic ("yes"), coordinator names the scope | ambiguous | open (owner call; not in the story decisions) | `WC-3:60` | nothing |

Row 13 is the worker's own edge case. The text does not say whether the person's words or the coordinator's framing must carry the scope.

## Assertions that would fail on the current text if the story decisions were pinned

- A pin for "date in the relay `<what>`" fails on `ledger.md:68`, `qa.md:256` and the `ledger.md:208` example. A loose `"date" in contract` check would pass vacuously on `WC-3:64` ("and the date"), so the pin must target the relay sentence.
- A pin for "the worker's own coordinator, the owning Run" fails on `WC-3:60` and `:64`. The words exist only at `:79`.
- A pin for "unattended never writes a Ruling" fails everywhere in the scoped files.

## Existing phrases that a wording change would break (exact)

- `CHANNELS[2]` (lines 28-31) is checked at line 75 inside `missing_from_contract`. It feeds `test_contract_defines_the_three_channels_the_nothing_else_list_and_the_timing` (95-96) and the exact-list assert at line 162 (`== [TIMING]`) in `test_the_checker_fails_when_a_required_piece_is_removed` (158-172). Changing "the time" to "the date" in clause (c), or inserting an owner phrase, fails both until the constant changes with it.
- `CLAUSE_C_DEFINITION` (lines 60-62) is the exemption in `test_no_rule_text_lets_a_coordinator_relay_count` (240-248). If clause (c) stops starting with "(c) relay, a coordinator's relay of the person's own confirmation", `WC-3:60` matches `RELAY` (line 56) with no negator and the test fails.
- `RELAY_QUOTES` (line 37) and the never-counts item at line 42 break `test_a_relay_counts_only_when_it_quotes_the_persons_words_and_names_the_scope` (125-129) and `test_a_generic_relay_and_the_coordinators_own_word_are_in_the_never_counts_bullet` (132-146) if reworded.
- `test_contract_names_the_owner_rule_and_the_recording_rule` (99-108) pins "the answer row id (dashboard)" (line 107) and "the relaying coordinator's name" (line 108). Splitting `WC-3:64` into a relay sentence and a dashboard sentence must keep both strings.
- `test_qa_points_to_the_definition_and_names_the_three_channels` (175-193) pins the full `qa.md:254` sentence (lines 178-183) and "until then chat and a specific relay count" (184). `test_the_ruling_paragraph_keeps_the_three_channels_and_the_commit_boundary` (206-237) pins the same paragraph and byte-equality with the plugin copy (line 217). Add new sentences next to these. Do not edit inside them. New `qa.md` text must also avoid "src/superclaude" (line 193).
- `test_a_dashboard_response_counts_everywhere_the_person_confirms` (111-122) pins the `WC-3:61` wording and the `WC-17` phrase. WC-17 stays untouched.

The negator test is weak: `NEGATORS` (line 57) matches the substring "never", so a line such as "a coordinator's relay always counts, never mind" passes.

## Proposed Fix

One change in one wording family. Define the owner once in `WORKER-CONTRACT.md` clause (c) and `:64`: the relaying coordinator is the coordinator that owns the worker's Run, and no other coordinator's relay counts. Say the relay record carries the quote, the exact scope and the date in one sentence, and make `ledger.md:68`, `qa.md:256` and the `ledger.md:208` example say the same for `<what>`, with the date added to the example. Leave "which session records it" for the owner's answer on row 12. Mirror to the two plugin copies, then run `make sync-dev` and `make verify-sync`. Leave WC-17 and the typed `--commit-tasks` flag alone.

- `src/superclaude/core/WORKER-CONTRACT.md`
- `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`
- `src/superclaude/skills/sc-implement-protocol/refs/qa.md`
- `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md`
- `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md`
- `tests/skills/test_confirmation_channels.py`

Tests to prove it:

- Update `CHANNELS[2]` to the new clause (c) wording.
- Add a pin on the relay sentence in `ledger.md` and `qa.md` for "date" and for the owner phrase.
- Add a pin that the plugin `ledger.md` equals `src/ledger.md`.
- Add a relay example with a date to the regex test.
- Keep the existing negative cases.
- Add a negative case that fails when "any coordinator" is accepted.

## Confidence

Self-reported confidence: 0.6

- Evidence grounding: 1.0. Every cited line was read by the worker this session.
- Runtime check: 0.5. `doc_contract` with `source_static` evidence; no tests and no worker session were run.
- Symptom coverage: 0.5. The original refusal is gone; the card covers the undecided parts of the owner's decision.
- Reproducibility fit: 0.5. The residual claim is static text and deterministic. The 2026-12-02 refusal cannot be reproduced.
- Fix directness: 0.5. The change touches six files and breaks pinned strings that must change with it.
- Domain coherence: 0.5. Rule text and its pin test are two related domains.

## Risks

- A "coordinator that owns the worker" limit can block a valid relay after a rebind, row 8. Tie the limit to the Run bound at relay time (`WORKER-CONTRACT.md:79`).
- Row 12 may belong to #733, not to this issue. If the owner pins it here, every coordinator-dispatched Task (which carries `--unattended`) can never record a relay Ruling unless an attended session is defined.
- Changing clause (c) breaks the tests listed above until `CHANNELS[2]` and `CLAUSE_C_DEFINITION` move with it.

## If I'm wrong, it's probably because...

Option (a) is right: the owner accepted "quote, words as relayed, coordinator name" as enough, "the time" in `WC-3:60` already covers the date, and the coordinator's own session fixes who sends the relay.

## Falsification standard

Grep `ledger.md` and `qa.md` for the relay recording and find "date" in it, grep `WORKER-CONTRACT.md` clause (c) for the owning Run, or find a test that fails on a relay with no date or from a non-owning coordinator. If any of the three exists, the claim is false.

## Evidence classification

- **Claim class**: `doc_contract`. It depends on what the rule text and its pin test say.
- **Evidence class**: `source_static`. Files read with line numbers; nothing run.
- **Runtime check performed?**: no. The worker has no shell, so the 11 tests were not re-run.
- **If REFUTE verdict, coverage statement**: Not applicable (AFFIRM).

## Alternatives considered

- (a) Nothing left in the text except a live run. Kept as the "if I'm wrong" case. Rows 3 and 6 are accepted today and the story refuses them.
- (c) The test cannot detect the regression, as the primary claim. Rejected as primary: the missing requirements come first and the test gap follows from them. It is in the fix.
- Row 13, a generic quote with a coordinator-named scope. A real edge, but the story does not decide it. Put it to the owner.
- Row 12 as the primary claim. Rejected: it depends on #733 and on which session counts as attended.

## Grounding gaps

- The pin test was not run by the worker, so "11 passed" comes from the parent's own run (tier1-observation.md obs. 1).
- Not read: the architecture reference at lines 719 and 888, the 2026-12-02 issue-1009 transcript, the plugin mirror bodies (only the `relay` counts: 3 in `ledger.md`, 4 in `qa.md`).
- The grep over `WORKER-CONTRACT.md` omitted several long lines, so "no unattended-Ruling sentence" rests on a second grep with patterns for write and record phrases, which matched only lines 59, 64 and 469.
- Diagnosability verdict: not run by the worker.
