# Documentation Context Card

**Generated**: 2026-12-18T07:51:30Z
**Wave**: 1.5
**Scope**: src/superclaude/skills/sc-release-prep-protocol/SKILL.md

## Release context

- **Release**: None found
- **Artifacts**: none
- **Summary**: No artifact under `.dev/releases/` scopes the release-prep skill or command. The only "release preparation" matches (`.dev/releases/current/v6.0.0/PROCESS-LOG.md` entry 28, `RELEASE-READINESS.md` row 38) describe the hand-run v6.0.0 release of 2026-11-18, before `/sc:release-prep` existed.
- **Confidence**: 0.85 (in the negative result)

## Architectural docs consulted

- `docs/developer-guide/release-pipeline.md` (lines 88, 97, 98, 101) - verdict: `current` - says release prep ends at its open pull request and prints no command, is not run again after the merge, goes through `/sc:pr-submit --monitor 3`; silent on a held draft.
- `docs/user-guide/commands.md` (lines 465-500) - verdict: `current` - says prep prints no command for you to run; silent on a held draft. Its lines 467 and 484 still say to run prep again after the merge, against its own line 486 (a separate gap, not this bug).
- `docs/developer-guide/pr-submit-merge-guard.md` (section 6, line 83) - verdict: `current` - says a run without a confirmed final release leaves the pull request a draft, reports `merge_guard: held` and prints the clear command. This is the source of the command that prep repeated; it does not mention release prep.
- `docs/developer-guide/release-procedure.md` (lines 84, 90, 279) - verdict: `current` - step 7 opens the prep pull request with `/sc:pr-submit --monitor 3`; step 8 is the hand merge; silent on a held draft.
- `docs/testing/v6.4.0/sysop/E15-release-prep.md` - verdict: `current` - pinned to tag v6.4.0 line numbers (advisory); no held-draft coverage.

Currency: every file reports the same checkout time, and last-commit dates are within days of the skill (details in `wave1_5-branch-B.md`); no Status or Last reviewed marker exists, so none is stale.

## Restrictions / decisions that constrain the fix

- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:118` and `src/superclaude/commands/release-prep.md:66` (Will Not) - "Run a step of the page after the prep stop, or any release testing or release command, or print a command for a person to run (for the docs or for anything after the merge)." This exact sentence is pinned by `tests/skills/test_release_prep_runs_post_release.py:128-131`: a fix must add a separate sentence or bullet, not reword it.
- `tests/commands/test_release_prep_command.py:88-92` - the command's Boundaries bullets must equal the skill's Will Do and Will Not Do bullets, so every bullet change is made in both files.
- `tests/skills/test_release_prep_protocol.py:166` - the skill must not contain `gh pr` or `gh api` (so the prohibition cannot spell out the ready command).
- `tests/skills/test_release_prep_protocol.py:138` - in the Waves section a backticked `/sc:` command may only be `/sc:pr-submit`; `:146-155` the skill may not contain the words `integration` or `master`; `:158` no em or en dash.
- `tests/skills/test_release_prep_ends_at_open_pr.py:50-61` - the Wave 3 stop sentence ("Prep ends when its one pull request is open, green and clean; it is never run again after the merge, and it prints no command for a person to run.") must stay verbatim within two lines of the Wave 3 heading; the `PREP_PR_OPEN` table row stays verbatim; exactly Waves 0 to 3.
- `SKILL.md:80` (Return contract) is pinned by no test; its clause "what the owner does next" is the likeliest entry point of a relayed command.
- Owner decision of 17 Dec 2026 (Clay): after a merge prep is not run again; prep prints no command for a person to run (`tests/skills/test_release_prep_ends_at_open_pr.py` header).

## Re-frame signals

- The reported behaviour is NOT documented behaviour: the owner decision and the skill's own Wave 3 sentence both say prep prints no command. The symptom is a gap in what the instruction forbids, not a spec that allows it.
- The merge guard's printing of the clear command is documented and correct for pr-submit (`pr-submit-merge-guard.md` section 6); it must stay. The fix belongs in release prep's boundaries, not in pr-submit.
- A fix is limited by the pinned sentences above: add text, never reword the pinned ones, mirror bullets in both files, and avoid the strings `gh pr`, `integration`, `master` and any new backticked `/sc:` command in the skill.
