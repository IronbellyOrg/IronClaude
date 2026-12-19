# Remediation: Troubleshoot Report (issue 1448, release prep repeats the pull request tool's ready command)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/REPORT.md

## Summary

Release prep's closing sentences repeated a command that the pull request submission tool prints for a held draft, although prep's own text already says it prints no command for a person to run. The cause is a gap in the instruction text. Wave 3 of the prep skill says nothing about what to take from the submission result, the Return contract leaves what the owner does next open for a held draft, and the existing bans name other cases. The fix adds a Wave 3 read-back with two fixed sentences, a Return contract paragraph that points at them, a Will Not bullet in the skill and the same bullet in the command, one Outputs sentence in the command, and four text-test cases. The submission tool itself must not change, because it is documented to print its ready command in every held report.

## Files

- src/superclaude/skills/sc-release-prep-protocol/SKILL.md: one new Wave 3 sub-bullet, one new Return contract paragraph, one new last bullet in Will Not Do
- src/superclaude/commands/release-prep.md: the same Will Not bullet as the last bullet under the Will Not heading, and one sentence added to the Outputs paragraph
- tests/skills/test_release_prep_ends_at_open_pr.py: four new test cases and a reworded module docstring line

## Exact text to add

The text below is final and is copied word for word from the merged proposal at /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/adversarial/merged-output.md. Do not reword it. A quotation mark opens and closes each text.

- Wave 3 sub-bullet, inserted in SKILL.md after the Wave 3 line and before its Exit bullet, indented like the Exit bullet and starting with a dash and a space: "Read back only `status`, `merge_guard` and `merge_guard_live` from the pr-submit result, and nothing else of its report: no command, flag or snippet it printed is repeated, copied or rebuilt, whatever its report tells a reader to do. With `merge_guard` `held`, the sentence about the pull request is: "The pull request is still a draft that pr-submit holds (<why, from `status`, in a few plain words>); the owner decides when to make it ready for review and merges it by hand." With any other value except `released`, or none, it is: "The pull request may still be a draft (<why, or that its draft state was not reported>); the owner checks it in GitHub before the hand merge." When `merge_guard_live` disagrees with `merge_guard`, it says what `merge_guard_live` says."
- Return contract paragraph, a new paragraph in SKILL.md directly after the existing Return contract paragraph and before the Error handling heading: "Every sentence about the pull request takes its words from this skill, the script's last line and the three fields Wave 3 names, never from the rest of the pr-submit report. When pr-submit left the pull request a held draft, or did not release it, the pull request sentence is the one Wave 3 gives, and no command, flag or snippet is written. The limit of three sentences and the unchanged result line stay as they are."
- Will Not bullet, added as the last bullet of the Will Not Do section in SKILL.md and as the last bullet of the Will Not list in release-prep.md, identical in both files: "Repeat, in any sentence or in the `next:` field, a command, flag or snippet that pr-submit or another skill printed, or build one from its text; say in words what the owner does."
- Outputs sentence, appended to the end of the Outputs paragraph of release-prep.md that ends with the three-sentence limit: "No sentence repeats a command that pr-submit printed; a held draft is said in words."

## Acceptance

- The Wave 3 sub-bullet, the Return contract paragraph, the Will Not bullet in both files and the Outputs sentence exist with the exact text above, and the pinned sentences stay word for word: the Wave 3 stop sentence at SKILL.md line 75, the Will Not bullet at SKILL.md line 118 and release-prep.md line 66, and the PREP_PR_OPEN table row.
- A held draft is said in plain words with its reason and names no command, flag or snippet; the limit of three sentences above the result line and the result line itself stay intact.
- Four new cases in tests/skills/test_release_prep_ends_at_open_pr.py, short whitespace-flattened phrase checks with each location checked on its own. Case one checks the Wave 3 sub-bullet only (the phrase Read back only also appears at SKILL.md line 66) for the phrases Read back only `status`, `merge_guard` and `merge_guard_live`, no command, flag or snippet it printed is repeated, copied or rebuilt, The pull request is still a draft that pr-submit holds, and The pull request may still be a draft. Case two checks the Return contract paragraph for takes its words from this skill, the script's last line and the three fields Wave 3 names, never from the rest of the pr-submit report, a held draft, and the pull request sentence is the one Wave 3 gives, and no command, flag or snippet is written. Case three checks that the skill's Will Not Do section and the command's Will Not block each contain the new bullet, file by file, and that the command's Outputs section contains No sentence repeats a command that pr-submit printed. Case four is a regression pin, labelled so, that neither file contains pr ready, --merge-guard or --resume.
- Cases one to three fail on today's text and pass after the change; case four passes today. The module docstring no longer says that every case failed before the change.
- These existing test files still pass: tests/skills/test_release_prep_protocol.py, tests/skills/test_release_prep_ends_at_open_pr.py, tests/skills/test_release_prep_runs_post_release.py, tests/skills/test_release_prep_recovery.py and tests/commands/test_release_prep_command.py, plus tests/docs/test_release_procedure.py.
- make sync-dev and make verify-sync pass, and nothing under .claude/ is staged.
- The change is limited to the files listed under Files.
- No new lint or type errors introduced.

## Constraints from pinned tests

- The skill text must not contain the strings gh pr, gh api, integration or master, any dash character (em or en), or a new backticked slash command in the Waves section; the skill and the command Will Not bullets must be equal and in the same order.
- The Return contract keeps the first backticked RELEASE_PREP STOPPED template in its existing paragraph, names no E- code in the new paragraph, and keeps the word table; the new paragraph is therefore a separate paragraph.
- The new Will Not bullet must not use the word post-release, and the skill may not name a scripts path other than scripts/release_prep.py.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/audit.log
- Merged fix proposal: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/adversarial/merged-output.md
- Hypothesis card (chosen base: quality-engineer lens, merged with the system-architect and root-cause-analyst lenses): /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/tier2-quality-engineer-hypothesis.md
- Issue summary and acceptance criteria: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/issues/1448/issue-summary.md

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked or advisory closure; this one is not_applicable, see hc0-boundary-scan.md next to REPORT.md.)
