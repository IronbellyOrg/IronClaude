# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- Current profile IDs are `Qwen3.8-max` and `glm-5.3`; picker entries and display names also reference them (`src/superclaude/skills/ccsession-tag/ccsession-models.json:53-67,141-153,168-177`). The requested spelling `qwen4-max` differs from the existing Qwen ID; its exact gateway spelling is unverified.
- Tier documentation and Coder workspace coordination are in `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:11-14,43-45,189-193`; historical worker pin explanation is in `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:17`.
- Review defaults include both current IDs in tier lists, display names and classes (`src/superclaude/cli/review/data/review-tiers.default.json:7-9,20-27`).
- The capability matrix names a separate Qwen example, not the active profile (`src/superclaude/cli/eval/suites/model_capability_matrix.yaml:28-33`); preserve historical references and unrelated Qwen models.
- Tier test fixtures contain both current IDs (`tests/unit/test_ccsession_tiers.py:60-85`).
- Case-insensitive Grep of `src/`, `docs/` and `tests/` found no `glm-5.4` or `qwen4-max`, including common separator variants; gateway availability and IDs remain unverified.
- Scout duplicate search found no results (`scout.md:37-39`).
- Priority Medium follows the planned feature trigger (`~/.claude/skills/sc-issue-protocol/refs/create.md:73-82`).
- Base branch was drafted as master; the orchestrator corrected it to integration after reading the project `CLAUDE.md` Git workflow (lines 67 and 73). Workflow sequence is drawn from the same instructions; regression commands from `Makefile:12-15,47-50,108-110` and project instructions.
- Verify model availability, IDs and window metadata, keep current model mappings consistent and test them; this plan follows `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:177-178,189-193` and the configuration and tests above.
- Codegraph CLI status was fresh at 2026-11-27T19:53:47Z; MCP lookup tools and Auggie were unavailable, so the pass used Grep and Read.
- Assumption: the active Qwen model to replace is `Qwen3.8-max`; preserve tier ordering unless the verified configuration requires otherwise.
- Assumption: the replacement models occupy the existing models' tier positions, subject to verified gateway support.
- Assumption: existing tier tests are the appropriate starting point; identify additional affected tests during implementation.
- Assumption: gateway verification is available to the implementer; if unavailable, report it as unverified.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None
