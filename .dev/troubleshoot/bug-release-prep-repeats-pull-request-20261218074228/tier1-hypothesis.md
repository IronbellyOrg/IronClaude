# Hypothesis: the release-prep skill bans only commands it names, and its Return contract invites a "what the owner does next" sentence, so on a held draft the model builds pr-submit's clear command into that sentence

**Agent**: troubleshoot-analyst (lens: root-cause-analyst)
**Tier**: 1
**Timestamp**: 2026-12-18T07:54:27Z (stamped by the parent on persisting)
**Cause class**: Other: instruction gap (prohibition scope too narrow, with a Return contract that is silent on a held draft)
**Claim class**: `mixed`. The text gap is `static_defect`. The model's choice to relay the command is `runtime_behavior`.
**Evidence class**: `log_evidence` for the emission (captured stream), plus `source_static` for the text gap. The model's motive is not observed, so the confidence self-cap of 0.65 applies.
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned. The owner decision and the Wave 3 sentence forbid printing a command, and the docs are silent on a held draft (doc-context.md lines 16-20, 36).
runs-in=nested-model-session:isolated-HOME:scratch-repo

## Claim

Prep's only bans on printing a command are the Wave 3 stop sentence (`SKILL.md:75`) and the Will Not bullet (`SKILL.md:118`, mirrored at `release-prep.md:66`). Both name other cases ("for the docs or for anything after the merge"), and neither names a command taken from pr-submit's text. The Return contract (`SKILL.md:80`) allows three free sentences including "what the owner does next" and says nothing about a held draft. When pr-submit holds the draft, the owner really has one more step than the script's `PREP_PR_OPEN` line says, because the script has no draft handling. The model filled that gap with pr-submit's clear command. The gap is in the skill only (reading 1).

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | `log_artifact` | `/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.dev/issues/1374/stage6/run.jsonl:726` | Final assistant message: "Next you check it, mark it ready with `gh pr ready 1 --repo clayphi/ic-scratch-1374-prep-test` and merge it by hand". Line 727 is the result record holding the same text, so the 2 grep hits are one emission seen twice, not two emissions. |
| E2 | `log_artifact` | `run.jsonl:304,306,308,514,533` | Before that line, the same session had loaded only the template form `gh pr ready <N> --repo <REPO>` or `"$REPO"` (pr-submit command text and `merge-guard.md`). The filled-in literal first appears at line 726. The model built the command from loaded pr-submit text, not from a printed held report. |
| E3 | `source_citation` | `SKILL.md:75`, `:118`, `release-prep.md:66` | The bans are the stop sentence and the Will Not bullet. Both name the docs and the post-merge case. |
| E4 | `source_citation` | `SKILL.md:80` | "Above it at most three plain sentences: what was done, which pull request, what the owner does next." There is no held-draft rule and no filter on text taken from pr-submit. |
| E5 | `source_citation` | `scripts/release_prep.py` | Grep for `draft\|isDraft\|merge_guard` (case-insensitive) found no match. `stage6-record.md:22` shows the script's last line says only "merge PR 1 in GitHub (the Merge commit button)". Nothing in prep tells the owner a held draft needs an extra step. |
| E6 | `source_citation` | `merge-guard.md:135-140`, `:297-309`, `pr-submit.md:91-95` | pr-submit prints the clear command by design, so the command text is in the prep session's context. |
| E7 | `behaviour-definition` | behaviour-definition: row 1 | `behaviour-definitions.md` row 1: pr-submit's held report prints the clear command (defining artifact read directly, Status `fetched:local-source`). Bound by the parent after receipt. |

## Proposed Fix

Choose reading (1). Add new text only, and leave the pinned sentences untouched.

1. `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`: add a new paragraph under `## Return contract` after line 80. It says that when pr-submit left the pull request a draft (its result says `merge_guard: held`), the sentence about the pull request says the pull request is still a draft that pr-submit holds. It also says that "what the owner does next" is, in plain words, to clear the draft in GitHub before the hand merge. It says no command is written, including none that pr-submit printed or that the model could build from its text. In the same file, add a new Will Not Do bullet: do not print a command that pr-submit or another skill printed, or one built from its text; say in words what the owner does.
2. `src/superclaude/commands/release-prep.md`: add the identical Will Not bullet to `**Will Not:**`, because `tests/commands/test_release_prep_command.py:88-92` requires the bullets to match.

The new text avoids `gh pr`, `integration`, `master`, any new `/sc:` token and any dash. It also avoids any `E-` code in the Return contract (`test_release_prep_recovery.py:127-128`) and any edit near the Wave 3 line (`test_release_prep_ends_at_open_pr.py:52-57`).

Tests that would prove it:
- New: in `tests/skills/test_release_prep_ends_at_open_pr.py`, assert that the Return contract contains the held-draft sentence and that Will Not Do contains the new bullet. The command copy is covered by the existing mirror test (`test_release_prep_command.py:88-92`).
- Existing, expected to keep passing: `uv run pytest tests/skills/test_release_prep_protocol.py tests/skills/test_release_prep_ends_at_open_pr.py tests/skills/test_release_prep_runs_post_release.py tests/skills/test_release_prep_recovery.py tests/commands/test_release_prep_command.py`.

## Confidence

Self-reported confidence: 0.60 (self-capped at 0.65, because the claim is mixed with a `runtime_behavior` part and no runtime check was performed).

Per-dimension self-assessment:
- Evidence grounding: 1.0. The emission is in the captured stream (E1) and the gap is in cited lines (E3, E4).
- Runtime check: 0.5. There is no executed reproducer, and a live re-run is pending (about 18 US dollars).
- Symptom coverage: 1.0. The fix covers the relayed command and still tells the owner the pull request is a draft.
- Reproducibility fit: 0.5. There is one captured run and no matrix.
- Fix directness: 0.5. The text change targets the gap, but its effect on model behaviour is unverified.
- Domain coherence: 1.0. It matches the owner decision and the pinned tests, and the fix stays in prep.

## Risks

- A model could still paraphrase "clear the draft in GitHub" as a step the owner treats as a command. If Clay wants stricter, the held-draft sentence can say only that the pull request is still a draft and leave the step out. Then the owner has no next step, and the script's "merge" line is misleading on a draft.
- The bullet is added to both files, so a text mismatch fails `test_release_prep_command.py:88-92`.
- The edit leaves `docs/user-guide/commands.md` lines 467 and 484 and the other docs untouched. They are a separate gap (doc-context.md:17).

## If I'm wrong, it's probably because...

The model relayed the command because of its own habit of finishing with a concrete next step, and any wording of the Return contract would be copied the same way. In that case a script change is needed (a draft field on `PREP_PR_OPEN`).

## Falsification standard

Pending, not performed. A live re-run of `claude -p "/sc:release-prep 6.5.0"` on a scratch repo where pr-submit ends `merge_guard: held` would prove this wrong if the final assistant message still contains `gh pr ready` or any command text with the new text installed.

The check must look only at the final assistant message and the result record. Do not count the whole stream, because it legitimately holds pr-submit's own template text (E2). A re-run that shows no command but also no mention of the draft would show the fix is incomplete.

## Evidence classification

- **Claim class**: `mixed`. The text gap is source-readable. The model's choice is runtime behaviour.
- **Evidence class**: `log_evidence` is primary (E1, E2). `source_static` backs the gap (E3-E6).
- **Runtime check performed?**: no. The worker runs no commands and the live re-run is pending.
- **If REFUTE verdict, coverage statement**: Not applicable, the verdict is AFFIRM.

## Alternatives considered

- **Reading (2), pr-submit's report format is the defect**: rejected. The clear command is documented and required (`merge-guard.md:135-140`, `:297-309`, `pr-submit.md:91-95`, `pr-submit-merge-guard.md` section 6), and it is the point of the held report for people who run pr-submit directly. The doc-context card also places the fix in prep (doc-context.md:37).
- **The script is at fault (`PREP_PR_OPEN` unaware of a draft)**: a real contributing gap (E5), but outside the stated scope. It is a possible follow-up, not this fix.
- **Copy from a printed held report**: not supported. The filled literal is absent from earlier stream lines (E2), so the model assembled it from template text.

## Grounding gaps

- Diagnosability verdict: partial. See `diagnosability-context.md`. No log records why the model relayed the command, so the motive is inferred. The model-behaviour effect of the fix cannot be falsified without the pending re-run.
- The stream was read only by grep of line prefixes and patterns, not in full (728 lines). The assistant-versus-result identity of lines 726 and 727 comes from their JSON prefixes.
- The worker did not run the tests, only read their assertions. It did not read `tests/skills/test_release_prep_protocol.py` lines 1-119.
- Codegraph was not used. The facts needed were all in instruction text and tests.
