# Recorder pass rule (issue 1666, part 02)

## In plain words

Background: the recorder adds up token counts from saved sessions. This is the rule that says whether its sum for a session is right.
What each answer does: No answer needed; this records the rule.
Risks: a small loss that both sums share still passes, and the 3% figure comes from three sessions of one folder.

## Source: Decide's pick

This is Decide's pick, not the owner's own words: run `20261227T074224Z-jev-guard-1790-1666`, decision `d4`, pick `o3`, confidence moderate. The coordinator passed it on and approved the plan. Rationale, verbatim:

> The original 1% cannot be met for a reason not yet explained, and more exploring (o4) has no clear end. The proposed rule as written (o1) can hardly fail: if F is derived the same way as R they match by construction, and any amount of missing usage passes. Separate code for F keeps the check independent, and a 3% cap still catches a recorder that loses whole files or calls. The 3% is set from three sessions outside the 12, before the freeze.

## The rule

Each session is checked on its own, per requested model name and per token kind (new input, cached read, cache write, output).

- R: the `main_plus_helpers` figure of the recorder's `totals_check` row.
- T: the `total` figure of the same row, the client's last running total in the main file.
- F: the saved-reply sum of `expcost/savedsum.py`, which shares no code with the recorder. The last line of a reply id in a file counts. An id in several files counts once, as the copy whose four counts are all at least as large; when no copy is, or the copies name different models, the file set is refused. Lines of model `<synthetic>` are not replies.

The session **fails** when, for any model and token kind, R differs from F, or R is above T, or `(T - R) * 100 > 3 * T` in whole numbers. A missing figure is 0, so a model with a non-zero count only in T, R or F fails. It also fails when either sum refuses a file, or when a count of the last running total is not a whole number of 0 or more. A session whose main file can be read and holds no running total is **not-checked**. Otherwise it **passes**.

Command, from the experiment folder: `uv run python -m expcost.recorderrule <session file> ...`.

## Limits

- The rule replaces the issue's 1% with 3%. No named cause sets that figure; it comes from three sessions of one folder, where the largest shortfall was 2.04%.
- Both sums read the same saved files. A reply missing from those files is caught only when it takes the shortfall above 3%, so the part's check "Removing one reply from a test file makes the check fail" holds only when the removal takes a session past 3%. A recorder that loses a small call still passes if the saved-reply sum loses it too.
- A clash between two files over one reply id is refused with the id and no line; the file names are given when the recorder's reader refuses it, not when only the saved-reply sum does.
- A session with no running total is not-checked even if a helper file or a reply line in it would be refused. A main file with a line that is not valid JSON, is not a record of a known type, or is a running total without its counts fails instead.
- A session file that cannot be opened stops the command with an error; it never gives a pass.
