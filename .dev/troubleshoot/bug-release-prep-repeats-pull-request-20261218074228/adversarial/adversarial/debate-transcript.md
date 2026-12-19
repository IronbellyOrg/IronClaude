# Adversarial Debate Transcript

Persisted by the parent on receipt, 2026-12-18T08:09:30Z. CONDENSED: the three advocates returned long statements; each section below keeps the position, the steelman, the claims that cite evidence, the concessions, the A-001 response and the full per-point table. Quotes are verbatim from the returned statements.

## Metadata
- Depth: quick
- Rounds completed: 1 (Round 2 skipped: depth=quick; Round 2.5 invariant probe skipped: depth=quick; Round 3 skipped: depth=quick)
- Convergence achieved: 87.5% (14 of 16 diff points)
- Convergence threshold: 80%
- Focus areas: correctness, risk, test-coverage
- Advocate count: 3 (Variant A = fix-1, Variant B = fix-2, Variant C = fix-3; Mode A, advocates run on the session model with the read-only `troubleshoot-analyst` profile)
- Taxonomy coverage (AD-5): L1 covered (S-003, C-002), L2 covered (10 points), L3 covered (C-001, C-003, C-008, A-001); no forced round needed

## Round 1: Advocate Statements

### Variant A Advocate (session model, read-only profile)
**Position**: Variant A is the smallest and safest edit, in the one place where the model reads pr-submit's result. As written it fails REQ-1448001 (the reason), REQ-1448002 (the Return contract) and REQ-1448003 (Will Not); the final fix should add C's Will Not bullet in both files and a broader test.

**Steelman of Variant B**: The incident was an empty slot, not a missing prohibition: `SKILL.md:80` asks for "what the owner does next" and gives the held case no source, so the model took the nearest concrete text. A quoted command-free sentence turns the held case into a lookup. B touches both places the criteria name and reads `merge_guard_live`.

**Steelman of Variant C**: C matches the acceptance criteria and the real failure surface: the same boundary in both files (`tests/commands/test_release_prep_command.py:88-92` forces them to move together), all five guard values (`off` includes an already-draft pull request), the reason from `status` (`terminal_augment_no_response`, pr-submit `SKILL.md:276`), a ban on commands, flags and snippets, and per-file test checks.

**Key strengths claimed**:
1. Smallest change; the stop sentence and the `:118` bullet are untouched; the stop-sentence test reads `lines[start : start + 2]` and the sentence is in the heading line, so an inserted bullet cannot break it.
2. Copies a rule that already works: `SKILL.md:66` "Read back only `status` and `report_path` from its result block... nothing is printed for the owner to run in its place".
3. The fields exist under those names (pr-submit `SKILL.md:276`, `:277`, `:283`); its new test fails on today's text; the new text passes every pinned rule (`test_release_prep_protocol.py:166`, `:138`, `:146-149`, `:158`).

**Weaknesses identified in Variant B**: no Will Not bullet (REQ-1448003); the fixed sentence has no reason because B never reads `status` (REQ-1448001); relies on parsing the `merge_guard_live` object; one-assertion test plan.
**Weaknesses identified in Variant C**: the blanket "write no command, flag or code snippet" collides with the `next:` rows at `SKILL.md:98-100`; `off` handling could call an ordinary clean pull request possibly a draft; leaves the Wave 3 exit untouched (REQ-1448002); largest change; one test case is a regression pin.

**Concessions**: A has no Will Not bullet in either file (REQ-1448003 unmet); leaves the Return contract untouched; says nothing about why the pull request is held; covers only `held`; `pr_url` is not needed; one-location test.

**A-001 response**: QUALIFY. The model does see pr-submit's text and the fields are documented (`SKILL.md:276-284`), but nobody verified that a nested Skill-tool result exposes them under those names; keep an unconditional ban and add C's "or none" fallback.

| point | superior | one-line evidence |
|---|---|---|
| S-001 | B | Wave 3 plus a Return contract clause matches REQ-1448002 |
| S-002 | C | REQ-1448003 needs the bullet in both files |
| S-003 | A | A is one quoted bullet |
| C-001 | C | `status` gives the reason |
| C-002 | MERGE | B's fixed sentence plus C's reason slot |
| C-003 | C | `off` includes an already-draft pull request |
| C-004 | MERGE | A's unconditional ban plus C's per-value words |
| C-005 | C | only C supplies the mirrored bullet |
| C-006 | C | REQ-1448002 asks the Return contract to cover it |
| C-007 | C | only test over every requested location |
| C-008 | C | only C lists the other values |
| C-009 | C | pr-submit also prints `--merge-guard off` and a hand-run review command |
| X-001 | C | REQ-1448003 settles it |
| X-002 | B | the incident was an empty slot |
| X-003 | A | A's and B's new tests fail first; C's case 3 already passes |
| A-001 | QUALIFY | keep an unconditional ban, add "or none" |

### Variant B Advocate (session model, read-only profile)
**Position**: B has the best design for stopping the relay (an allow-list read-back plus one fixed sentence, so the held case is a lookup instead of an empty slot), but it is incomplete against the criteria: no reason for the hold (REQ-1448001), no Will Not bullet (REQ-1448003). The final fix needs two of C's parts.

**Steelman of Variant A**: smallest change that hits the cause; copies the `SKILL.md:66` precedent; adds "no command it names is repeated, copied or rebuilt, whatever its report tells a reader to do"; never touches the pinned Will Not sentence.
**Steelman of Variant C**: the only variant that meets all four criteria on their face; reads `status` for a reason; mirrored bullet in both files plus an Outputs sentence; covers all five values plus an absent one; per-file test checks; found that `off` also means "the PR was already a draft" (`merge-guard.md:295`).

**Key strengths claimed**:
1. Fixes the mechanism, not just the ban: lines 75 and 118 already banned the behaviour and it still happened; the script cannot supply a true draft sentence (`scripts/release_prep.py:352`, `:437-444`; no "draft" in the file); a fixed sentence leaves nothing to invent. (Rests on the stream capture, which this advocate did not open.)
2. Covers both places REQ-1448002 names (Wave 3 and the Return contract).
3. Follows the in-repo precedent (`SKILL.md:45`, `:66`) and reads `merge_guard_live` (pr-submit `SKILL.md:284`).
4. An allow-list covers more than the clear command (`--merge-guard off`, the hand-run review step).
5. One sentence fits the three-sentence limit; the test can pin the sentence exactly; no collision with pinned text.

**Weaknesses identified in Variant A**: no Return contract text (REQ-1448002), no Will Not (REQ-1448003), no reason (REQ-1448001); repeats the prohibition-plus-compose style that failed; reads `pr_url`, which nothing needs.
**Weaknesses identified in Variant C**: leaves Wave 3 untouched; blanket clause beside the pinned rerun commands (`SKILL.md:98-100`); third test case already passes; five per-value texts where only `held` has a shown bug; relies partly on the script's last line, which is false for a draft (`scripts/release_prep.py:439`).

**Concessions**: no reason given; no Will Not bullet and no `release-prep.md` change; the Return contract clause is only a pointer; thin test plan; no fall-through when `merge_guard` cannot be read; "is still a draft" is asserted for every `held` (a halt before the push can also be `held`); behaviour unproven until the live re-run; the script line stays misleading.

**A-001 response**: QUALIFY. Field names are documented (`SKILL.md:283-284`); the Skill-tool read is unproven; B's rule has no "not readable" branch and should add one (when `merge_guard` is missing or is anything other than `released`, do not call the pull request ready).

| point | superior | one-line evidence |
|---|---|---|
| S-001 | B | only B edits both places REQ-1448002 names |
| S-002 | C | REQ-1448003 needs `release-prep.md` |
| S-003 | C | low weight |
| C-001 | C | only C reads `status` |
| C-002 | MERGE | B's fixed sentence plus a short reason clause keyed on `status` |
| C-003 | MERGE | B's held sentence plus C's catch-all |
| C-004 | B | allow-list plus a fixed sentence replaces the empty slot |
| C-005 | C | REQ-1448003 and the mirror test require it |
| C-006 | MERGE | keep B's single-source pointer, add C's explicit "no command" and reason |
| C-007 | C | each location checked separately; drop C's already-passing case |
| C-008 | C | only C found the `off` case |
| C-009 | B | the allow-list covers every printed command; add "flag or snippet" |
| X-001 | C | B's "not needed" is wrong against the criteria |
| X-002 | B | a fixed sentence removes the model's choice, but needs a reason |
| X-003 | B | B's test fails first; C's third case already passes |
| A-001 | QUALIFY (B) | add a "none" fall-through |

### Variant C Advocate (session model, read-only profile)
**Position**: C is the only variant that meets all four acceptance criteria and covers all five `merge_guard` values; its real gap is that the Wave 3 exit is untouched, and REQ-1448002 names it. Keep C's structure and add one short Wave 3 clause.

**Steelman of Variant A**: the model failed where text enters its context; A has an in-file precedent (`SKILL.md:66`), is the smallest diff, and rightly says the script's "merge PR N in GitHub (the Merge commit button)" is false for a draft.
**Steelman of Variant B**: a lookup beats a prohibition; the slot at `SKILL.md:80` had no true source; one fixed sentence leaves nothing to invent; B reads `merge_guard_live` and adds a Return contract pointer.

**Key strengths claimed**:
1. Meets REQ-1448003 (bullet in both files; `tests/commands/test_release_prep_command.py:88-92`); A and B both write "No Will Not bullet is added".
2. The only variant that gives a reason (REQ-1448001) via `status` (`terminal_augment_no_response`, pr-submit `SKILL.md:276`).
3. Covers the Return contract, where the relay happened (`SKILL.md:80`).
4. Covers every `merge_guard` value; `off` includes an already-draft pull request (`merge-guard.md:295`) and prep always runs `--monitor 3`; `held` has many causes (`merge-guard.md:308-311`).
5. Fails safe when the field is missing ("or none"); blocks every copied command, flag or snippet (`merge-guard.md:121`; pr-submit `SKILL.md:269`); tests fit REQ-1448004 best (`test_release_prep_command.py:95-103` pattern).
6. Knows the Return contract is partly pinned: `test_release_prep_recovery.py:109-129` needs the STOPPED template to be the first match in that section, no `E-` code outside the table, and the word "table". (The parent corrects the earlier cards, which said `SKILL.md:80` is pinned by no test.)

**Weaknesses identified in Variant A**: fails REQ-1448002, 1448003 and the "why" part of 1448001; its core rule is the kind of "do not" that already failed; lists `pr_url`, which prep does not need.
**Weaknesses identified in Variant B**: covers `held` only (its Risks says so); thinnest test (its `gh pr` check already passes at `test_release_prep_protocol.py:166`); no `release-prep.md` change.

**Concessions**: Wave 3 untouched (REQ-1448002 names the exit); blanket clause could be read against prep's own stop lines (`SKILL.md:98-100`, `release-prep.md:50-52`), so scope it like the Will Not bullet; the `status` reason loses detail (the causes in `merge-guard.md:308-311`); largest change and longest paragraph in a skill the model already ignored once; test case 3 passes today (regression pin); no variant has shown the model behaves differently.

**A-001 response**: QUALIFY. Fields documented, nested result unverified; only C's "or none" branch fails safe; verification is the pending live re-run.

| point | superior | one-line evidence |
|---|---|---|
| S-001 | MERGE | C's Return contract plus Will Not, plus a short Wave 3 clause from B or A |
| S-002 | C | REQ-1448003 requires `release-prep.md` |
| S-003 | C | presentation only |
| C-001 | C | only C reads `status` |
| C-002 | MERGE | B's lookup idea with C's per-value reasons |
| C-003 | C | `off` includes an already-draft pull request (`merge-guard.md:295`) |
| C-004 | C | read-back limit, then words per value, then a ban; narrow the blanket clause |
| C-005 | C | A and B cannot meet REQ-1448003 without it |
| C-006 | C | the slot is at `SKILL.md:80`; the recovery test pins only the STOPPED template there |
| C-007 | C | Return contract, both bullets separately, the Outputs sentence; case 3 is a regression pin |
| C-008 | C | `merge-guard.md:308-311` lists the held causes |
| C-009 | C | pr-submit also prints `--merge-guard off` and a hand-run review command |
| X-001 | C | A and B both write "No Will Not bullet is added" |
| X-002 | MERGE | B's fixed sentence against drift, C's per-value reasons for REQ-1448001 |
| X-003 | C | C's Test plan labels case 3 "Passes today (regression pin)"; case 3 is optional |
| A-001 | C | QUALIFY; only C's "or none" branch fails safe |

## Round 2: Rebuttals

Skipped: depth=quick.

## Round 3: Final Arguments

Skipped: depth=quick.

## Scoring Matrix

Winner is the majority letter; where an advocate voted MERGE with content identical to the majority combination, that counts as agreement. Confidence follows the protocol ranges (unanimous 90-94%, clear majority 70-89%, contested 50-69%).

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | B placement (Wave 3 plus a Return contract clause), with C's Will Not additions | 72% | A and B pick B; C wants its Return contract and Will Not placement plus a Wave 3 clause; REQ-1448002 names both places |
| S-002 | C (skill and command both edited) | 93% | unanimous; REQ-1448003; `tests/commands/test_release_prep_command.py:88-92` |
| S-003 | C | 65% | A prefers A's compactness; B and C prefer C's checklist; presentation only |
| C-001 | C (`status` read back; add `merge_guard_live` and `merge_guard`) | 92% | unanimous; `status` carries the reason (pr-submit `SKILL.md:276`) |
| C-002 | MERGE: B's fixed command-free sentence plus a short reason from `status` | 90% | all three vote MERGE with the same content |
| C-003 | C (any value other than `released`, or none, is not called ready) | 78% | A and C pick C; B votes MERGE with the same catch-all; `merge-guard.md:295` |
| C-004 | UNRESOLVED by letter (A: MERGE, B: B, C: C) | 50% | all three keep a read-back limit, words and a scoped ban; the wording is settled in the refactor plan |
| C-005 | C (Will Not bullet in both files) | 94% | unanimous; REQ-1448003 |
| C-006 | C (Return contract paragraph), with B's pointer so the sentence is authored once | 80% | A and C pick C; B votes MERGE keeping the pointer |
| C-007 | C (tests over every requested location; case 3 relabelled a regression pin) | 90% | unanimous |
| C-008 | C | 90% | unanimous; B limits the new wording to `held`, a live disagreement and "none" |
| C-009 | C (command, flag or snippet) scoped to text from another skill's output | 75% | A and C pick C; B picks B but asks for C's wording |
| X-001 | C (the mirrored bullet is needed) | 94% | unanimous; A and B both wrote "No Will Not bullet is added" |
| X-002 | B (fixed sentence), with a reason added | 72% | A and B pick B; C votes MERGE with the same content |
| X-003 | UNRESOLVED by letter (A: A, B: B, C: C) | 50% | all three agree on the fact: C's case 3 passes today and is a regression pin |
| A-001 | QUALIFY: keep an unconditional ban and add an "or none" fallback | 90% | unanimous |

## Convergence Assessment
- Points resolved: 14 of 16
- Alignment: 87.5%
- Threshold: 80%
- Status: CONVERGED (taxonomy coverage met; invariant probe gate not applied at depth quick)
- Unresolved points: C-004, X-003
- Debate-wide agreement (each advocate conceded its variant's gaps against REQ-1448001 to 003): the best fix is a combination, not a single variant. Advocate A: "The final fix should add C's Will Not bullet in both files and a broader test." Advocate B: "The final fix needs two of C's parts." Advocate C: "Keep C's structure and add one short Wave 3 clause."
