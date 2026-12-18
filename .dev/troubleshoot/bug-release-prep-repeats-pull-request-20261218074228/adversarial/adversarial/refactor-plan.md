# Refactoring Plan: Merge into Base (Variant 3)

## Overview
- Base: Variant 3 (variant-3-original.md = fix-3, test-strategy lens)
- Incorporating strengths from: variant-2 (fix-2, architect lens), variant-1 (fix-1, root-cause lens)
- Planned changes: 7
- Risk level: Medium (overall; the merged text changes instruction wording whose effect on model behaviour is untested until a live re-run)

All wording below is final text for the merge executor to apply verbatim. Hard limits from the Documented constraints section of every variant stay in force: add text only and never reword the verbatim-pinned sentences (`SKILL.md:75` stop sentence, `SKILL.md:118` and `release-prep.md:66` bullet, the `PREP_PR_OPEN` row); no `gh pr`, `integration` or `master` in the skill; no new backticked `/sc:` command in the Waves section; no `E-` code in the Return contract text; no em or en dash anywhere; the skill's Will Not Do bullets and the command's Will Not bullets must stay equal.

## Planned Changes

### Change 1: Add a Wave 3 read-back sub-bullet with two fixed sentences (from Variant 2, with Variant 3's reason slot)
- **Source**: Variant 2, Proposed change item 1 (read-back of `merge_guard` and `merge_guard_live`, fixed command-free sentence for the held case); Variant 3, Proposed change item 1 (reason from `status`, "any other value or none is not called ready", `merge_guard_live` wins on disagreement)
- **Target**: Base, Proposed change: new first item "SKILL.md, Wave 3", placed before the Return contract item; the Wave 3 stop sentence stays untouched
- **Rationale**: REQ-1448002 names the Wave 3 exit and the Return contract; Variant 3 leaves Wave 3 untouched (conceded by Advocate C). Debate: S-001 (72%), C-002 merge (90%), C-003 (78%), X-002 (72%). A lookup sentence removes the empty slot that the model filled with pr-submit's clear command.
- **Integration point**: replaces nothing; insert as the new Proposed change item 1 and renumber the rest. Text to insert as a sub-bullet after the Wave 3 line and before its `Exit:` bullet:
  `   - Read back only `status`, `merge_guard` and `merge_guard_live` from the pr-submit result, and nothing else of its report: no command, flag or snippet it printed is repeated, copied or rebuilt, whatever its report tells a reader to do. With `merge_guard` `held`, the sentence about the pull request is: "The pull request is still a draft that pr-submit holds (<why, from `status`, in a few plain words>); the owner decides when to make it ready for review and merges it by hand." With any other value except `released`, or none, it is: "The pull request may still be a draft (<why, or that its draft state was not reported>); the owner checks it in GitHub before the hand merge." When `merge_guard_live` disagrees with `merge_guard`, it says what `merge_guard_live` says.`
- **Risk**: Medium. The sub-bullet ties prep to pr-submit's field names (`SKILL.md:283-284` of pr-submit); the nested Skill-tool result may not expose them (shared assumption A-001, QUALIFY). The unconditional first clause and the "or none" branch hold even then.

### Change 2: Keep Variant 1's unconditional ban inside the same bullet (from Variant 1)
- **Source**: Variant 1, Proposed change ("no command it names is repeated, copied or rebuilt, whatever its report tells a reader to do")
- **Target**: Base, Proposed change item 1 (already carried by Change 1's text)
- **Rationale**: A-001 (unanimous QUALIFY): keep an unconditional ban in case the field names are not readable. C-004: all three variants keep read-back, words and a ban; the wording is settled here.
- **Integration point**: no separate insertion; Change 1's text already carries the clause. Delete Variant 3's blanket clause "write no command, flag or code snippet for a person, whether pr-submit, the script or any other skill printed it" from the Return contract paragraph (see Change 3).
- **Risk**: Low

### Change 3: Replace the Return contract paragraph with a short pointer (Variant 3 base, modified; pointer from Variant 2)
- **Source**: Variant 3, Proposed change item 1 (paragraph under the Return contract); Variant 2, Proposed change item 2 (a clause pointing at the Wave 3 sentence)
- **Target**: Base, Proposed change item 1 (Return contract paragraph), replaced by the text below
- **Rationale**: C-006 (80%): the Return contract is where the model writes "what the owner does next" (`SKILL.md:80`). The held-draft sentences are authored once, in Wave 3 (Change 1). The long per-value paragraph and the blanket clause (which collides with prep's own pinned `next:` sentences at `SKILL.md:98-100`, `release-prep.md:50-52`) are dropped. The Return contract is partly pinned by `tests/skills/test_release_prep_recovery.py:109-129`: the first backticked `RELEASE_PREP STOPPED ...` template must stay in line 80, no `E-` code outside the table, and the word "table" must stay.
- **Integration point**: a new paragraph after line 80, with no backticked `RELEASE_PREP STOPPED` template and no `E-` code:
  `Every sentence about the pull request takes its words from this skill and the script's last line, never from the pr-submit report. When pr-submit did not release the pull request, the pull request sentence is the one Wave 3 gives. The limit of three sentences and the unchanged result line stay as they are.`
- **Risk**: Low

### Change 4: Keep the mirrored Will Not bullet and the Outputs sentence unchanged (Variant 3 base)
- **Source**: Variant 3, Proposed change items 2 to 4
- **Target**: Base, Proposed change items 2 to 4 (renumbered 3 to 5)
- **Rationale**: REQ-1448003; X-001 (94%), S-002 (93%), C-005 (94%): the bullet in both files is required by `tests/commands/test_release_prep_command.py:88-92`. The bullet's scope "that pr-submit or another skill printed, or build one from its text" already limits it to text from other skills, so prep's own rerun sentences stay allowed.
- **Integration point**: none beyond renumbering. Bullet text, in both files, word for word: `- Repeat, in any sentence or in the `next:` field, a command, flag or snippet that pr-submit or another skill printed, or build one from its text; say in words what the owner does.` Command Outputs sentence: `No sentence repeats a command that pr-submit printed; a held draft is said in words.`
- **Risk**: Low

### Change 5: Rewrite the test plan (Variant 3 base, modified; Variant 2 and Variant 1 test cases)
- **Source**: Variant 3, Test plan; Variant 2, Test plan; Variant 1, Test plan
- **Target**: Base, Test plan
- **Rationale**: C-007 (90%), X-003 (all three agree on the fact): "nothing copyable" already passes on today's text, so it is a regression pin and must not be listed as failing-first (`tests/skills/test_release_prep_protocol.py:166` already bans `gh pr`). REQ-1448004 needs tests that fail on today's text in all requested locations. The pinned first `git add` and `git commit` are at `tests/docs/test_release_procedure.py:280-281` (the base cited `test_release_prep_recovery.py:78-81` wrongly).
- **Integration point**: replace the Test plan with four cases in `tests/skills/test_release_prep_ends_at_open_pr.py`, short whitespace-flattened phrase checks, each location checked on its own:
  1. Failing first: the Wave 3 sub-bullet exists and contains "Read back only `status`, `merge_guard` and `merge_guard_live`", "no command, flag or snippet it printed is repeated, copied or rebuilt", "The pull request is still a draft that pr-submit holds" and "The pull request may still be a draft".
  2. Failing first: the Return contract paragraph contains "takes its words from this skill and the script's last line, never from the pr-submit report" and "the pull request sentence is the one Wave 3 gives".
  3. Failing first: the skill's Will Not Do and the command's `**Will Not:**` block each contain the new bullet (checked file by file), and the command's Outputs section contains "No sentence repeats a command that pr-submit printed".
  4. Regression pin, passes today and is labelled so: neither file contains `pr ready`, `--merge-guard` or `--resume`.
  Then run the five neighbouring test files, `make sync-dev` and `make verify-sync`. Pending, not performed: the live re-run.
- **Risk**: Low

### Change 6: Correct the Problem statement and Evidence (Variant 3 base, modified, from the debate and calibration notes)
- **Source**: Variant 3, Problem statement and Evidence; calibration notes (`tier1-calibration.md`, `tier2-*-calibration.md`); debate transcript
- **Target**: Base, Problem statement and Evidence
- **Rationale**: the filled-in command first appears at `run.jsonl:726-727` (one emission seen twice); earlier hits are the template form only, so the model built the command from loaded template text; `SKILL.md:75` already says without qualifier that prep "prints no command for a person to run" (the parenthetical scope is only at `:118` and `release-prep.md:66`); the Return contract is partly pinned by `test_release_prep_recovery.py:109-129`; the script's `next:` text "merge PR N in GitHub (the Merge commit button)" is false for a draft (`scripts/release_prep.py:437-444`).
- **Integration point**: edit the existing sentences in place; no new section.
- **Risk**: Low

### Change 7: Update the Risks and add the follow-up (Variant 3 base, modified)
- **Source**: Variant 3, Risks; Variant 2, Alternatives (script draft word); debate points C-003, A-001
- **Target**: Base, Risks
- **Rationale**: keep the stated risks (the model may still write a command; four sentences are possible again; length). Add: (a) the two fixed sentences make the held case a lookup, but a model can still ignore them; (b) A-001, the field names are not verified at the Skill-tool boundary; (c) a possible follow-up outside this issue's scope: a draft word on the script's `PREP_PR_OPEN` line (`scripts/release_prep.py:437-444`, pinned shape at `tests/release_prep/test_script_rules.py:24-28,105`).
- **Integration point**: append to the Risks list.
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-001 | Variant 1 reads `pr_url` | The script's `PREP_PR_OPEN` line already carries `pr=`; nothing needs `pr_url` (Advocate A conceded it) |
| C-005, X-001 | Variants 1 and 2 add no Will Not bullet and leave `release-prep.md` untouched | REQ-1448003 asks for the same boundary in both files; `tests/commands/test_release_prep_command.py:88-92` (94% confidence) |
| C-003, C-008 | Variants 1 and 2 cover `held` only | `off` includes an already-draft pull request (`merge-guard.md:295`); handled by the single catch-all "any other value except `released`, or none" instead of five separate texts |
| C-004 | Variant 3's blanket "write no command, flag or code snippet for a person" | Collides with prep's own pinned `next:` rerun sentences (`SKILL.md:98-100`, `release-prep.md:50-52`); the scoped Will Not bullet and Wave 3 clause cover the same ground |
| C-002 | Variant 3's model-composed per-value wording (five cases) | Two fixed sentences keep the held case a lookup and fit the three-sentence limit |
| X-003 | Variant 3's claim that all three test cases fail today | The "nothing copyable" case passes today; relabelled a regression pin (Change 5) |
| (outside scope) | Variant 2's alternative: a draft word on the script's `PREP_PR_OPEN` line | Needs a new fetch field and breaks the pinned last-line shape; recorded as a follow-up in Risks (Change 7) |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | The fixed sentences are ignored, or the fields are not readable, so the relay recurs | Remove the sub-bullet; the Will Not bullet and the Return contract pointer remain |
| 2 | Low | None beyond Change 1 | n/a (carried by Change 1) |
| 3 | Low | `test_release_prep_recovery.py:109-129` fails if an `E-` code or a second `RELEASE_PREP STOPPED` template slips in | Remove the paragraph |
| 4 | Low | The mirror test fails if the two bullets differ | Make the two copies identical |
| 5 | Low | A case passes on today's text and is mislabelled as failing-first | Relabel it a regression pin |
| 6 | Low | A cite is wrong | Fix the cite |
| 7 | Low | None | Edit the list |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-18T08:20:00Z
