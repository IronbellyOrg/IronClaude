Status: complete

# Result, revision 3g: the skill never overwrites a value that is already set

Written 11 December 2026, 1:25 PM Central. Design only: nothing built, committed, pushed, or written to GitHub or ClickUp. The planning design is `design-spec.md` (1,241 lines) in `.dev/brainstorms/20261209-iteration-planning-skill/`. The edit log is `review-r3g/revise-log.md`, the brief for the edit is `review-r3g/revise-brief-3g.md`, and the text before the edit is `review-r3g/design-spec-before-r3g.md`.

| Status | Result |
|---|---|
| DONE | Clay's ruling is applied: no release write replaces a value that is already set on a story's issue or Project item; the automatic assignee removal is gone and a removal happens only on the approver's ruling. |
| DONE | The name check prints PASS (48 config fields, 37 error codes, 33 verbs, 26 templates, no dashes, "epic" only on allowed lines). |
| NEXT | Your yes or no on the two choices in section 3, and whether the changed passages get one independent review. This change rewrites release-write text, and no review has judged it. |

## 1. What changed

The ten write kinds, their names and their order are unchanged, as are the rules that `Approved` is written last, one whole second after the label, only by the writer account, never on an approved issue, and never with a comment or body edit. What changed is when each piece is written:

| Piece | Written only when | If it is already set to the plan's value | If it is set to something else |
|---|---|---|---|
| Board add | the issue is not on the board | in place, nothing written | not applicable |
| Iteration | the Project item's Iteration is empty | in place | left alone, recorded; does **not** stop `Approved` (the watcher does not read Iteration, `release-pieces.md` row 7) |
| Assignee | nobody is assigned | in place | left alone; the story gets **no** `Approved` (the watcher needs exactly the owner) |
| Assignee removal | never by itself; only on an approver ruling `assignee-remove` with quoted words | not applicable | not applicable |
| Trigger label | the label is missing | in place | not applicable |
| Pipeline | empty | in place | left alone; **no** `Approved` unless the approver accepts that level with a `pipeline` ruling |
| Status | empty or Backlog (as before) | in place | left alone; **no** `Approved` (any other value is one the watcher acts on differently or not at all) |
| `Approved` | not approved yet (as before), and the story has no blocking left-alone value | not applicable | not applicable |

- **Left alone is recorded and shown.** A value that differs is not written. The apply plan carries a row for it (a new column `blocks approved` makes the plan 14 columns), the journal records the new state `left-alone`, and the approval brief gets a section "Left alone" with one line per story and piece: "already set to X; the plan wanted Y; left alone", and whether it blocks `Approved`. The "what yes writes" counts leave these rows out, and a story held back this way is also named in the result block's escalations, so the planning outcome is `partial` while it waits on a person.
- **The leaving-person rule.** A leaving person's stories still go to new owners by the planning rules, but the old assignee stays on the issue until you give an `assignee-remove` ruling. Meanwhile the story gets no `Approved`, and the brief says "story <key> still has <login> assigned; ruling `assignee-remove` would clear it". Other open issues still assigned to a departed login are listed the same way.
- **Rulings.** `assignee-remove` is a new approver-only ruling kind (the old `assignee-keep` ruling of the requirements is retired, because nothing plans a removal by itself any more).
- **Where the text changed:** sections 1, 2 (new decision D27 and departure DV13), 7 (the leaving person), 7.1 (new paragraph "Values already set"), 8 (the `plan-writes`, `apply`, `live` and `ready-check` verbs), 9 (approval brief and the plan's column list), 10 (gate G13), 11 and 11.1 (write kinds, the order table, and the partial-failure table copied from the issue helper, which now states where this design differs from the helper), 14 (tests: new `test_never_overwrite.py` with a paired negative for every piece, and updated ruling and map tests), 15 and 16.

## 2. What I checked

The name check passes. No text now says the skill sets "exactly" an assignee set, replaces a Pipeline or Iteration, or removes an assignee by itself; the remaining "exactly the owner" lines state what the watcher needs or what condition (g) and `ready-check` verify. No release-write safety rule was loosened: this change only removes writes and adds conditions that withhold `Approved`.

## 3. Choices the editor made that you should confirm

1. **The approver's `move` ruling still overwrites the Iteration.** Your rule says the skill never overwrites a set value. The requirements already have a ruling `move` (approver only, with quoted words, naming the exact change), and the editor kept it as the one other exception next to `assignee-remove`, on the reading that an explicit ruling is the only way to change a set value. Recommendation: yes, keep it. Yes: `move` stays and a person can change an Iteration through an approver ruling. No: `move` is removed and the Iteration is only ever written when empty.
2. **Any Status already set to something else blocks `Approved`.** The brief said "a Status the watcher does not act on"; the editor found every value other than empty, Backlog or the planned word is either an acting value at another stage or a value the watcher ignores, so all of them block. A Pipeline of `None` cannot be accepted by a ruling, so such a story stays without `Approved` until a person changes it. Recommendation: yes. Yes: the stricter, simpler rule stands. No: tell me which Status values should let `Approved` through.

Consequence to know (not a question): a carried-over story keeps the ending iteration's Iteration value on the board, because Iteration is written only when empty. It does not stop `Approved`, and the brief says a person moves it on the board.

## 4. Review

This change edits release-write text (sections 7.1 and 11.1), which earlier reviews judged, and it has had no independent review of its own. Recommendation: one fresh review of the changed passages, with extra weight on conditions (a) to (g) of section 11.1, `ready-check`, and the copied partial-failure table. Yes: I run it and report the verdict. No: the change stands with the name check as its only check.

## 5. Not verified

Nothing was built. Whether the watcher treats a Status other than the planned word exactly as the design says rests on `release-pieces.md` row 7 and section 11.1, read from files and not re-checked against the live watcher code in this revision.
