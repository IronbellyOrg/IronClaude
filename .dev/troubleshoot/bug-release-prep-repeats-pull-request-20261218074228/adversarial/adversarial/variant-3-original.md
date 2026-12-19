# Fix proposal 3: Return contract read-back plus per-value plain words, mirrored bullet, three-part test (test-strategy lens)

## Problem statement

Release prep relayed pr-submit's clear command (`gh pr ready <N> --repo <R>`) to the person when pr-submit left the pull request a held draft (issue 1448). `SKILL.md:75` already says prep "prints no command for a person to run" and the model broke it, so a plain extra "do not" may fail the same way. The Return contract (`SKILL.md:80`) asks for "what the owner does next" and says nothing for a held draft; the prep skill has no limit on what it copies back from the pr-submit result, while for the docs update it does (`SKILL.md:66`). The script's `PREP_PR_OPEN` line ignores a draft (`scripts/release_prep.py:434-444`). The relayed text is not only `gh pr ready`; pr-submit also prints `--merge-guard off` (`merge-guard.md:121`, `pr-submit.md:98`) and a hand-run review command (pr-submit `SKILL.md:269`).

## Proposed change

Four text edits plus tests, no change to line 75 or line 118:

1. `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, a new paragraph after line 80 (Return contract), with no `gh pr`, no `E-` code and no `/sc:` token: "The pull request sentence, the owner sentence and the `next:` field of a result line take their words from this skill and the script's last line, never from the pr-submit report. Read back from the pr-submit result only `status`, `merge_guard` and `merge_guard_live`, copy no other text of it, and write no command, flag or code snippet for a person, whether pr-submit, the script or any other skill printed it. With `released`, say the pull request is ready and the owner checks it and merges it by hand. With any other value (`held`, `off`, `user_override`, `unavailable`) or none, do not call the pull request ready: say it may still be a draft, why in a few plain words taken from `status` (a review or a check did not finish, or the guard could not act), and that the owner opens it in GitHub, marks it ready for review if it is a draft, and then merges it by hand. When `merge_guard_live` disagrees with `merge_guard`, say what `merge_guard_live` says."
2. Same file, a new Will Not Do bullet: "Repeat, in any sentence or in the `next:` field, a command, flag or snippet that pr-submit or another skill printed, or build one from its text; say in words what the owner does."
3. `src/superclaude/commands/release-prep.md`: the same bullet word for word under `**Will Not:**` (required by `tests/commands/test_release_prep_command.py:88-92`).
4. `release-prep.md:40`, append to the Outputs paragraph: "No sentence repeats a command that pr-submit printed; a held draft is said in words."

## Evidence

- `SKILL.md:66,75,80,118`, `release-prep.md:40,66`; `scripts/release_prep.py:434-444`; `merge-guard.md:121,293-299,308-311`; `pr-submit.md:94,98`; pr-submit `SKILL.md:269,276,283-284`.
- The Tier 1 held-only rule leaves `off` (which includes a pull request that was already a draft) described as ready.
- Pinned tests checked: `test_release_prep_protocol.py:138,146-155,158,166`; `test_release_prep_recovery.py:112-113,127-129`; `tests/docs/test_release_procedure.py:280-281`; `test_release_prep_runs_post_release.py:107-120,123-131`; `test_release_prep_ends_at_open_pr.py:50-61`; `test_release_prep_command.py:88-92`.

## Risks

- The model may still write a command; the read-back limit limits what it writes, not what is in its context.
- Blanket wording ("write no command, flag or code snippet for a person") could be read against prep's own pinned stop sentences, which carry `/sc:release-prep X.Y.Z` rerun commands (`test_release_prep_runs_post_release.py:107-120`); the intended scope is text taken from other skills' output.
- Four sentences are possible again (the captured run overran the three-sentence limit).
- Longer Return contract; edits in two source files plus a test file.
- One of the three proposed test cases (lacks `pr ready`, `--merge-guard`, `--resume`) already passes on today's text; it is a regression pin, not a failing-first test.

## Test plan

Added to `tests/skills/test_release_prep_ends_at_open_pr.py`, with a local section helper in the shape of `test_release_prep_runs_post_release.py:59-62`:
- Return contract (skill only), flattened, contains short phrases: "Read back from the pr-submit result only `status`, `merge_guard` and `merge_guard_live`", "copy no other text of it", "write no command, flag or code snippet for a person", "do not call the pull request ready", "may still be a draft", and each of `released`, `held`, `off`, `user_override`, `unavailable` in backticks. Fails on today's text.
- The bullet in each file separately (skill Will Not Do; command `**Will Not:**` block) and the command's Outputs sentence. Fails on today's text.
- Nothing copyable: both files lack `pr ready`, `--merge-guard`, `--resume`. Passes today (regression pin).
Then run the five neighbouring files, `make sync-dev` and `make verify-sync`. Pending, not performed: the live re-run.

## Documented constraints to honor

- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:118` and `src/superclaude/commands/release-prep.md:66` (Will Not) - "Run a step of the page after the prep stop, or any release testing or release command, or print a command for a person to run (for the docs or for anything after the merge)." This exact sentence is pinned by `tests/skills/test_release_prep_runs_post_release.py:128-131`: a fix must add a separate sentence or bullet, not reword it.
- `tests/commands/test_release_prep_command.py:88-92` - the command's Boundaries bullets must equal the skill's Will Do and Will Not Do bullets, so every bullet change is made in both files.
- `tests/skills/test_release_prep_protocol.py:166` - the skill must not contain `gh pr` or `gh api` (so the prohibition cannot spell out the ready command).
- `tests/skills/test_release_prep_protocol.py:138` - in the Waves section a backticked `/sc:` command may only be `/sc:pr-submit`; `:146-155` the skill may not contain the words `integration` or `master`; `:158` no em or en dash.
- `tests/skills/test_release_prep_ends_at_open_pr.py:50-61` - the Wave 3 stop sentence ("Prep ends when its one pull request is open, green and clean; it is never run again after the merge, and it prints no command for a person to run.") must stay verbatim within two lines of the Wave 3 heading; the `PREP_PR_OPEN` table row stays verbatim; exactly Waves 0 to 3.
- `SKILL.md:80` (Return contract) is pinned by no test; its clause "what the owner does next" is the likeliest entry point of a relayed command.
- Owner decision of 17 Dec 2026 (Clay): after a merge prep is not run again; prep prints no command for a person to run.

Re-frame signals: the reported behaviour is NOT documented behaviour; the merge guard's printing of the clear command is documented and correct for pr-submit and must stay; a fix is limited by the pinned sentences: add text, never reword the pinned ones, mirror bullets in both files, and avoid the strings `gh pr`, `integration`, `master` and any new backticked `/sc:` command in the skill.
