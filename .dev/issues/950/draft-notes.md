# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. -->

- Existing WC-14 exceptions, ask behavior, settled state and coordinator supervision: `src/superclaude/core/WORKER-CONTRACT.md:64-72`, `:115-135`.
- Risk mitigations propose verified worker identity, fail-open on uncertainty, bounded interventions, no hook heartbeats, independent recovery, log-only rollout and kill switch; these are design proposals grounded in `src/superclaude/core/WORKER-CONTRACT.md:46`, `:67-72`, `:117-166`.
- Reentrant Stop guard is a proposed mitigation; current direct documentation was unavailable, with local prior research at `.dev/brainstorms/20261113-163248-panel-collaboration/variants/variant-5-sonnet-performance.md:325` and `.dev/tasks/to-do/TASK-RESEARCH-review-panel-run2-20261114-075454/research/web-02-claude-code-hooks-headless.md:107-112`.
- Existing launch guard, user Stop registration and additive installer: `src/superclaude/hooks/hooks.json:64-69`, `:115-123`; `src/superclaude/hooks/scripts/launch-level-guard.sh:4-7`, `:114-117`; `src/superclaude/cli/install_hooks.py:4-15`; `~/.claude/settings.json:99-105`.
- Acceptance criteria, affected components, related issues, ordered implementation and test plans derive from the codebase pass and `scout.md:41-54`; #770 title was read with `gh issue view 770 --repo IronbellyOrg/IronClaude --json title`.
- Priority Medium is the planned-feature trigger in `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:73-82`.
- Coordinator idle sweep is an alternative complement, not a replacement: `src/superclaude/core/WORKER-CONTRACT.md:117-128`.
- Assumption: a trustworthy dispatch-to-session binding and lifecycle state source can be found; otherwise enforcement remains off and the gap is reported.
- Assumption: a disposable supervised worker and coordinator are available for a live check; otherwise the live check is recorded as not run.
- Quick analysis used a fresh codegraph status but no listed graph lookup tools, Auggie or Context7; no live test was run.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category, the user's own words or flag, and conflicting evidence. -->

None
