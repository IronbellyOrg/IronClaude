# Task 7 reads: selection rules

## Code ranges read

All in `src/superclaude/skills/sc-iteration-plan-protocol/`:

- `scripts/lib/selection.py:139-196` (`first_rules`, rules 1 to 14 with their trailing `# n` markers), `:199-248` (`decide`, rules 15 and 16 in a loop to a fixpoint), `:101-136` (`effective_access`, `writers`: the candidate filter of rule 15), `:59-69` (`evidence_logins`: assignees, pull-request authors, branch-name prefix), `:84-98` (`gate_kind`, `questions`), `:251-267` (`check`), `:310-349` (`_overlay_live`, `_snapshot_values`), `:352-370` (`live_delta`), `:373-437` (`load_inputs`: where the hard prerequisites come from, lines 389 to 419).
- `scripts/iterplan.py:1499-1540` (`_select`: refuses unless wave 4 ended, then when a row has no card, then on any accounting problem).
- `scripts/lib/state.py:395-417` and `:454-492` (the wave 5 input hash: `@live-overlay`, `@rulings:5`), `data/vocabulary.json:2-58` (ruling kinds by authority), `:197-220` (`select_reasons_out`, `select_reasons_in`), `:383-412` (`ruling_kinds_by_wave`).
- Checks run: `./artifacts/t7-rules.log` (rule numbers 1 to 16 equal the markers; the 20 backticked words equal the vocabulary union both ways), `./artifacts/t7-overlay.log`, `./artifacts/t7-test.log` (1468 passed).

## Where the patch's table said something this code does not

The patch's hunk for `refs/select.md` did not apply (its removed side holds the later branch's `move` sentence). I wrote the file by hand from the patch text and the code above. Differences found and corrected:

1. `move` ruling: the patch says it writes the Iteration of that one issue at `apply`. This branch has no board write, so the ref keeps its own sentence (recorded here, writes no Iteration value).
2. Rule 3: the patch says an include "also lifts the older-iteration rule". The code returns at once (`selection.py:152`), so an include ends rules 4 to 14 for the issue (older iteration, milestone, held outside the team, umbrella, and every card rule). Rules 15 and 16 still apply. Corrected.
3. Rule 10: the patch says "the card's gate is a hold". The code reads the kind of the gate, the text before its first colon (`gate_kind`, `:84-85`, used at `:181`). Corrected.
4. Overlay: the patch names state and board iteration. The code also replaces the milestone (`:333`), which rule 6 reads, and the wave is marked stale only when the overlay changes a value (`live_delta`, `:352-370`; `state.py:463-473`). Corrected, in a section of its own.
5. Rule 7: the team is every person of the config, active or not; an outsider counts only when no active login is named (`:164-171`). Stated.
6. Rule 15: an unknown live read leaves the config value (`:101-107`). Stated.
7. `person` ruling: `select` reads it (rule 15, `:119`), but `ruling_kinds_by_wave` lists `person` under wave 6, so the wave 5 hash does not cover it (`state.py:410`, `data/vocabulary.json:383-397`). The ref now says it marks wave 6 stale and not wave 5. This is a code observation for the design owner, not changed here.

## Requirements versus code

The requirements file `merged-requirements.md` of the planning skill is not in this checkout. The three rules below are read from `evidence/revised-design.md` section 1.2 (DV15), which quotes it. They are NOT re-read against the file itself.

- Rule 4: the code leaves an issue alone when its board iteration is the ending iteration or the target iteration (`selection.py:155`); the requirements name only the ending one.
- Rule 7: the code uses a compound condition: the issue is picked up, a login in its evidence (assignees, authors of pull requests that close or name it, branch-name prefixes) is outside the team, and no login in the evidence is active (`selection.py:161-171`).
- Rule 13: the code reads it as the question answer `issue-owner-decides` together with size L or XL (`selection.py:188-190`).
- Added by this task, for the design page: rule 3 ends rules 4 to 14 (point 2 above), and `person` is read by wave 5 but listed under wave 6 (point 7 above).
