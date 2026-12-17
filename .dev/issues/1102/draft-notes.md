# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- `--monitor 3` is a separate autonomy level, not the repair-round budget; preserve its choices: `src/superclaude/pr_submit/fsm.py:31-33,85-88`.
- Counter gate and fallback clamp: `src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md:17-24` and `src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md:43-46`.
- Affected command, protocol, Python, documentation and test paths are enumerated in Components Affected, based on the quick Grep and Read pass.
- Possible related search match #1047 is not a confirmed duplicate: `scout.md:46`.
- Priority Medium follows the planned-feature rule; explicit `--max-rounds 4` is accepted under the existing cap: `src/superclaude/pr_submit/fsm.py:32-33,136-137`.
- Repo, base branch, ordered direct implementation and explicit submission, sync and regression gates were supplied in the worker brief.
- Parser, loop and boundary test cases are proposed from `tests/pr_submit/test_skill_parse.py:27-41`, `tests/pr_submit/test_loop_guard.py:46-53,89-107`, and `tests/pr_submit/test_edge_cases.py:227-232`.
- Live-test procedure uses a disposable PR, staged independent findings, default arguments, review counter, four commits and cleanup; it is proposed from the requested real-world test and `src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md:17-24`.
- Historical release test is assessed rather than automatically rewritten: `docs/testing/v5.0.0/user/D07-pr-submit.md:36-44,221-226`.
- Codegraph and Auggie MCP tools were unavailable; quick analysis used Grep and Read.
- Assumption: setting the requested limit to 4 intentionally replaces the existing hard cap of 5, while explicit budgets below 4 remain valid.
- Assumption: an available reviewer can be arranged to deliver distinct attributable findings sequentially; otherwise the live test is blocked.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- user-stated fact contradicted by verified code: "Increase pr-submit's default Review Repair rounds from 3 to 4"; `src/superclaude/pr_submit/fsm.py:31-33` sets the rounds default to 2, while 3 is the separate monitor autonomy default.
- user-stated fact contradicted by verified code: "increase the limit and default value to 4"; `src/superclaude/pr_submit/fsm.py:32-33` sets the rounds hard cap to 5, so setting that limit to 4 would decrease it, not increase it.
