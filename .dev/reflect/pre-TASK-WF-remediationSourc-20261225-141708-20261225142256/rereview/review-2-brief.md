# Re-review brief: review 2 of 4

Repo root: `/home/coder/workspaces/worktrees/IronClaude/issue-1853` (relative paths below start there). You are read-only and run no commands. Return the whole report as your final message; the coordinator saves it.

## Roles (fixed; never infer a role from reading order)

| ROLE | FILE | MEANING |
|---|---|---|
| CANDIDATE | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-145836/TASK-WF-remediationSourc-20261225-145836.md` (sha256 92f01cce863070992e5202b72f7fb672b84ace6761b5547a6e63eff9bdf5c54d) | the revised plan under review |
| BASELINE | `.dev/tasks/archive/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md` (sha256 25af66f1f0614afa02750c532830e635d6c1bf19beaddaa13143845f94016a5f) | the plan as it was before the revision |
| PRIOR | `.dev/reflect/pre-TASK-WF-remediationSourc-20261225-141708-20261225142256/review-card.md` (sha256 5ac47ac3c61ef33051267881a8dd05d05c4715ff411e066d12be04a1df4c4e4d) | the previous review report (review 1) |

Other inputs:

- The requirements of the plan: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-145836/source.md` (its `## Revision 1` section was added by the placing script).
- The output of `diff -w BASELINE CANDIDATE`, run by the coordinator: `.dev/reflect/pre-TASK-WF-remediationSourc-20261225-141708-20261225142256/rereview/review-2.diff`. This supplied output stands in for the "Run diff -w" step.
- Prior blocking findings: M1 and M2 of PRIOR. The reviser's fix map (context only): `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-145836/artifacts/revision-log.md`.
- Source files the plan names, for checking a claim: `src/superclaude/hooks/scripts/launch-level-guard.sh`, `tests/hooks/test_launch_level_guard_worker.py`, `tests/hooks/test_launch_level_guard.py`.

## The brief

Review the revised candidate CANDIDATE (sha256 of the file above) against BASELINE, the plan as it was before the revision (sha256 above), using prior report PRIOR (sha256 above), review 2 of 4, where N is the prior report's review number plus 1. Do Step 1, the evidence block, before any finding. Re-check each prior blocking finding as resolved, open or regressed against the revised candidate. Inspect changed behavior and the dependencies it touches; for inherited text, cite the changed line it depends on. Report concrete wrong outcomes, not a minimum number of findings. Minor findings are notes and never fail the review; list Medium and minor findings under follow-up candidates. Record a severe defect you newly discover even if it is older, and say where it came from. If an input is missing or unreadable, return incomplete. Review only the hunks changed against the baseline plus the prior blocking findings, tag each finding origin=changed or origin=unchanged, and when no blocking finding is open end with the scoped PASS coverage line and its held count, as the Review surface and held count step says. Run the self-check before the verdict. Do not edit the candidate and do not start another review. State what you covered.

## Steps, in order

- **First line of the report:** `review: 2 of 4`, written once, and no other header variant.
- **Step 1, the evidence block**, before any finding. Copy the changed lines of the supplied diff verbatim under `BEFORE (baseline)` (lines starting `<`) and `AFTER (candidate)` (lines starting `>`). Decide each prior blocking finding as resolved, open or regressed by comparing its defect with the AFTER text only. If the diff were empty, every prior blocking finding would stay open.
- **Review surface and held count:** the review surface is the hunks changed against BASELINE (ignoring whitespace-only changes and the `slug` line, which the placing script sets) plus the prior blocking findings M1 and M2. The rest of the plan is read-only context that cannot widen that surface: an unchanged line is reviewed only when a changed hunk breaks it. Tag each finding `origin=changed` or `origin=unchanged`; an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it, and a finding outside the surface is never blocking. The Medium findings M3, M4, M5 and the note N1 of PRIOR are not rechecked and are not repaired yet: do not report them again. A re-review with no open blocking finding ends `verdict: PASS` with the coverage line `scoped PASS: changed lines + prior blockers; <N> critical or major finding(s) deferred, demoted or withdrawn`, where `<N>` counts the critical or major findings deferred, demoted or withdrawn in this review (zero is written as 0). Otherwise the verdict line is `verdict: FAIL`.
- **Grading check**, for each finding before you mark it blocking: write the sentence "An implementer who follows the stated text as written builds X, and X is wrong because Y." Blocking needs a sentence that holds with no further assumption: two stated texts that contradict each other, a stated text that causes data loss or breaks a security or safety boundary, or a stated text that an acceptance criterion cannot pass. Grade it Medium when the sentence needs a guess that the implementer picks the worse of two readings the text allows, or when the finding is a requirement the document never states. A defect of wording only is a note.
- **Self-check before the verdict:** with your search tool, look up each quoted AFTER line (without its `>`) in CANDIDATE and each quoted BEFORE line (without its `<`) in BASELINE. If a quote is not found, you swapped roles: redo Step 1. A PASS requires the AFTER text to be consistent with every requirement that depends on it.

## Findings block (the last section of the report)

`## Findings block`: one fenced code block whose info string is `findings-v1`, holding one JSON object per line and nothing else.

- Finding line: `{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "<text copied exactly from the candidate>", "anchor2": "<optional second exact quote>", "refs": ["<requirement id or section>"], "claim": "<one sentence naming the wrong outcome>"}`. `severity` is CRITICAL, MAJOR or MINOR. `blocking` is true only for a finding that passes the grading check. `category` is one of contradiction, unpassable-check, data-loss, safety, missing-requirement, other. `anchor` is 12 to 200 characters copied exactly from the candidate.
- Prior lines: exactly one line per prior blocking finding, `{"prior": "M1", "status": "resolved"}` and `{"prior": "M2", "status": "resolved"}`, with status resolved, open or regressed.
- Write `repeat_of` as the Findings block rule says, with `n` = this review's header number minus 1, that is 1: a blocking finding that restates a prior blocker you marked `open` or `regressed` carries `"repeat_of": "1:M1"` or `"repeat_of": "1:M2"`, and every prior line marked `open` or `regressed` has exactly one such finding. `repeat_of` is forbidden on a non-blocking finding, on a prior line, and for a blocker marked `resolved`.
- The block restates the findings discussed above it and adds none. A report with no finding has only the two prior lines in the block.
