# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- Current command delegates to the skill and mandates activation: `src/superclaude/commands/troubleshoot.md:64` and `:83`.
- Existing waves place grounding before hypotheses, and Wave 1.6 classifies producer expressions: `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:124`, `:187`, `:228`, `:286`.
- Tier 1 fix sketch and one-cause-and-fix card: `src/superclaude/skills/sc-troubleshoot-protocol/refs/triage-checklist.md:60` and `refs/hypothesis-card-template.md:3`.
- Proposed-fix section and Tier 1 omission of alternatives: `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:99` and `:115`.
- Analyst returns one fix per hypothesis; calibrator scores rather than proposes fixes: `src/superclaude/agents/troubleshoot-analyst.md:37` and `src/superclaude/agents/confidence-calibrator.md:59`, `:145`.
- Quick pass used Glob/Grep/Read; Auggie and codegraph MCP lookups were unavailable; codegraph CLI status was fresh at the recorded time; pilot and external docs were not reverified. Source: quick pass and guarded `codegraph status`.
- Quick depth selects Simple separately from the description's medium complexity guess: `flags.md:11` and `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:36`.
- Related search hits #601, #973, #578, #610, #612, #609 and #611 are possible relationships, not confirmed duplicates: `scout.md:39-61`.
- Severity and blast radius assess the reported effect on troubleshoot users and model-driven workflows: description evidence and `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:73-82`.
- Ordered `/sc:brainstorm`, `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3` workflow, target repo and base branch, and regression gates were specified by the drafting assignment; file targets follow the cited quick pass.
- Inconclusive-diagnosis safeguard in the implementation and test plan: `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:99`.
- Assumption: the pilot's manual investigation is an available workaround and this defect does not itself establish a fully failing command or blocked gate.
- Assumption: command and agent changes are conditional on the chosen design, not predetermined.
- Assumption: the replay fixture location and mechanism will be chosen during planning.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None
