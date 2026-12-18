# Hypothesis: the held-draft step has no sanctioned wording and no read-back limit, so the model fills the closing sentence from the pr-submit text already in its context. The fix is a read-back limit and a fixed plain-words rule per `merge_guard` value, with a text test that pins both files.

**Agent**: troubleshoot-analyst (lens: quality-engineer, test strategy and edge cases)
**Tier**: 2
**Timestamp**: 2026-12-18T08:01:00Z (stamped by the parent on persisting)
**Cause class**: Other: instruction gap (a ban with no alternative and no input limit)
**Claim class**: `mixed`. The text gap is `static_defect`. The model's choice to copy is `runtime_behavior`.
**Evidence class**: `source_static` for the gap and the tests the worker read. `log_evidence` only through the parent's observation card (tier1-observation.md:11-17), because the worker did not read the stream.
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned (doc-context.md:32, :36-38). The owner decision and `SKILL.md:75` already forbid printing a command, and the docs are silent on a held draft.
runs-in=nested-model-session:isolated-HOME:scratch-repo

## Claim

`SKILL.md:75` already says without qualifier that prep "prints no command for a person to run", and the model broke it. A plain extra "do not" is likely to fail the same way. The Return contract (`SKILL.md:80`) asks for "what the owner does next" and does not say what to write when the draft is held. The prep skill has no limit on what it copies back from the pr-submit result. For the docs update it does have one: "Read back only `status` and `report_path`" (`SKILL.md:66`). So the fix takes that precedent: limit the read-back, and hand the model the plain words to use for each guard value. This is not another prohibition.

## Evidence

- `SKILL.md:75`, `:80`, `:118` and `release-prep.md:66`: the bans and the free "what the owner does next" slot (Read by the worker).
- `SKILL.md:66`: the read-back limit the docs update already has. Wave 3 has none.
- `scripts/release_prep.py:434-444`: any `OPEN` row emits `PREP_PR_OPEN` with no draft test. A held draft therefore reaches the closing sentences looking like a clean open pull request, and the script's `next:` ("merge PR N in GitHub (the Merge commit button)") says nothing about the draft.
- `merge-guard.md:293-299`: `off` also covers "the PR was already a draft", so `off` is not "ready". `unavailable` and `user_override` leave the draft state unknown. `merge-guard.md:308-311`: a merged or closed pull request is also reported `held`, with the clear command.
- The command text is not only `gh pr ready`. Other text pr-submit prints that a model could relay: `--merge-guard off` (`merge-guard.md:121`, `pr-submit.md:98`) and "run `/sc:auggie-review` from `$WT` by hand" (pr-submit `SKILL.md:269`). The rule must cover any printed command, flag or snippet.
- behaviour-definition: row 1 (pr-submit prints the clear command in every held report).
- Producer menu (informational: the datum is free text, so the citation rule is not applied): P1 `pr-submit.md:94`, P2 `merge-guard.md:139`, P3 `set-draft-state.sh:165`, P4 `set-draft-state.sh:167`, all surviving yes. The worker Read only P1 and P2.

## Proposed Fix

Four text edits plus tests. No script change, and no edit to line 75 or line 118.

**1. `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, new paragraph after line 80 (Return contract).** It contains no `gh pr`, no `E-` code and no `/sc:` token:

> The pull request sentence, the owner sentence and the `next:` field of a result line take their words from this skill and the script's last line, never from the pr-submit report. Read back from the pr-submit result only `status`, `merge_guard` and `merge_guard_live`, copy no other text of it, and write no command, flag or code snippet for a person, whether pr-submit, the script or any other skill printed it. With `released`, say the pull request is ready and the owner checks it and merges it by hand. With any other value (`held`, `off`, `user_override`, `unavailable`) or none, do not call the pull request ready: say it may still be a draft, why in a few plain words taken from `status` (a review or a check did not finish, or the guard could not act), and that the owner opens it in GitHub, marks it ready for review if it is a draft, and then merges it by hand. When `merge_guard_live` disagrees with `merge_guard`, say what `merge_guard_live` says.

**2. Same file, new Will Not Do bullet** (a new bullet, so the pinned line 118 is untouched):
`- Repeat, in any sentence or in the `next:` field, a command, flag or snippet that pr-submit or another skill printed, or build one from its text; say in words what the owner does.`

**3. `src/superclaude/commands/release-prep.md`, the same bullet word for word under `**Will Not:**`.** `test_release_prep_command.py:88-92` requires the two lists to be equal.

**4. `release-prep.md:40`, append to the Outputs paragraph:** "No sentence repeats a command that pr-submit printed; a held draft is said in words."

**Edge cases and the plain words for each (no command in any):**

| Case | What prep says |
|---|---|
| `released` | The pull request is ready. The owner checks it and merges it by hand. |
| `held` because a review or check did not finish | It is still a draft. Say which one in words, then: the owner marks it ready in GitHub and merges it by hand. |
| `off` (including a pull request that was already a draft) | Do not say ready. It may be a draft. The owner checks in GitHub. |
| `user_override` or `unavailable` | The guard did not control the draft state. The owner checks in GitHub. |
| `merge_guard` absent, or `merge_guard_live` disagrees | Say the standing was not reported, or follow `merge_guard_live`. Do not say ready. |
| Pull request merged or closed (reported `held`) | Already handled: the last `propose` line is not `PREP_PR_OPEN`, so it is a stop with `E-SUBMIT` (`SKILL.md:75`). The new paragraph keeps its `next:` sentence free of a command. |

**Tests, added to `tests/skills/test_release_prep_ends_at_open_pr.py` (inert text, not run):** a local `_section` helper in the shape used in `test_release_prep_runs_post_release.py:59-62`, plus three cases. All three fail on today's text.
- **Return contract, skill only.** Flattened, it contains these short phrases: "Read back from the pr-submit result only `status`, `merge_guard` and `merge_guard_live`", "copy no other text of it", "write no command, flag or code snippet for a person", "do not call the pull request ready", "may still be a draft", and each of `released`, `held`, `off`, `user_override`, `unavailable` in backticks.
- **The bullet in each file separately.** The skill's Will Not Do and the command's `**Will Not:**` block (split as at `test_release_prep_command.py:97`) each contain the bullet. The command's Outputs section contains "No sentence repeats a command that pr-submit printed". Checking each file alone covers the case where the mirror test passes after both copies lose the bullet (the reason for the comment at `test_release_prep_command.py:96`).
- **Nothing copyable.** For both files, the flattened text lacks `pr ready`, `--merge-guard` and `--resume`.

**What a text test can and cannot prove.** It proves the boundary is written in the right section of both files, and that no text in either file names the ready command. It cannot prove the model obeys; only the pending live re-run can. Short phrases are used, not the whole paragraph, so a rewording that keeps the rule does not fail it. Do not assert "no backticked `/sc:` command in the skill". The three stop sentences carry prep's own rerun command and are pinned verbatim (`test_release_prep_runs_post_release.py:107-120`). The scope is text taken from another skill's output.

**Pinned tests this must not break, and how:**
- `test_release_prep_protocol.py:166`: no `gh pr` or `gh api` anywhere in the skill. The new text says "marks it ready for review", never the command.
- `test_release_prep_protocol.py:146-155`, `:158`, `:138`: no `integration` or `master`, no dashes, and no new `/sc:` token in the Waves section. No Wave is touched.
- `test_release_prep_recovery.py:127-129`: the Return contract may name no `E-` code and must still contain the word "table".
- `test_release_prep_recovery.py:112-113`: the first backticked `RELEASE_PREP STOPPED ...` template is still line 80. The paragraph adds none.
- `test_release_prep_recovery.py:78-81` and `tests/docs/test_release_procedure.py:280-281`: the first `git add` and `git commit` in the skill stay the pinned lines. The text has neither.
- `test_release_prep_runs_post_release.py:123-131`: line 118 unchanged, and the new bullet does not use the word "post-release".
- `test_release_prep_ends_at_open_pr.py:50-61`: Wave 3 and the `PREP_PR_OPEN` row are untouched.
- `test_release_prep_command.py:88-92`: the bullet is identical in both files.
- Run the same five test files after the edit, then `make sync-dev` and `make verify-sync` (the repo's rule for `src/` edits).

**How this differs from the Tier 1 card.**
- The rule covers every `merge_guard` value, not only `held`. `off` can mean the pull request was already a draft, so Tier 1's held-only rule leaves a draft described as ready.
- It limits what is copied back, using the `SKILL.md:66` precedent, and supplies the words to use. Tier 1 adds a third prohibition after two bans were already ignored.
- It covers the `next:` field of the stop line, and the pull-request-not-open case through `E-SUBMIT`.
- It edits the command's Outputs paragraph as well as the bullet.
- It specifies a three-part test, each part failing on today's text.

## Confidence

Self-reported confidence: 0.58 (capped at 0.65: `runtime_behavior` claim, no runtime check).

Per-dimension self-assessment:
- Evidence grounding: 1.0. Every cited line was Read by the worker.
- Runtime check: 0.5. There is no reproducer. The re-run is pending.
- Symptom coverage: 0.5. This fixes the held-draft relay and the edge cases. Why the unqualified ban at `:75` failed is inferred.
- Reproducibility fit: 0.5. There is one captured run and no matrix.
- Fix directness: 0.5. The text targets the gap, but its effect on model behaviour is unverified.
- Domain coherence: 1.0. Everything stays in prep text and its tests.

## Risks

- The model may still write a command into a sentence. The read-back limit and the fixed wording lower that risk but do not remove it.
- The model already exceeded the three-sentence limit of `SKILL.md:80` in the captured run (tier1-calibration.md, Notes), so a fourth sentence about the draft is possible.
- "Marks it ready for review in GitHub" is a button step, not a command, and matches the script's "Merge commit button" wording. If Clay wants no next step at all, drop that clause and the test phrase "may still be a draft" stays valid.
- A fixed `merge_guard_live` clause adds length to the Return contract.
- This does not fix the script's `PREP_PR_OPEN` line, which ignores a draft. That is a separate follow-up and outside the stated scope.

## If I'm wrong, it's probably because...

The model's habit of ending with a concrete step overrides any wording of this skill, so only a script-printed draft notice would stop it.

## Falsification standard

Pending, not performed (a live re-run costs about 18 US dollars). Two parts:
- **Test side, cheap.** Run the three new cases against the unedited skill and command; they must fail. Run them after the edit; they must pass, together with the five neighbouring files. If any new case passes on today's text, it is a bad test.
- **Behaviour side.** Re-run `claude -p "/sc:release-prep 6.5.0"` on a scratch repo where pr-submit ends `merge_guard: held`. Look only at the final assistant message and the result record, not the whole stream, because the stream legitimately holds pr-submit's template. If either holds `gh pr ready` or any other command text, this hypothesis is false. If it holds no command but also does not say the pull request may still be a draft, the fix is incomplete.

## Evidence classification

- **Claim class**: `mixed`. The gap is readable in the source. The model's choice is runtime behaviour.
- **Evidence class**: `source_static` (the worker's reads), plus the parent's `log_evidence` (tier1-observation.md:11-17).
- **Runtime check performed?**: no. The worker runs nothing and the live re-run is pending.
- **If REFUTE verdict, coverage statement**: Not applicable, the verdict is AFFIRM.

## Alternatives considered

- **Tier 1's held-only paragraph plus a bullet**: the rule fits `held` only, and it adds a prohibition that the captured run already ignored.
- **A `draft` field on `PREP_PR_OPEN` in `scripts/release_prep.py`**: more reliable, but outside the stated scope (`SKILL.md` only). Offered as a follow-up.
- **Say nothing about the draft**: rejected. The script's "merge" line would mislead on a draft.

## Grounding gaps

- Diagnosability verdict: partial (see `diagnosability-context.md`). Nothing records why the model copied the command, so the motive is inferred.
- The worker did not read `run.jsonl`, `tests/skills/test_worker_contract.py` beyond a grep, or `tests/docs/test_release_procedure.py` beyond lines 14-18 and 279-285.
- The worker ran no tests. The claims that the new text passes the pins come from reading their assertions, so the parent must run the five files.
- The worker did not check whether `status` and `merge_guard_live` appear in the nested pr-submit result block under those exact names in a Skill-tool call. It Read them in the pr-submit `SKILL.md` output contract (`:276`, `:283-284`).
