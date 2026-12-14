# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

- Existing liveness, prompt-input and restart safeguards and issue-pipeline rules are relevant: `src/superclaude/core/WORKER-CONTRACT.md:96`, `:138`, `:147`, `:292`.
- Worker-list collection and liveness fields are read-only evidence sources: `src/superclaude/cli/observe/adapter.py:3`, `src/superclaude/cli/observe/parse.py:84`.
- Pipeline adoption uses worker-list to settle uncertain starts: `src/superclaude/cli/issue_pipeline/approval_record.py:10`.
- API-error screen or transcript presentation was not verified in this quick static pass; verify it before choosing detection evidence. Source: `/sc:analyze` quick pass, Grep and Read.
- Codegraph readiness and degraded access, plus unavailable Auggie and the fallback tools used, are recorded in the body. Source: graph readiness check and available tool list.
- Related #793, #431 and #392 concern recovery playbook, liveness checks and server-error failover respectively. Source: `gh issue view` for each issue in IronbellyOrg/IronClaude.
- Priority Medium is assigned for a planned feature. Source: `~/.claude/skills/sc-issue-protocol/refs/create.md:73`.
- Repo, base branch and ordered workflow commands come from the drafting brief.
- Assumption: cap retries per incident and report exhaustion instead of looping; existing liveness ladder caps actions. Source: `src/superclaude/core/WORKER-CONTRACT.md:147`.
- Assumption: do not type into busy, unknown-state or person-prompt sessions; retain restart and approval safeguards. Source: `src/superclaude/core/WORKER-CONTRACT.md:130`, `:138`, `:155`, `:301`.
- Assumption: a reliable API-error signal can be found; otherwise escalate instead of guessing. Source: quick static pass did not verify screen presentation.
- Assumption: extend the existing coordinator rather than turning the read-only observer into a messaging service. Source: `src/superclaude/cli/observe/adapter.py:3`.
- Assumption: focused coordinator tests should sit alongside the implementation once located, with simulated recovery, retry exhaustion and unsafe-state cases. Source: `src/superclaude/core/WORKER-CONTRACT.md:96`.
- Assumption: controlled fixtures can represent the verified screen or transcript signal. Source: quick static pass did not inspect a live worker screen.
- Full regression commands come from the project development workflow: `CLAUDE.md` Required Commands.

## Contradictions

- None
