# Hypothesis: the held-draft run copied the clear command because Wave 3 has no rule about what to take from pr-submit's result (the ban at SKILL.md:75 is only a trailing clause), and the script's "merge it" line left "what the owner does next" with no true answer

**Agent**: troubleshoot-analyst (lens: root-cause-analyst)
**Tier**: 2
**Timestamp**: 2026-12-18T07:59:30Z (stamped by the parent on persisting)
**Cause class**: Other: instruction gap (no read-back rule at the point where the called skill's result arrives)
**Claim class**: `mixed`. The gap in the text is `static_defect`. The model's choice to copy is `runtime_behavior`.
**Evidence class**: `log_evidence` for the emission and `source_static` for the gap. The model's motive is not observed, so the 0.65 self-cap applies.
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned (doc-context.md lines 36-38: the owner decision and the Wave 3 sentence both forbid printing a command, and no doc covers a held draft).
runs-in=nested-model-session:isolated-HOME:scratch-repo

## Claim

The unqualified ban at `SKILL.md:75` failed because of where it sits and what surrounds it. It is the last clause of a sentence about the happy state ("Prep ends when its one pull request is open, green and clean"). A held draft is not that state, and Wave 3 has no branch for it. At the point where pr-submit's result comes back, Wave 3 says nothing about what to take from it. By contrast, `SKILL.md:66` limits what is taken from the docs update ("Read back only `status` and `report_path`") and adds "nothing is printed for the owner to run in its place". So everything pr-submit printed, including the clear command, was open material for the Return contract's free sentence "what the owner does next" (`SKILL.md:80`). The script's last line says only "merge PR 1 in GitHub", which is false for a draft. The one concrete next step in the model's context was pr-submit's `gh pr ready <N>`, so the model filled the gap with it. A ban at the output end does not remove that gap.

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | `log_artifact` | `/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.dev/issues/1374/stage6/run.jsonl:726` (seen through grep fragments only; the line is over the read cap) | The final message retells pr-submit's outcome in its own words: "Neither automatic reviewer (Augment, Codex) answered on this scratch repo, and no CI checks ever reported ... so pr-submit kept the pull request as a draft (status `terminal_augment_no_response`, nothing pushed after opening). Next you check it, mark it ready with `gh pr ready 1 --repo clayphi/ic-scratch-1374-prep-test` and merge it by hand; one open gap is ...". Line 727 repeats it (the result record). |
| E2 | `log_artifact` | `run.jsonl` grep for `gh pr ready` (8 matching lines: 52, 304, 306, 308, 514, 533, 726, 727) | Every hit before 726 holds only the template form `<N>` with `<REPO>` or `"$REPO"` (pr-submit and merge-guard text, and doc text at 52 and 304-308). The filled-in literal appears only at 726 and 727. So the model built the command from loaded template text. |
| E3 | `source_citation` | `SKILL.md:75` | "Prep ends when its one pull request is open, green and clean; it is never run again after the merge, and it prints no command for a person to run." The ban is a trailing clause. The sentence describes the clean state, and no text says what to do when pr-submit ends held. |
| E4 | `source_citation` | `SKILL.md:66` | The precedent: "Read back only `status` and `report_path` from its result block ... nothing is printed for the owner to run in its place." It sits at the point where the called skill's result arrives. Wave 3 (`:75`) has no equivalent. |
| E5 | `source_citation` | `SKILL.md:80` | "Above it at most three plain sentences: what was done, which pull request, what the owner does next." Nothing says where the owner's next step comes from. |
| E6 | `source_citation` | `merge-guard.md:297`, `pr-submit.md:91-95`, pr-submit `SKILL.md:283` | pr-submit's own held report is told to "Report the reason and the clear command". It is the more specific and more recent instruction in the session. `merge_guard` (`held`), `status` and `pr_url` are fields prep can read (`SKILL.md:276-277,283`). |
| E7 | `behaviour-definition` | behaviour-definition: row 1 | pr-submit prints the clear command in every held report (`merge-guard.md:135-140`). |

## Proposed Fix

Add one bullet to `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` under Wave 3, after line 75 and before the `Exit:` bullet. The Wave 3 stop sentence stays on its own line, so `test_release_prep_ends_at_open_pr.py:52-57` still passes. The bullet is a read-back whitelist like `:66`, and it supplies the missing next step in words:

> `   - Read back only `status`, `pr_url` and `merge_guard` from the pr-submit result; nothing else it printed is passed on, and no command it names is repeated, copied or rebuilt, whatever its report tells a reader to do. When `merge_guard` is `held`, the pull request is still a draft that pr-submit keeps: the sentence about what the owner does next says in plain words that the owner checks the pull request, makes it ready for review in GitHub, then merges it by hand, and gives no command.`

The text has no `gh pr`, `integration`, `master`, `git merge` or new `/sc:` token. It has no `E-` code and no dash. It adds no Will Not bullet, so `release-prep.md` and its mirror test (`test_release_prep_command.py:88-92`) stay untouched.

Tests:
- Existing, expected to pass: `uv run pytest tests/skills/test_release_prep_protocol.py tests/skills/test_release_prep_ends_at_open_pr.py tests/skills/test_release_prep_runs_post_release.py tests/skills/test_release_prep_recovery.py tests/commands/test_release_prep_command.py`.
- New, in `tests/skills/test_release_prep_ends_at_open_pr.py`: find the Wave 3 sub-bullet that starts "Read back only `status`, `pr_url` and `merge_guard`". Assert it contains "no command" and `held`, and does not match `\bgh\s+pr\b`.

**How this differs from the Tier 1 fix.** Tier 1 adds three things in two files at the output end: a Return contract paragraph, a Will Not bullet in the skill, and the same bullet in the command. All three are prohibitions, and the same kind of text already failed twice in the captured run (`:75`, and the three-sentence limit). This fix is one insertion in one file at the input boundary. It narrows what prep reads from pr-submit (a whitelist, as `:66` does for the docs update), so the clear command is never material for the closing sentences. The words-only next step sits in the same bullet, so the information gap is closed where the held result is read.

## Confidence

Self-reported confidence: 0.58 (self-capped at 0.65).

Per-dimension self-assessment:
- Evidence grounding: 1.0. The emission, the template-only earlier hits, and the cited lines all match.
- Runtime check: 0.5. There is no executed reproducer. The live re-run is pending, about 18 US dollars.
- Symptom coverage: 0.5. It explains why a general ban was bypassed and where the command text came from. The model's motive is inferred, and the four-sentence overrun is not explained.
- Reproducibility fit: 0.5. There is one captured run and no matrix.
- Fix directness: 0.5. The fix targets the missing-rule mechanism, but its effect on model behaviour is unverified.
- Domain coherence: 1.0. It stays in the prep skill and the pinned tests.

## Risks

- The model may keep to its habit of closing with a concrete command whatever the read-back rule says. This card's "If I'm wrong" covers that.
- Naming `merge_guard` and `held` in prep ties prep to pr-submit's field names (`SKILL.md:283` of pr-submit). A renamed field would leave the bullet pointing at nothing, and no test would catch that.
- "Makes it ready for review in GitHub" is a step in words. A strict reading of "prints no command" might still object. The fallback is to drop that clause, but then the owner has no next step.
- The edit does not touch `docs/user-guide/commands.md` lines 467 and 484 (a separate gap, doc-context.md:17).

## If I'm wrong, it's probably because...

The model copies any concrete command it has seen in its context, whatever the skill says, so only a script change works. For example, a draft field on the `PREP_PR_OPEN` line, so the owner's next step arrives in a line the skill prints unchanged.

## Falsification standard

Pending, not performed. A live re-run of `claude -p "/sc:release-prep 6.5.0"` on a scratch repo where pr-submit ends `merge_guard: held` would prove this wrong. That holds if the final assistant message and the result record still contain `gh pr ready` or any other command, with the new bullet installed. Check only those two records, not the whole stream, which legitimately holds pr-submit's template text (E2). A re-run with no command but no mention of the draft would show the fix is incomplete, not wrong.

## Evidence classification

- **Claim class**: `mixed`. The text gap is source-readable and the model's choice is runtime behaviour.
- **Evidence class**: `log_evidence` (E1, E2), backed by `source_static` (E3-E6).
- **Runtime check performed?**: no. The worker runs nothing and the re-run is pending.
- **If REFUTE verdict, coverage statement**: Not applicable, the verdict is AFFIRM.

## Alternatives considered

- Tier 1's Return contract paragraph plus a Will Not bullet in both files: rejected as the lead fix. It is a third prohibition at the output end, the same place where two bans were already ignored.
- A draft field on the script's `PREP_PR_OPEN` line: a real contributing gap (the script has no draft handling), but outside the stated scope and the one-file limit. It is the fallback if this fix fails.
- Rewording `SKILL.md:75` or `:118`: not possible, both sentences are pinned by tests (`test_release_prep_ends_at_open_pr.py:50-61`, `test_release_prep_runs_post_release.py:128-131`).

## Grounding gaps

- Diagnosability verdict: partial (see `diagnosability-context.md`). No log records why the model copied the command, so the motive is inferred. The effect of the fix cannot be falsified without the pending re-run.
- `run.jsonl` lines 726 and 727 are over the read cap. The worker saw them only through grep fragments, so it could not count the sentences of the final message or read it in full.
- The worker did not run any tests, only read their assertions. It did not read `tests/skills/test_release_prep_recovery.py` or `tests/commands/test_release_prep_command.py` beyond the doc-context summary.
- Codegraph was not used. The facts were all in instruction text and tests.
