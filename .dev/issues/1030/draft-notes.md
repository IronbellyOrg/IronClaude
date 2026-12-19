# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- The #1029 branch name and pre-merge line-number qualification come from the worker brief.
- The normal wave stops unless the pull request is merged, and audit only reports: `src/superclaude/skills/sc-closeout-protocol/SKILL.md:62`, `:67` on the #1029 branch.
- `load_pr` is currently shared by issue and audit, while entry has no pull-request argument and task does not call it on its entry path: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:759`, `:801`, `:875`, `:1084`, `:1158` on that branch. The implementation needs to address coverage beyond current helper callers.
- Preserve `--match differs` precedence: `src/superclaude/skills/sc-closeout-protocol/refs/settle.md:36` and `SKILL.md:63` on that branch.
- Reason tokens and result sentences use the existing contracts: `src/superclaude/skills/sc-closeout-protocol/refs/settle.md:32`, `:40`; `refs/result.md:29` on that branch.
- Reproduction conditions and existing audit test location: `src/superclaude/skills/sc-closeout-protocol/SKILL.md:67` and `tests/skills/test_closeout_protocol.py:3915` on that branch.
- Severity medium and priority Medium: degraded behavior has the normal wave 1 check as a workaround; priority rule `~/.claude/skills/sc-issue-protocol/refs/create.md:79`.
- Possible search matches #771 and #718: `scout.md:37`.
- Repository, base branch and ordered workflow commands were supplied in the worker brief.
- Codegraph and Auggie tools were unavailable; Grep and Read were used.
- Assumption: `make test`, `make lint`, and `make verify-sync` are the appropriate full regression gate after `make sync-dev` (project CLAUDE.md, Required Commands and Essential Commands).
- Assumption: `uv run pytest tests/skills/test_closeout_protocol.py -v` is an appropriate focused reviewer check for the existing test file.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None
