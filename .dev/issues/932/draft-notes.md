# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- The cited model tiers document lists only tiers 2, 3 and 4 for Members, omitting 2b; the Coder issue 494 closing comment verifies the 2b rule. Source: `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:30`–33; `gh issue view 494 --repo IronbellyOrg/Coder --comments`.
- No agent-origin marker is recognized in the examined request-routing and header-forwarding code; whether Claude Code sends one remains unverified. Source: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:598`–617, 665–711.
- Proxy denial generates HTTP 400 with the `ccsession <tier>:` prefix. Source: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:827`–835.
- Settings, curation, named-model fallback and test component detail: `src/superclaude/skills/ccsession-tag/models.py:459`–471, 628–632; `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:218`–249, 440–457, 665–711, 827–835; `tests/unit/test_ccsession_tiers.py:3892`–3909. Named models outside allowed tiers may still be forwarded without tier fallback.
- Candidate duplicate issues #517, #737, #339, #917, #354, #462, #407 and #765: `scout.md` possible duplicates; #311 and #489 are additional related candidates from that same scout.
- High priority because other work is blocked: supplied #916 dependency and `~/.claude/skills/sc-issue-protocol/refs/create.md:75`–82.
- Base branch, workflow sequence, regression gates and reviewer commands: task instructions, `~/.claude/skills/sc-issue-protocol/refs/create.md:61`–69, project `CLAUDE.md` required commands and PR workflow.
- Proposed acceptance checks and ordered work steps derive from the description and the proxy and test sources above; Tier 1 policy remains for the owner to decide.
- Codegraph readiness and unavailable MCP tools: guarded `codegraph status`, `codegraph --version`, `date -u`, and session tool list. Quick pass used Grep and Read.
- Assumption: a trustworthy way to implement the distinction or an explicitly approved alternative can be established; do not treat an untrusted marker as authorization without review. Source: request and header handling above; open question 1.
- Assumption: existing shim fixtures can exercise the approved request-origin design. Source: `tests/unit/test_ccsession_tiers.py:3892`–3909; design remains undecided.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three is recorded under New material instead. -->

- None
