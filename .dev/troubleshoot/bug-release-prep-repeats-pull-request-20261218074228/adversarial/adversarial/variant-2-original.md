# Fix proposal 2: Wave 3 read-back of the guard fields plus one fixed held-draft sentence (architect lens)

## Problem statement

Release prep relayed pr-submit's clear command (`gh pr ready <N> --repo <R>`) to the person when pr-submit left the pull request a held draft (issue 1448). Prep's other cross-skill call declares what comes back (`SKILL.md:45,66`: for the docs update, "reads nothing else back" and only `status` and `report_path`); Wave 3's call to pr-submit declares nothing, so everything pr-submit prints flows into the model's context. The Return contract asks for "what the owner does next" (`SKILL.md:80`) and gives the held case no source. The script cannot supply one: `PREP_PR_OPEN` carries no draft word (`scripts/release_prep.py:437-444`) and its fetch reads no draft field (`:352`). The model filled the empty slot from the nearest concrete text, pr-submit's clear command.

## Proposed change

Edit only `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, two additions, no reworded line:

1. Wave 3, a new sub-bullet after line 75 and before the `Exit:` bullet: from pr-submit's result block prep reads back only `merge_guard` and `merge_guard_live` and repeats nothing else of its report or instruction text. When `merge_guard` is `held`, or `merge_guard_live` shows a draft, the sentence about the pull request is: "The pull request is still a draft that pr-submit holds; the owner marks it ready for review on its GitHub page, checks it and merges it by hand." No command is printed for it, whether the script or pr-submit printed it, or the model could build it from their text.
2. Return contract, after "what the owner does next", a short clause: for a held draft, that sentence is the one Wave 3 gives.

No Will Not bullet is added; `release-prep.md` is untouched.

## Evidence

- `SKILL.md:45,66` (the DOCS_SYNC read-back); pr-submit `SKILL.md:283-284` exposes `merge_guard` and `merge_guard_live` as result fields; `scripts/release_prep.py:352,437-444`; `tests/release_prep/test_script_rules.py:24-28,105` (the pinned last-line shape rejects an extra field).
- Captured stream: the filled command first appears at `run.jsonl:726-727`; earlier hits are template text only.

## Risks

- A model may still add the command; the general ban stays as it was and only the fixed sentence is added.
- "Marks it ready for review on its GitHub page" may be read as an instruction; if so drop the clause after the semicolon, leaving the script's "merge PR N in GitHub (the Merge commit button)" line misleading for a draft.
- The three-sentence overrun seen at `run.jsonl:726` is addressed only by the designated slot, not a new limit.
- Covers `held` only (and a disagreeing `merge_guard_live`); `off`, `user_override`, `unavailable` get no wording.

## Test plan

- New in `tests/skills/test_release_prep_ends_at_open_pr.py`: Wave 3 holds the read-back of `merge_guard` and `merge_guard_live` and the fixed sentence, and the skill text has no `gh pr`.
- Existing, expected to keep passing: the five release-prep test files.
- Pending, not performed: the live re-run.

## Documented constraints to honor

- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:118` and `src/superclaude/commands/release-prep.md:66` (Will Not) - "Run a step of the page after the prep stop, or any release testing or release command, or print a command for a person to run (for the docs or for anything after the merge)." This exact sentence is pinned by `tests/skills/test_release_prep_runs_post_release.py:128-131`: a fix must add a separate sentence or bullet, not reword it.
- `tests/commands/test_release_prep_command.py:88-92` - the command's Boundaries bullets must equal the skill's Will Do and Will Not Do bullets, so every bullet change is made in both files.
- `tests/skills/test_release_prep_protocol.py:166` - the skill must not contain `gh pr` or `gh api` (so the prohibition cannot spell out the ready command).
- `tests/skills/test_release_prep_protocol.py:138` - in the Waves section a backticked `/sc:` command may only be `/sc:pr-submit`; `:146-155` the skill may not contain the words `integration` or `master`; `:158` no em or en dash.
- `tests/skills/test_release_prep_ends_at_open_pr.py:50-61` - the Wave 3 stop sentence ("Prep ends when its one pull request is open, green and clean; it is never run again after the merge, and it prints no command for a person to run.") must stay verbatim within two lines of the Wave 3 heading; the `PREP_PR_OPEN` table row stays verbatim; exactly Waves 0 to 3.
- `SKILL.md:80` (Return contract) is pinned by no test; its clause "what the owner does next" is the likeliest entry point of a relayed command.
- Owner decision of 17 Dec 2026 (Clay): after a merge prep is not run again; prep prints no command for a person to run.

Re-frame signals: the reported behaviour is NOT documented behaviour; the merge guard's printing of the clear command is documented and correct for pr-submit and must stay; a fix is limited by the pinned sentences: add text, never reword the pinned ones, mirror bullets in both files, and avoid the strings `gh pr`, `integration`, `master` and any new backticked `/sc:` command in the skill.
