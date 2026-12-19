# Summary: #942 [BUG] Coordinators treat Claude Code's autocomplete suggestion as unsent user text and do not prompt workers

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/942
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`)
- Effort estimate: 8 hours
- spec-route: design — Medium work with explicit acceptance criteria: distinguish an unaccepted suggestion only when reliable evidence permits it, preserve real drafts and protected sessions, and keep the veto when uncertain.

## What the issue asks for

A coordinator reportedly held back a worker message because it mistook the grey suggestion “close it by hand” for text a person had actually typed. The requested fix is to distinguish an unaccepted suggestion from a real draft without overwriting a draft, interrupting a busy session or answering a person prompt; if the distinction cannot be established safely, send nothing. First inspect what the terminal read actually exposes, then clarify the shared guidance and change a detector only if investigation identifies one that needs changing. Add written-rule regression checks and, for any changed detector, behaviour tests, followed by an isolated terminal check of suggestions, drafts, busy sessions, person prompts and uncertain evidence.

The accuracy verdict is out_of_date: the reported problem is not shown to be fixed, but the issue's line references are stale and PR #944 adds two more idle-prompt-gated continuation paths. The 8-hour estimate assumes a bounded fix within coordinator prompt-observation guidance and its tests: 3 hours for evidence gathering, 1 hour for the shared clarification, 2 hours for regression coverage and 2 hours for verification; it is an estimate, not measured effort. If the terminal read cannot expose a reliable distinction, preserve the veto and record that limit rather than introducing a guessed detector; an external terminal implementation change is not included in this estimate.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md` | Canonical shared coordinator rules. On the checked integration reference, S3 is at line 124, S11 at 132, A3 at 139 and the input veto at 141; the issue's old citations are not current. |
| `src/superclaude/core/WORKER-CONTRACT.md` — issue-pipeline continuation guidance | PR #944 adds the wake-order probe and continuation paths at lines 321 and 323-324. A shared suggestion/draft definition must apply to these consumers without changing their approval gates or send limits. |
| `src/superclaude/core/WORKER-CONTRACT.md` — API-error continuation | Lines 171-179 retain additional ended-turn/retry-completion and protected-session requirements. Recognizing a suggestion alone must not be treated as permission to type. |
| `tests/skills/test_worker_contract.py` | Existing positive and removed-rule checks pin the written contract; current continuation tests also pin an idle, empty prompt. These checks can protect wording but cannot prove terminal styling or runtime recovery. |
| Orca terminal observation and the worker input box | Must establish what an unaccepted suggestion, a real draft and a draft with a suggestion look like in the available read representation. A reliable signal and a particular detector implementation are Not known yet. |
| `src/superclaude/hooks/scripts/launch-level-guard.sh` and its plugin mirror | PR #944 adds coordinator-only `advance` classification, not suggestion detection. No guard change is established as necessary for this fix. |
| `src/superclaude/cli/sweep/{classify,models,probes}.py` | PR #945 improves contract-path resolution. Adjacent observation machinery, not an established input detector; keep the sweep read-only. |
| `src/superclaude/cli/issue_watch/{audit,cycle,github,predicates}.py` | PR #946 changes Status-mover authorization and claim-marker timing. Those changes do not fix the reported suggestion confusion and need not be expanded into this fix. |
| Installed worker contract and project development copies | Future implementation must use the canonical source and the normal sync/install process; changing only a local installed copy would not deliver the fix. |

## Analysis

- [Worker prompt identification analysis](analysis/analyze-WORKER-CONTRACT.md) — standard codebase pass against `origin/integration` at `aa48fb18e9a3709be069cb336db831a8b6d38ad9`, with findings, affected consumers, bounded recommendations and a verification plan.
- Tool limits: Codegraph CLI readiness succeeded for the older Coordinator checkout, but MCP lookups and Auggie were unavailable. Integration evidence came from file reads and read-only Git reference inspection, not from that checkout's graph. No live terminal test or test-suite run was performed in this accuracy pass; original environment, reproduction conditions and frequency remain Not known yet.
