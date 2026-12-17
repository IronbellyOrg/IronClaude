# Tier 1 observation

No repro command: the finding concerns the wording of two statements, not a runtime failure (`no repro available: nothing to run for a wording claim; the code path was read instead`).

Observed text (read this turn):
- src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:32-34: "...one retry compares the net change of that many newest commits on the base, but only after each of them reads the same (author time and subject) as the pull request's own commit at the same place; a squash or a two-parent merge never does."
- docs/designs/sc-closeout.md:282: "A squash merge never passes (its author time or subject is its own) and a two-parent merge never passes (it prints no line), so for them `match` stays `differs`."
- branch-landed.sh:168-178 (rebase_pairs): compares `git diff-tree -s --no-renames --format='%at %s'` of `${merge}~${i}` and `${head}~${i}`; `%at` is the author time in whole seconds, `%s` the subject line only; the pair is not a unique commit identity. A two-parent merge prints no line, so `[ -z "$a" ]` returns 1 (that part is exact).

## Callers

codegraph index_state=error (token graph:parse_failed); floor used: Grep. `rebase_pairs` is defined at branch-landed.sh:168 and called once, in the retry branch of branch-landed.sh (about line 209). The same comment text is mirrored in plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh (byte-identical copy checked by tests/commands/test_closeout_command.py).
