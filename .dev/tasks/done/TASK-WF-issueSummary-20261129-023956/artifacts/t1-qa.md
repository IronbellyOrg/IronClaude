start=4ef265d446948819b615cca81c23656ff62526d5 tree=9c1aea06ef7f045cc0f81c81f9d0be45c034fcfe
# Task 1 spec-compliance QA

## AC marks

Package-relative paths below resolve under `/home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956/`.

- **T1.AC1: met.** `artifacts/t1-probe.md:18-19` and `artifacts/t1-agent-schema.json:4-6` separate schema exclusion, documentation, attempted launches and served identity. `artifacts/t1-run-records.json:3-35` records `invalid_request_sent: false` and null served identity. Finding F1.1 and F1.2 are non-blocking notes, with chk=n,n,n,n.
- **T1.AC2: met.** `artifacts/t1-probe.md:32` selects authored frontmatter plus `Agent(subagent_type)` with no override. It adds no dispatcher, headless run or remap, and alias calls are unchanged.
- **T1.AC3: met, as an evidence-backed inability.** `artifacts/t1-probe.md:25,27` and `artifacts/t1-run-records.json:57-69` record that both scratch types were undiscoverable, no call was sent, and nothing was scored. Requested, resolved and served IDs are separate null fields. Finding F1.3 is a non-blocking note, with chk=n,n,n,n.
- **T1.AC4: met.** Active scratch paths are at `artifacts/t1-probe.md:35` and `artifacts/t1-run-records.json:11,24,76`, and the content is on disk under `/home/coder/workspaces/worktrees/IronClaude/issue-915/.claude/agents/`. The discovery and served-metadata limits are at `artifacts/t1-probe.md:33-34`. The production agents and proxy code are unchanged.

There is no remaining required output. The earlier-finding status list is empty, because none were supplied.

## Reviewer findings

Reviewer reported no blocking defect and returned no verdict. It independently reran tiers/membership/override checks, fetched live docs, inspected the session transcript and actual scratch files, and confirmed installed pins and source citations. It did not read retry folders or troubleshoot reports. Transport truncated its AC marks; remaining AC citations were requested without rerunning review.

F1.1 ac=T1.AC1 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956/artifacts/t1-official-docs.txt:20 anchor="https://code.claude.com/docs/en/sub-agents, 'Picking up new or edited agent files': Claude Code watches `.claude/agents/` ... no restart needed ... 'If Claude can't find the new subagent, restart Claude Code'" chk=n,n,n,n family=docs-completeness fix=add the hot-reload and restart-remedy passages to t1-official-docs.txt and the "Current limitation" paragraph at t1-probe.md:33, and note that `.claude/agents/` was created after session start (the folder's mtime is 02:54): the documented hot-reload does not contradict the "not found" results, which stay a limitation. covers="documentation": The doc file and probe say the retrieved passages did not settle reload behavior. That is true of the Context7 excerpt, but the live page documents it. The "not found" outcome and the inability reasoning stay valid. Medium follow-up, not blocking.

F1.2 ac=T1.AC1 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956/artifacts/t1-official-docs.txt:18 anchor="resolvedModel and modelsUsed" chk=n,n,n,n family=docs-completeness fix=cite only `resolvedModel` (confirmed on the hooks page, in the PostToolUse Agent `tool_response`), or confirm `modelsUsed` against the live page: `resolvedModel` is confirmed, but `modelsUsed` did not turn up in my searches. Note-level wording.

F1.3 ac=T1.AC3 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956/artifacts/t1-probe.md:24 anchor="whose native name is gateway-listed" chk=n,n,n,n family=m3-candidate-selection fix=if the follow-up run happens, record whether a gateway listing exists for the chosen smoke ID (e.g. the existing note at `.dev/analysis/20261117-issue-review/drafts/523.md:6` on `muse-ember-1.0`, listed per Coder#503 but absent on one 2026-11-13 note). Row 7 discloses that local tier membership is not gateway listing, and row 8 rests the inability on discovery failure. That holds for any ID, so this is not blocking. Medium follow-up.

Parent classification: F1.1 minor (real documentation-completeness gap, all answers no); F1.2 note (wording/confirmation suggestion, all no); F1.3 note (future-run suggestion, all no; quoted phrase is a task instruction, not a contrary assertion in the delivered row). No fix pass or user ruling is triggered. Exact output flags and parent origin fields are recorded with the final AC marks below.

## Parent derivation

All four AC marks are met and cite actual task deliverables. Three findings each have chk=n,n,n,n, so none is blocking. F1.1 is minor, F1.2 and F1.3 are notes under the protocol's real-defect versus wording/future-suggestion distinction. Both flagged delivery paths are absent from start tree4ef265d446948819b615cca81c23656ff62526d5 (git ls-tree returned no entries), and first appear in pinned review tree9c1aea06ef7f045cc0f81c81f9d0be45c034fcfe: first=A1, origin=new. No yes-anchor read-back is required because every answer is no. All findings are retained in retries/T1/notes.md, with no repair or user ruling.

Closed verdict order: citations present; diff contains four new evidence deliveries; no confirmed unmet AC, misunderstanding or extra scope; every AC has a path:line. Parent verdict: compliant.

Extras: metadata sanity assertions passed; focused issue-worker guards79 passed in2.28s (./artifacts/t1-guards.log:7-12). These checks confirm record consistency and unchanged pins, not live named-model delivery. No changed Python product code to lint or typecheck in this task. t1-qa.md is parent-persisted reviewer output, not evidence supplied to that reviewer. Saved prompt is template-exact outside the seven slots; it was sent verbatim, with the required start-sha header. The transport remainder was obtained without another review.
