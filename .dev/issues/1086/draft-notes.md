# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- OS and audit worktree commit from the session context and `audit-source.md:3`.
- Strict-distinct distinction: the non-strict command returns two Haiku seats; the strict command skips the third. Both were run in the issue 1007 worktree.
- Gateway resolution returned null launch values; confirmed by the gateway resolve command. The panel-engine step requires Claude aliases and treats null launch as fallback, verified in the issue 1007 worktree `src/superclaude/skills/sc-reflect-protocol/SKILL.md:362-366`.
- The existing golden fixture already includes gateway keys, verified in `tests/review/fixtures/panel-golden-default-live7.json:4`.
- The G-Q1 runner and preflight explicitly select Anthropic-only, verified in the issue 1007 worktree `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-all.sh:39,61`.
- Panel description names and documentation example order were checked in `src/superclaude/cli/review/data/review-panel.reflect-pre.json:5`, the neighboring panel files, and `docs/reference/review-panel-live7.md:58-65`.
- Related issue descriptions and PR link are from `scout.md:35-56`; the full-suite regression check follows `refs/create.md:69`.
- Quick analysis used Grep and Read because codegraph lookup and Auggie tools were unavailable; guarded CLI status found a fresh index at the recorded time.
- Assumption: the issue 1007 panel-engine changes are present on the implementation base; otherwise coordinate their integration before changing that step.
- Assumption: live launch verification requires an available gateway and is recorded separately from deterministic tests.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag (Wave 2, line "The issue is filed with the user's flag"); it stays the pushback comment of Wave 5 step 7. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None
