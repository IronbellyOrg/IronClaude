# Option A: keep both installed as they are (Ponytail at lite, Pragmatic unchanged)

## Position

Change nothing. The overlap costs about 730 tokens of Ponytail rules per session start and per subagent, against 8,580 for Pragmatic, so Ponytail is about 8% of the style overhead (F1, F6). The saving from removing either side is small and the risk of removing it is real.

## Evidence

- Ponytail adds things Pragmatic does not have: the codebase map, the levels, the review, audit, debt and gain skills, and the closing "what I skipped" line (F9).
- Pragmatic adds the other 90% of its file: plain-English rules, tables, decision rules, evidence and delegation rules (F10).
- The word-for-word overlap is only 2-4% (F8). The two files say the same thing in different words, which reinforces the rule instead of fighting it.
- The ladder has sat in Pragmatic since 2026-09-27 and Ponytail was added on top of it on 2026-11-04 at lite, the mildest level (F4, F7). Lite was chosen to avoid a heavy second layer.

## Cost (R-1)

- Lite versus full: no difference in tokens sent (F1, lite is 14 tokens longer). The measured output saving of full is 45% on code tasks, but that benchmark had no output style installed (F12).
- Keeping everything as is costs nothing new.

## Overlap (R-2)

12 of 16 Ponytail rule lines have a Pragmatic counterpart (F8). About 815 tokens of the ladder block repeat in meaning (F7).

## Lost (R-3)

Nothing. That is the point of this option.

## Risk and check (R-4)

The risk is the closing-line clash (F11): replies end with a table and then a "Skipped:" line. This is a cosmetic cost of a few lines per reply. Check: read ten recent replies and count how often the "Skipped:" line adds a fact that the table did not already carry.

## Rollout (R-5)

No change. No file is edited and nobody is affected.
