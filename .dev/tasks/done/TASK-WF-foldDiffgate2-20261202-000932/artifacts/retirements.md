# Retirement record: Ledger, Ponytail and Armb (issue 877)

This is the written record of three spec-panel variants that issue 877 retires. The owner approved every outcome on 2026-11-29 with no amendment (`.dev/research/spec-panel-variants-877/findings.md`, Approval record, line 690). The findings table that gives each outcome and reason is at `findings.md` lines 12 to 15 (row 12 Ledger, row 14 Ponytail, row 15 Armb). A retire record has no manifest and no row is copied, because the archive under `.dev/` is the record (`findings.md:564`, under the heading at line 562).

Nothing here copies an archive file. The Diffgate variant is not retired: it is folded into the spec-panel Review Loop by the same change set, and its record is the change to Review Loop bullets 5 and 6 of the two command files.

## Ledger

- Outcome: `retire`.
- Reason, in plain words: the ledger's sealed record of findings and its owner counting rule are already carried by the stoprule mechanism, which is kept. Keeping the ledger's own 2,668-line script would add a second kind of ledger that does not map onto the shared finding model. Source: `findings.md` row 12, decision record Ledger (field 8).
- No file is promoted and no manifest row exists for this variant.
- The archive that remains the record: `.dev/experiments/346-validation/phase5/final-bundle/builds/ledger/source/spec-panel-ledger.md` (475 lines, sha256 `4624c31f3375581698f5abdb4b3c7b345563c7ea319c95aaa04bea5766512f14`, per `findings.md` Ledger field 1). It also has a mirror copy under `.dev/research/346-review-loop-experiments/exp346/` with the same hash.

## Ponytail

- Outcome: `retire`.
- Reason, in plain words: its fix audit edits the specification itself and needs a skill from an outside plugin; its other contracts (the owner counting rule and the held-count line) are carried by the stoprule mechanism and by the Diffgate fold. Source: `findings.md` row 14, decision record Ponytail (field 8).
- No file is promoted and no manifest row exists for this variant.
- The archive that remains the record: `.dev/experiments/346-validation/phase5/final-bundle/builds/ponytail/source/spec-panel-ponytail.md` (483 lines, sha256 `6f5612782eb8b50f86929ade75a096f3b3c9cee53abb4430558eaf3dba6d2137`, per `findings.md` Ponytail field 1), with a mirror copy of the same hash under `.dev/research/346-review-loop-experiments/exp346/`.

## Armb

- Outcome: `retire`.
- Reason, in plain words: it is the older base text of today's spec-panel command under another name, so there is nothing to promote; the findings table records that it differs from today's command in eight hunks, all of them differences between that older base and today. Source: `findings.md` row 15, decision record Armb (field 8).
- No file is promoted and no manifest row exists for this variant.
- The archive that remains the record: `.dev/experiments/346-validation/phase5/final-bundle/measurements/diffgate/reviews/instruments/commands/sc/spec-panel-armb.md` (472 lines, sha256 `00cab10e9ffd1a3e908895508cfb0620486c07f25e0222ac5890bee63068dff4`, per `findings.md` Armb field 1). Armb has no build and no mirror copy; its base text also survives as the stoprule fixture `spec-panel-armb-base.md`.
