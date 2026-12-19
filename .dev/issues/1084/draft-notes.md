# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- Maintainer user story and purpose inferred from the manual procedure's audience and isolation rules. Source: `docs/developer-guide/orca-run-use-test.md:3-5,15-20`.
- The result document is a reference-only component read by the tests. Source: `tests/skills/test_run_use_procedure.py:15-18,208-209`.
- Medium priority follows the planned-feature trigger. Source: `~/.claude/skills/sc-issue-protocol/refs/create.md:73-82`.
- Repository, base branch, ordered submission approach, and the full regression gate were supplied by the worker assignment and issue protocol. Source: worker assignment; `~/.claude/skills/sc-issue-protocol/refs/create.md:61-69`.
- Assumption: `make test`, `make lint`, and `make verify-sync` are the applicable full regression gate for this change. Source: `Makefile:13,48,166`.
- Cover both PASS and FAIL verdict behavior, and inspect mutation input and expected assertion independently. Source: committed baseline `git show HEAD:tests/skills/test_run_use_procedure.py`, `_check_result` and parametrized mutation tests.
- Codegraph status was fresh but MCP lookup tools and Auggie were unavailable, so the pass used Read and the committed baseline. Source: guarded `codegraph status` and session tool list.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None
