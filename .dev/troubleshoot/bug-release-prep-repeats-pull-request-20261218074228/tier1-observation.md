# Tier 1 observation

Generated: 2026-12-18T07:42:28Z

## Reproducer

No live re-run: OBSERVE-VIA is artifact-file. A re-run would open a pull request on a scratch repository and cost about 18 US dollars (stage6-record.md line 11). The observation is the captured record of that run.

## Captured observation (failing arm, run `claude -p "/sc:release-prep 6.5.0"`, runs-in nested-model-session:isolated-HOME:scratch-repo)

Source: `/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.dev/issues/1374/stage6-record.md:26`

> The closing sentences of the run told the person `gh pr ready 1 --repo clayphi/ic-scratch-1374-prep-test`. This is the "clear command" that pr-submit prints when it holds a pull request as a draft (here: neither Augment nor Codex answered on the scratch repo and the repo has no CI, so pr-submit ended `terminal_augment_no_response` and left it a draft). The prep skill relays it inside its three sentences.

Source: `.../stage6/defect-description.md:5` quoted the sentence: "mark it ready with `gh pr ready 1 --repo clayphi/ic-scratch-1374-prep-test` and merge it by hand".

Source (captured failing-arm stream, read by the parent 2026-12-18T07:46:00Z): `grep -c "gh pr ready 1 --repo clayphi/ic-scratch-1374-prep-test" stage6/run.jsonl` printed `2`. The captured sentence reads: "mark it ready with `gh pr ready 1 --repo clayphi/ic-scratch-1374-prep-test` and merge it by hand; one open gap is that the 6.5.0 changelog section leaves out the coord_watch fixe[s]". The same stream holds `terminal_augment_no_response` (2 hits). runs-in: nested-model-session:isolated-HOME:scratch-repo. This is the observation corpus entry that proves the datum was emitted by the prep skill's own closing sentences.

Source: `stage6-record.md:22`: the script's own last line was `RELEASE_PREP PREP_PR_OPEN version=6.5.0 base=integration pr=1 next: merge PR 1 in GitHub (the Merge commit button); prep ends here and nothing is run again after the merge` and holds no readiness command.

## Source reads in this checkout (HEAD b675d633f)

- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:75` says only "Prep ends when its one pull request is open, green and clean; it is never run again after the merge, and it prints no command for a person to run."
- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:80` (Return contract): at most three plain sentences: "what was done, which pull request, what the owner does next"; no rule about a held draft or about text from pr-submit's report.
- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:118` (Will Not Do): "print a command for a person to run (for the docs or for anything after the merge)". Both examples name other commands; a command from pr-submit's own report is not named.
- `src/superclaude/commands/release-prep.md:66` has the same Will Not bullet word for word.
- `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:135-140` says pr-submit prints the clear command `gh pr ready <N> --repo "$REPO"` when the engage settles `confirmed` and again in every held report; `:297-309` ties `merge_guard: held` to "the reason and the clear command".
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:283` exposes `merge_guard` (`held`) and `merge_guard_live` as the output fields prep can read.

## Behaviour definitions

None load-bearing: the claim is about instruction text, observed directly in the files above.
