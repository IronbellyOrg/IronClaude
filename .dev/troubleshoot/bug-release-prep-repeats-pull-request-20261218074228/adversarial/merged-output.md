<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 3 (fix-3) -->
<!-- Merge date: 2026-12-18T08:16:46Z -->

<!-- Source: Base (original, modified); title updated to match the content of Changes 1, 3 and 5 (the Wave 3 sub-bullet with two fixed sentences, the Return contract pointer and the four-case test) -->
# Fix proposal 3 (merged): Wave 3 read-back with two fixed sentences, Return contract pointer, mirrored bullet, four-case test

## Problem statement

<!-- Source: Base (original, modified); corrected per Change 6 (first appearance of the filled-in command, scope of SKILL.md:75, the script's next: text is false for a draft) -->
Release prep relayed pr-submit's clear command (`gh pr ready <N> --repo <R>`) to the person when pr-submit left the pull request a held draft (issue 1448). `SKILL.md:75` already says without qualifier that prep "prints no command for a person to run" (the parenthetical scope appears only at `SKILL.md:118` and `release-prep.md:66`) and the model broke it, so a plain extra "do not" may fail the same way. The filled-in command first appears at `run.jsonl:726-727` (one emission seen twice); earlier hits are the template form only, so the model built the command from loaded template text. The Return contract (`SKILL.md:80`) asks for "what the owner does next" and says nothing for a held draft; the prep skill has no limit on what it copies back from the pr-submit result, while for the docs update it does (`SKILL.md:66`). The script's `PREP_PR_OPEN` line ignores a draft (`scripts/release_prep.py:434-444`), and its `next:` text "merge PR N in GitHub (the Merge commit button)" is false for a draft (`scripts/release_prep.py:437-444`). The relayed text is not only `gh pr ready`; pr-submit also prints `--merge-guard off` (`merge-guard.md:121`, `pr-submit.md:98`) and a hand-run review command (pr-submit `SKILL.md:269`).

## Proposed change

<!-- Source: Base (original, modified); the count and the item list changed per Changes 1, 3 and 4 -->
Five text edits plus tests, no change to line 75 or line 118:

<!-- Source: Variant 2, Proposed change item 1, and Variant 3, Proposed change item 1 (reason slot, "any other value or none"); merged per Change 1. Unconditional ban from Variant 1, Proposed change; merged per Change 2 -->
1. `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, Wave 3: a new sub-bullet after the Wave 3 line and before its `Exit:` bullet (the Wave 3 stop sentence stays untouched; the text has no `gh pr`, no `E-` code and no new `/sc:` token). Text to insert verbatim:

```text
   - Read back only `status`, `merge_guard` and `merge_guard_live` from the pr-submit result, and nothing else of its report: no command, flag or snippet it printed is repeated, copied or rebuilt, whatever its report tells a reader to do. With `merge_guard` `held`, the sentence about the pull request is: "The pull request is still a draft that pr-submit holds (<why, from `status`, in a few plain words>); the owner decides when to make it ready for review and merges it by hand." With any other value except `released`, or none, it is: "The pull request may still be a draft (<why, or that its draft state was not reported>); the owner checks it in GitHub before the hand merge." When `merge_guard_live` disagrees with `merge_guard`, it says what `merge_guard_live` says.
```

<!-- Source: Base (original, modified); the Return contract paragraph replaced per Change 3 (pointer idea from Variant 2, Proposed change item 2); Variant 3's long per-value paragraph and its blanket clause removed -->
2. Same file, Return contract: a new paragraph after line 80, with no backticked `RELEASE_PREP STOPPED` template, no `E-` code, no `gh pr` and no `/sc:` token. Text to insert verbatim:

```text
Every sentence about the pull request takes its words from this skill, the script's last line and the three fields Wave 3 names, never from the rest of the pr-submit report. When pr-submit left the pull request a held draft, or did not release it, the pull request sentence is the one Wave 3 gives, and no command, flag or snippet is written. The limit of three sentences and the unchanged result line stay as they are.
```

<!-- Source: Base (original); renumbered from item 2 per Change 4 -->
3. Same file, a new Will Not Do bullet, added as the last bullet of that section, verbatim:

```text
- Repeat, in any sentence or in the `next:` field, a command, flag or snippet that pr-submit or another skill printed, or build one from its text; say in words what the owner does.
```

<!-- Source: Base (original); renumbered from item 3 per Change 4 -->
4. `src/superclaude/commands/release-prep.md`: the same bullet word for word, as the last bullet under `**Will Not:**`, so it sits in the same position as in the skill (required by `tests/commands/test_release_prep_command.py:88-92`, which compares the two bullet lists in order).

<!-- Source: Base (original); renumbered from item 4 per Change 4 -->
5. `release-prep.md:40`, append to the Outputs paragraph, verbatim: "No sentence repeats a command that pr-submit printed; a held draft is said in words."

<!-- Source: Base (original, modified); short Tests paragraph added at the request of the merge task brief, pointing to the Test plan section -->
Tests: the four test cases are listed in the Test plan section below.

## Evidence

<!-- Source: Base (original, modified); first three bullets from the base kept, bullets added per Change 6 -->
- `SKILL.md:66,75,80,118`, `release-prep.md:40,66`; `scripts/release_prep.py:434-444`; `merge-guard.md:121,293-299,308-311`; `pr-submit.md:94,98`; pr-submit `SKILL.md:269,276,283-284`.
- A rule that covers only `held` would leave `off` (which includes a pull request that was already a draft, `merge-guard.md:295`) described as ready; the sub-bullet therefore treats every value except `released` as not ready.
- Pinned tests checked: `test_release_prep_protocol.py:138,146-155,158,166`; `test_release_prep_recovery.py:112-113,127-129`; `tests/docs/test_release_procedure.py:280-281`; `test_release_prep_runs_post_release.py:107-120,123-131`; `test_release_prep_ends_at_open_pr.py:50-61`; `test_release_prep_command.py:88-92`.
- The filled-in command first appears at `run.jsonl:726-727` (one emission seen twice); earlier hits are the template form only, so the model built the command from loaded template text.
- `SKILL.md:75` says without qualifier that prep "prints no command for a person to run"; the parenthetical scope is only at `SKILL.md:118` and `release-prep.md:66`.
- The Return contract is partly pinned by `tests/skills/test_release_prep_recovery.py:109-129`: the first backticked `RELEASE_PREP STOPPED ...` template must stay in line 80, no `E-` code may appear outside the table, and the word "table" must stay.
- The script's `next:` text "merge PR N in GitHub (the Merge commit button)" is false for a draft (`scripts/release_prep.py:437-444`).

## Risks

<!-- Source: Base (original, modified); kept per Change 7 (the model may still write a command; four sentences possible again; length, reworded for the new text placement); blanket-wording and regression-pin risks dropped because Change 3 removes the blanket clause and Change 5 labels the regression pin in the Test plan -->
- The model may still write a command; the read-back limit limits what it writes, not what is in its context.
- Four sentences are possible again (the captured run overran the three-sentence limit).
- Longer Wave 3 and Return contract text; edits in two source files plus a test file.
<!-- Source: Variant 2, Alternatives and debate points C-003 and A-001; added per Change 7 -->
- The two fixed sentences make the held case a lookup, but a model can still ignore them.
- The sub-bullet ties prep to pr-submit's field names (`status`, `merge_guard`, `merge_guard_live`; pr-submit `SKILL.md:283-284`). The field names are not verified at the Skill-tool boundary: the nested Skill-tool result may not expose them (shared assumption A-001 of the debate). The unconditional first clause of the sub-bullet and the "or none" branch hold even then.
- A possible follow-up outside this issue's scope: a draft word on the script's `PREP_PR_OPEN` line (`scripts/release_prep.py:437-444`; its last-line shape is pinned at `tests/release_prep/test_script_rules.py:24-28,105`). It is not part of this proposal.

## Test plan

<!-- Source: Base (original, modified); rewritten per Change 5 with the test cases of Variant 2 and Variant 1 (four cases, regression pin relabelled) -->
Added to `tests/skills/test_release_prep_ends_at_open_pr.py`, with a local section helper in the shape of `test_release_prep_runs_post_release.py:59-62`: short whitespace-flattened phrase checks, each location checked on its own.
1. Failing first: the Wave 3 sub-bullet exists and contains "Read back only `status`, `merge_guard` and `merge_guard_live`", "no command, flag or snippet it printed is repeated, copied or rebuilt", "The pull request is still a draft that pr-submit holds" and "The pull request may still be a draft".
2. Failing first: the Return contract paragraph contains "takes its words from this skill, the script's last line and the three fields Wave 3 names, never from the rest of the pr-submit report", "a held draft" and "the pull request sentence is the one Wave 3 gives, and no command, flag or snippet is written" (plain ASCII apostrophes).
3. Failing first: the skill's Will Not Do and the command's `**Will Not:**` block each contain the new bullet (checked file by file), and the command's Outputs section contains "No sentence repeats a command that pr-submit printed".
4. Regression pin, passes today and is labelled so: neither file contains `pr ready`, `--merge-guard` or `--resume`.

Case 1 is scoped to the Wave 3 sub-bullet (the phrase "Read back only" also appears at `SKILL.md:66`). The module docstring of `tests/skills/test_release_prep_ends_at_open_pr.py` (lines 5-6) says "Every case failed on the text before the change"; case 4 passes today, so reword that sentence or keep case 4 in a separate, labelled test. Then run the five neighbouring test files, `make sync-dev` and `make verify-sync` (no `plugins/` copy of the two files exists, and `.claude/` is never staged). Pending, not performed: the live re-run.

<!-- Source: parent addition after the Wave 4 sanity review (self-review.md): follow-up notes that are not part of this fix -->
Follow-ups outside this fix, from the sanity review: `docs/user-guide/commands.md` lines 467, 484 and 486 describe `PREP_PR_OPEN` and "open, green and clean" with no held-draft case and still say prep is run again after the merge (a separate gap); a held draft still reaches `PREP_PR_OPEN` because the script ignores drafts (`scripts/release_prep.py:437-444`), so it does not end in `E-SUBMIT`.

## Documented constraints to honor

<!-- Source: Base (original) -->
- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:118` and `src/superclaude/commands/release-prep.md:66` (Will Not) - "Run a step of the page after the prep stop, or any release testing or release command, or print a command for a person to run (for the docs or for anything after the merge)." This exact sentence is pinned by `tests/skills/test_release_prep_runs_post_release.py:128-131`: a fix must add a separate sentence or bullet, not reword it.
- `tests/commands/test_release_prep_command.py:88-92` - the command's Boundaries bullets must equal the skill's Will Do and Will Not Do bullets, so every bullet change is made in both files.
- `tests/skills/test_release_prep_protocol.py:166` - the skill must not contain `gh pr` or `gh api` (so the prohibition cannot spell out the ready command).
- `tests/skills/test_release_prep_protocol.py:138` - in the Waves section a backticked `/sc:` command may only be `/sc:pr-submit`; `:146-155` the skill may not contain the words `integration` or `master`; `:158` no em or en dash.
- `tests/skills/test_release_prep_ends_at_open_pr.py:50-61` - the Wave 3 stop sentence ("Prep ends when its one pull request is open, green and clean; it is never run again after the merge, and it prints no command for a person to run.") must stay verbatim within two lines of the Wave 3 heading; the `PREP_PR_OPEN` table row stays verbatim; exactly Waves 0 to 3.
<!-- Source: Base (original, modified) - corrected by the parent after the merge: the base said SKILL.md:80 is pinned by no test, which the debate (Advocate C) and the Evidence section show is wrong; resolves the conflict the merge log reported -->
- `SKILL.md:80` (Return contract) is partly pinned by `tests/skills/test_release_prep_recovery.py:109-129` (see Evidence); its clause "what the owner does next" is the likeliest entry point of a relayed command.
- Owner decision of 17 Dec 2026 (Clay): after a merge prep is not run again; prep prints no command for a person to run.

Re-frame signals: the reported behaviour is NOT documented behaviour; the merge guard's printing of the clear command is documented and correct for pr-submit and must stay; a fix is limited by the pinned sentences: add text, never reword the pinned ones, mirror bullets in both files, and avoid the strings `gh pr`, `integration`, `master` and any new backticked `/sc:` command in the skill.
