observation-kind: string
producer-count: n/a

The observed datum is a free-text sentence (a command string quoted from a model's closing sentences), not a categorical value (enum word, status word or exit code), so S1.6.0b's enumeration of competing producers does not apply and no discriminator is required. The origin of the command text is not in dispute: the captured stream (`stage6/run.jsonl`, 2 hits) shows pr-submit ending `terminal_augment_no_response` and prep copying the clear command. The table below is informational: every non-Python hit of `gh pr ready` under `src/superclaude` (grep run 2026-12-18, 4 hits, 4 rows) so a fix author knows every place the text lives. The open question is why the copy was allowed (row M1), not which row emitted the value.

## Producers

| id | line | statement | exit statement | before/after started marker | wall-time compatible | cheap observable | surviving |
|---|---|---|---|---|---|---|---|
| P1 | src/superclaude/commands/pr-submit.md:94 | the command file's own "clear command" block `gh pr ready <N> --repo "$REPO"` | none cited | read by the model before pr-submit runs | yes | text in the stream | yes |
| P2 | src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:139 | the clear command printed once at engage and again in every held report | none cited | before the prep skill's closing sentences | yes | pr-submit report text in the stream | yes |
| P3 | src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh:165 | `gh pr ready ... --undo` run by the script (mutation, not printed text) | none cited | during pr-submit | yes | script exit status | yes |
| P4 | src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh:167 | `gh pr ready ...` run by the script (mutation, not printed text) | none cited | during pr-submit | yes | script exit status | yes |

P1 and P2 print the text for a person; P3 and P4 run the command and print nothing for a person. The run record (`stage6-record.md:26`) names the "clear command" that pr-submit prints when it holds a draft, which is P2 (and P1 as the command file's copy).

## Mechanism rows

| id | line | statement | note |
|---|---|---|---|
| M1 | src/superclaude/skills/sc-release-prep-protocol/SKILL.md:80 | Return contract lets the model write three free sentences with no filter on text taken from pr-submit's report | the copy step; not a grep hit of the datum |
