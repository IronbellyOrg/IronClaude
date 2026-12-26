# Final review brief (the one review after the Medium pass)

Repo root: `/home/coder/workspaces/worktrees/IronClaude/issue-1853` (relative paths below start there). You are read-only and run no commands. Return the whole report as your final message; the coordinator saves it.

## Roles (fixed; never infer a role from reading order)

| ROLE | FILE | MEANING |
|---|---|---|
| CANDIDATE | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/TASK-WF-remediationSourc-20261225-150430.md` (sha256 7d987c7bf6a05374abc81426e5d458cb9c28b2bdfce17edf688184c6ddcfd842) | the plan after the Medium pass, under review |
| BASELINE | `.dev/tasks/archive/TASK-WF-remediationSourc-20261225-145836/TASK-WF-remediationSourc-20261225-145836.md` (sha256 92f01cce863070992e5202b72f7fb672b84ace6761b5547a6e63eff9bdf5c54d) | the plan as it was before the Medium pass |

Other inputs:

- The requirements of the plan: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/source.md` (its `## Revision` sections were added by the placing script).
- The output of `diff -w BASELINE CANDIDATE`, run by the coordinator: `.dev/reflect/pre-TASK-WF-remediationSourc-20261225-141708-20261225142256/rereview/review-final.diff`. This supplied output stands in for a "Run diff -w" step.
- Context only: the Medium ids repaired in this pass are M3, M4 and M5 of `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/artifacts/prior-findings.md` and of its older copy; the fix map is in `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/artifacts/revision-log.md`. Do not mark them resolved or open.
- Source files the plan names, for checking a claim: `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`, `tests/hooks/test_require_orca_worktree_agent.py`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (lines near 84, 1494, 1698, 2021, 2033).

## What to do

- **First line of the report:** `review: final, outside the 4-review cap`, written once.
- **Evidence block first.** Copy the changed lines of the supplied diff verbatim under `BEFORE (baseline)` (lines starting `<`) and `AFTER (candidate)` (lines starting `>`).
- **Surface:** the changed hunks (ignoring whitespace-only changes and the `slug` line, which the placing script sets) and the dependencies they touch. There is no prior blocking list. An unchanged line is reviewed only when a changed hunk breaks it; tag each finding `origin=changed` or `origin=unchanged`; a finding outside the surface is never blocking.
- **Grade every finding by this rule.** Blocking only when, with no further assumption, an implementer who follows the stated text as written builds something wrong: two stated texts that contradict each other, a stated text that causes data loss or breaks a security or safety boundary, or a stated text that an acceptance criterion cannot pass. Write the sentence "An implementer who follows the stated text as written builds X, and X is wrong because Y." for each blocking finding. A real weakness that needs a guess about which reading the implementer picks, or a requirement the document never states, is Medium. A defect of wording only is a note. Remaining or rejected Medium ids are reported, never re-graded.
- Report concrete wrong outcomes, not a minimum number of findings. A zero-finding result is valid: then say what you checked and why you found no defect. If an input is missing or unreadable, return `incomplete`.
- **Self-check before the verdict:** with your search tool, look up each quoted AFTER line (without its `>`) in CANDIDATE and each quoted BEFORE line (without its `<`) in BASELINE. If a quote is not found, you swapped roles: redo the evidence block.
- **Verdict line:** `verdict: PASS` when no blocking finding is open (add the line `scoped PASS: changed hunks and their dependencies`), else `verdict: FAIL`. List Medium findings and notes under `## Follow-up candidates`. Do not edit the candidate and do not start another review. State what you covered.

## Findings block (the last section of the report)

`## Findings block`: one fenced code block whose info string is `findings-v1`, holding one JSON object per line and nothing else; an empty block when there is no finding. No prior lines.

Finding line: `{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "<text copied exactly from the candidate>", "anchor2": "<optional second exact quote>", "refs": ["<requirement id or section>"], "claim": "<one sentence naming the wrong outcome>"}`. `severity` is CRITICAL, MAJOR or MINOR. `blocking` is true only for a finding that passes the grading rule. `category` is one of contradiction, unpassable-check, data-loss, safety, missing-requirement, other. `anchor` is 12 to 200 characters copied exactly from the candidate. Do not write `repeat_of`.
