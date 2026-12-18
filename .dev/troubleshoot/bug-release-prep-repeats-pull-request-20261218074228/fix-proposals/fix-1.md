# Fix proposal 1: one Wave 3 read-back bullet (root-cause lens)

## Problem statement

Release prep relayed pr-submit's clear command (`gh pr ready <N> --repo <R>`) to the person when pr-submit left the pull request a held draft (issue 1448). The unqualified ban at `SKILL.md:75` and the Will Not bullet at `:118` did not stop it. Wave 3 has no rule about what to take from pr-submit's result, while the docs update has one (`SKILL.md:66`, "Read back only `status` and `report_path`"). The script's last line says "merge PR N in GitHub (the Merge commit button)", which is false for a draft, so "what the owner does next" had no true answer in prep's context.

## Proposed change

Edit only `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`. Add one sub-bullet under Wave 3 after line 75 and before the `Exit:` bullet (the Wave 3 stop sentence stays on its own line):

`   - Read back only `status`, `pr_url` and `merge_guard` from the pr-submit result; nothing else it printed is passed on, and no command it names is repeated, copied or rebuilt, whatever its report tells a reader to do. When `merge_guard` is `held`, the pull request is still a draft that pr-submit keeps: the sentence about what the owner does next says in plain words that the owner checks the pull request, makes it ready for review in GitHub, then merges it by hand, and gives no command.`

No Will Not bullet is added, so `release-prep.md` is untouched and the bullet-equality test is not triggered.

## Evidence

- `SKILL.md:66` is the read-back precedent for the docs update; `SKILL.md:75` has no equivalent for pr-submit.
- `SKILL.md:80` lets the model write "what the owner does next" with no source for the held case.
- The captured run: final message at `run.jsonl:726` holds the filled command; earlier stream lines hold only the template form.
- pr-submit prints the clear command by design (`merge-guard.md:135-140`, `:297-309`, `pr-submit.md:91-95`).

## Risks

- A model may keep its habit of closing with a concrete command whatever the bullet says.
- Ties prep to pr-submit's field names (`merge_guard`, `held`); a rename leaves the bullet pointing at nothing and no test catches it.
- Only `held` is covered: `off`, `user_override` and `unavailable` are not given wording.
- "Makes it ready for review in GitHub" is a step in words; a strict reading of "prints no command" might object.

## Test plan

- Existing, expected to keep passing: `uv run pytest tests/skills/test_release_prep_protocol.py tests/skills/test_release_prep_ends_at_open_pr.py tests/skills/test_release_prep_runs_post_release.py tests/skills/test_release_prep_recovery.py tests/commands/test_release_prep_command.py`.
- New in `tests/skills/test_release_prep_ends_at_open_pr.py`: find the Wave 3 sub-bullet that starts "Read back only `status`, `pr_url` and `merge_guard`"; assert it contains "no command" and `held`, and does not match `\bgh\s+pr\b`.
- Pending, not performed: a live re-run on a scratch repo where pr-submit ends `merge_guard: held` (about 18 US dollars); check only the final assistant message and the result record.

## Documented constraints to honor

- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:118` and `src/superclaude/commands/release-prep.md:66` (Will Not) - "Run a step of the page after the prep stop, or any release testing or release command, or print a command for a person to run (for the docs or for anything after the merge)." This exact sentence is pinned by `tests/skills/test_release_prep_runs_post_release.py:128-131`: a fix must add a separate sentence or bullet, not reword it.
- `tests/commands/test_release_prep_command.py:88-92` - the command's Boundaries bullets must equal the skill's Will Do and Will Not Do bullets, so every bullet change is made in both files.
- `tests/skills/test_release_prep_protocol.py:166` - the skill must not contain `gh pr` or `gh api` (so the prohibition cannot spell out the ready command).
- `tests/skills/test_release_prep_protocol.py:138` - in the Waves section a backticked `/sc:` command may only be `/sc:pr-submit`; `:146-155` the skill may not contain the words `integration` or `master`; `:158` no em or en dash.
- `tests/skills/test_release_prep_ends_at_open_pr.py:50-61` - the Wave 3 stop sentence ("Prep ends when its one pull request is open, green and clean; it is never run again after the merge, and it prints no command for a person to run.") must stay verbatim within two lines of the Wave 3 heading; the `PREP_PR_OPEN` table row stays verbatim; exactly Waves 0 to 3.
- `SKILL.md:80` (Return contract) is pinned by no test; its clause "what the owner does next" is the likeliest entry point of a relayed command.
- Owner decision of 17 Dec 2026 (Clay): after a merge prep is not run again; prep prints no command for a person to run.

Re-frame signals: the reported behaviour is NOT documented behaviour (the owner decision and the skill's own Wave 3 sentence say prep prints no command); the merge guard's printing of the clear command is documented and correct for pr-submit and must stay (the fix belongs in release prep's boundaries); a fix is limited by the pinned sentences: add text, never reword the pinned ones, mirror bullets in both files, and avoid the strings `gh pr`, `integration`, `master` and any new backticked `/sc:` command in the skill.
