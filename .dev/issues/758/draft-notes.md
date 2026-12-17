# Draft notes

Leave a list empty (write "None") when there is nothing to report. The orchestrator asks the user one question only when either list has an item.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). -->

- The existing decision-request rules (one question at a time, self-sufficient options, answer lines) live in src/superclaude/output-styles/pragmatic.md:52-57 and :43.
- The existing drift-guard test file for pragmatic.md is tests/commands/test_pragmatic_plain_english.py (bullet assertions at lines 18-26).
- Related rules: RULES.md "Verification Before Recommendation" (src/superclaude/core/RULES.md:54-66).
- Assumption: the change is confined to src/superclaude/output-styles/pragmatic.md (Pragmatic output style) and its .claude/ mirror via make sync-dev; no core/RULES.md or command edits, because flags.md classifies the type as core via the output-style layer and no non-Pragmatic surface was found that defines user-question behaviour separately.
- Assumption: file-content assertions in tests/commands/test_pragmatic_plain_english.py are the right test vehicle (no runnable harness exists for output styles; the repo already tests pragmatic.md this way).

## Contradictions

<!-- Each place where the description disagrees with the code, one per line, with path:line evidence. -->

- None
