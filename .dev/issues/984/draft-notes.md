# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- Current reserved or uncertain starts refuse another start; concurrent access uses a lock and rows are durably written (`src/superclaude/cli/issue_pipeline/approval_record.py:14-18,235-253`).
- The claim-status reader evaluates live claim evidence, while stage-status reads the adoption row using `adopt_show` (`git show origin/integration:src/superclaude/cli/issue_pipeline/claim_status.py`; `git show origin/integration:src/superclaude/cli/issue_pipeline/cli.py`).
- `approval_line.py`, `release.py`, the pipeline CLI, stage-status and their tests are additional integration surfaces to assess (`git show origin/integration:src/superclaude/cli/issue_pipeline/cli.py`; `git ls-tree -r --name-only origin/integration tests/issue_pipeline`).
- The regression gate, reviewer checks and ordered `/sc:design`, `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3` workflow are implementation planning additions (requested worker brief; `~/.claude/skills/sc-issue-protocol/refs/create.md:61-80`).
- Medium priority follows the planned-feature trigger (`~/.claude/skills/sc-issue-protocol/refs/create.md:73-82`).
- Codegraph was fresh with CLI-only access; MCP graph lookups and Auggie were unavailable, so the pass used Grep, Glob and Read (`codegraph status`, `codegraph --version`, session tool list).
- Assumption: the design step determines the attempt identifier, settlement proof and authorization method; no particular mechanism is selected here.
- Assumption: existing pipeline test modules are extended unless the design establishes a more suitable home.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None
