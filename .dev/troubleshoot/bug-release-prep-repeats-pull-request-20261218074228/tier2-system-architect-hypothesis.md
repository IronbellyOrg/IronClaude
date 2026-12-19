# Hypothesis: the prep-to-pr-submit call has no declared read-back and the held-draft case has no designated closing sentence, so the model builds the clear command from pr-submit's instruction text

**Agent**: troubleshoot-analyst (lens: system-architect)
**Tier**: 2
**Timestamp**: 2026-12-18T08:00:30Z (stamped by the parent on persisting)
**Cause class**: Other: instruction gap at a component boundary (an undeclared interface between a calling skill and the skill it calls)
**Claim class**: `mixed`. The missing contract is `static_defect`. The model's choice to fill the slot with the command is `runtime_behavior`.
**Evidence class**: `log_evidence` (the captured stream, read by grep) plus `source_static`. The `runtime_behavior` part has no runtime check, so confidence is self-capped at 0.65.
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned. The owner decision, `SKILL.md:75`, and the docs say prep prints no command. The docs are silent on a held draft (doc-context.md:16-20, 36), so the fix adds text and rewords no pinned sentence (doc-context.md:26-30).
runs-in=nested-model-session:isolated-HOME:scratch-repo

## Claim

Prep's other cross-skill call declares what comes back. For the docs update prep "reads nothing else back" and reads only `status` and `report_path` (`SKILL.md:45`, `:66`). Its sibling `sc-release-protocol` names the pr-submit fields it uses (`sc-release-protocol/SKILL.md:62`). Wave 3's call to pr-submit declares nothing, so everything pr-submit loads and prints flows into the model's context. The Return contract then asks for "what the owner does next" (`SKILL.md:80`) and gives the held-draft case no source. The script cannot supply one. `PREP_PR_OPEN` carries no draft word (`scripts/release_prep.py:437-444`), and its list fetch reads only `number,title,state,mergeCommit,baseRefName` (`:352`). The model filled the empty slot from the nearest concrete text, pr-submit's clear command. The general ban at `:75` loses to a specific need that has no other answer. Closing the gap needs a declared read-back plus one fixed command-free sentence for the held case, not a third prohibition.

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | `source_citation` | `SKILL.md:45,66` | The DOCS_SYNC contract is two named fields and "Prep reads nothing else back". Wave 3 has no equivalent for pr-submit. |
| E2 | `source_citation` | `sc-pr-submit-protocol/SKILL.md:283-284` | pr-submit already exposes `merge_guard` (`off`/`released`/`held`/...) and `merge_guard_live` as result fields, so prep can read a categorical and not free text. |
| E3 | `source_citation` | `scripts/release_prep.py:352,437-444`; `tests/release_prep/test_script_rules.py:24-28,105` | The script knows no draft state, and the pinned last-line shape rejects any extra field (`extra=1` is refused). |
| E4 | `log_artifact` | `run.jsonl:726-727` (issue 1374 stage6 folder) | A grep for `gh pr ready` gives 9 hits. Lines 52, 304, 306, 308, 514 and 533 hold only the template (`<N>`, `<REPO>`, `"$REPO"`). The filled literal appears only at 726 and 727, which are one message seen twice. This settles the calibrator's doubt about 304/306/308: they do hold template text. |
| E5 | `log_artifact` | same stream | pr-submit's own held report never printed the filled command before 726. The person first saw it in prep's closing sentences. A rule that says "point at pr-submit's report" would point at nothing here. |
| E6 | `behaviour-definition` | behaviour-definition: row 1 | pr-submit prints the clear command by design (`merge-guard.md:135-140`, `:297-309`), so the text is always in a prep session's context. |

## Proposed Fix

Edit `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` only, with two additions and no reworded line.

1. In Wave 3, add a new sub-bullet after line 75 and before the `Exit:` bullet. It says that from pr-submit's result block prep reads back only `merge_guard` and `merge_guard_live`, and repeats nothing else of its report or instruction text. When `merge_guard` is `held`, or `merge_guard_live` shows a draft, the sentence about the pull request is this one: "The pull request is still a draft that pr-submit holds; the owner marks it ready for review on its GitHub page, checks it and merges it by hand." It adds that no command is printed for it, whether the script or pr-submit printed it, or the model could build it from their text.
2. In the Return contract, after "what the owner does next", add a short clause: for a held draft, that sentence is the one Wave 3 gives.

The text avoids `gh pr`, `integration`, `master`, any new `/sc:` token, any dash and any `E-` code. This keeps clear of `test_release_prep_protocol.py:138-166`, `test_release_prep_recovery.py:127-128`, and the Wave 3 sentence at `test_release_prep_ends_at_open_pr.py:50-57`. That sentence stays verbatim in line 75, which is still inside the two-line window.

How this differs from the Tier 1 fix:
- **Fixed sentence, not a prohibition.** Tier 1 adds a third "do not print" rule on top of two the model already broke. This gives the empty slot a fixed command-free sentence. The model then has no gap to fill from pr-submit's text, and the held case is a lookup.
- **Placed at the data-flow boundary.** It mirrors the DOCS_SYNC read-back (E1), not the Will Not list.
- **No new Will Not bullet.** So `release-prep.md` is not touched, and the bullet-equality test (`test_release_prep_command.py:88-92`) is not triggered. The change stays inside the scoped file.

Tests:
- New, in `tests/skills/test_release_prep_ends_at_open_pr.py`: Wave 3 holds the read-back of `merge_guard` and `merge_guard_live` and the fixed sentence, and the skill text has no `gh pr`.
- Existing, expected to keep passing: `tests/skills/test_release_prep_protocol.py`, `test_release_prep_ends_at_open_pr.py`, `test_release_prep_runs_post_release.py`, `test_release_prep_recovery.py`, `tests/commands/test_release_prep_command.py`.

## Confidence

Self-reported confidence: 0.55 (cap 0.65 applies).

Per-dimension self-assessment:
- Evidence grounding: 1.0. The gap and the template-only prior text are in cited lines (E1-E5).
- Runtime check: 0.5. No executed reproducer; the live re-run is pending and costs about 18 US dollars.
- Symptom coverage: 0.5. It covers the relayed command and the empty slot. It does not explain why the `:75` ban was ignored, and it does not fix the sentence-count overrun.
- Reproducibility fit: 0.5. One captured run.
- Fix directness: 0.5. The edit targets the slot, but its effect on the model is unverified.
- Domain coherence: 1.0. One file, one boundary, and it matches the owner decision.

## Risks

- A model may still add the command. The fix leaves the general ban as it was and adds only the fixed sentence.
- "Marks it ready for review on its GitHub page" is words, but Clay may count it as an instruction. If so, drop the clause after the semicolon. Then the held case only says it is a draft, and the script's "merge PR N in GitHub (the Merge commit button)" line stays misleading for a draft.
- The three-sentence overrun seen at `run.jsonl:726` is addressed only by the designated slot, not by a new limit.

## If I'm wrong, it's probably because...

The model copies concrete next steps from loaded instruction text whatever the skill says, so only a script field that carries the draft word and a `next:` text the model passes through would stop it.

## Falsification standard

Pending, not performed. A live re-run of `claude -p "/sc:release-prep 6.5.0"` on a scratch repo where pr-submit ends `merge_guard: held` refutes this if the final assistant message or result record still holds `gh pr ready` or any other command text with the new text installed. Check only those two records, not the whole stream, because the stream legitimately holds pr-submit's template text (E4). A run with no command that also lacks the fixed sentence shows the read-back is not followed.

## Evidence classification

- **Claim class**: `mixed`. The contract gap is source-readable. The model's choice is runtime behaviour.
- **Evidence class**: `log_evidence` (E4, E5) and `source_static` (E1-E3).
- **Runtime check performed?**: no. The worker runs nothing and the live re-run is pending.
- **If REFUTE verdict, coverage statement**: Not applicable, the verdict is AFFIRM.

## Alternatives considered

- **Script carries a draft word on `PREP_PR_OPEN`.** It is the architecturally cleanest home for state, since the script is the only reader of it (`SKILL.md:29`). Rejected for 1448: it needs a new `isDraft` field in the fetch (`release_prep.py:352`), it breaks the pinned shape (`test_script_rules.py:24-28`), it is outside the SKILL.md scope, and the model still writes its own closing sentences, so the empty slot remains. It is a follow-up.
- **Change pr-submit's held report.** Rejected. The clear command is required (`merge-guard.md:135-140`, `:297-309`, `pr-submit.md:91-95`; behaviour-definition: row 1). E4 and E5 show the model built the command from template text, so changing the report would not have stopped it. Other callers read that report, for example `sc-release-protocol/SKILL.md:62`.
- **Return contract only, binding "what the owner does next" to the line's `next:` text.** Rejected. On a draft it gives only "merge PR N in GitHub (the Merge commit button)", which is wrong for a draft and leaves the owner stuck.
- **Point the person at pr-submit's report for the clear step.** Rejected. E5 shows that report held no filled command in this run.

## Grounding gaps

- Diagnosability verdict: partial (see `diagnosability-context.md`). Nothing records why the model chose the command, so the motive is inferred.
- The stream was searched only by pattern, not read in full. Line identities come from grep prefixes.
- The worker did not read `docs/user-guide/commands.md` or the other docs for held-draft wording.
- The worker ran no tests, and codegraph was not used.
- The producer-citation check is skipped: the datum is a free-text sentence, not an enum token.
