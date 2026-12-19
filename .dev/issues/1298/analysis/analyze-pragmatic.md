# /sc:analyze report: issue 1298 (plain-language section and ask format)

- Target: `src/superclaude/output-styles/pragmatic.md` and the systems around it (the helper style, the ask contract, the sweep ask detector, the issue templates, the hooks)
- Depth: deep. Focus: architecture and quality (no security finding in scope).
- Date: 2026-12-17. Checked against `origin/integration` at aa218cd15; file reads in the Coordinator checkout.
- Codegraph: index_state=unavailable (no codegraph tools offered to this worker); degraded: graph:disabled. Every step used Glob, Grep and Read. Caller and impact rows below come from Grep, not from the graph.
- Read-only: no source file was changed and no test was run.

## 1. Where the rules live today

| Area | What exists | Evidence |
|---|---|---|
| Chat rules for plain English | A section "Plain English and writing conventions (applies to EVERY message)" | `src/superclaude/output-styles/pragmatic.md:62` |
| Self-sufficient messages | "Every message must be self-sufficient ..." | `pragmatic.md:80` |
| Decision requests | Heading `#### Decision requests` at `:113`; rules at `:115` (coming in blind, context and risks first), `:116` (never ask what can be self-answered), `:118` (one decision at a time, self-sufficient options) | `pragmatic.md:113-119` |
| Helper agents | `pragmatic-helper.md`, generated from `pragmatic.md` by `src/superclaude/cli/pragmatic_helper.py`; keeps the plain-English section (`:16`), drops Decision requests (0 matches for "coming in blind") | PR #1313, commit d23d1e14f |
| Issue templates | `[HUMAN]` section in `ISSUE-STANDARD.md` (1 mark) and `ISSUE-FULL.md` (7 marks); none in `ISSUE-HANDOFF.md` or `ISSUE-BACKLOG.md`; TL;DR rule at `ISSUE-STANDARD.md:5` | Grep of `src/superclaude/core/ISSUE-*.md` |
| Ask marker | `DECISION NEEDED:` line, contract WC-20 and S14 in `src/superclaude/core/WORKER-CONTRACT.md` (S14 at `:146`); repeated as a sentence in about 20 skill and command files | Grep |
| Ask detection | `src/superclaude/cli/sweep/asks.py`: marker, selection, dispatch; `MARKER` at `:31` | `asks.py:4-31` |
| Static check on skills | `tests/skills/test_turn_end_marker.py` forces a marker or `AskUserQuestion` within 8 non-blank lines of a pause phrase in skills and commands; core docs are left out | file docstring |
| Hooks | `src/superclaude/hooks/hooks.json` registers SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, SubagentStop, Stop. The only Stop hook, `worker-stop-guard.sh`, "reads no transcript" | `hooks.json`, `worker-stop-guard.sh` header |

## 2. Findings

Severity scale: High (the work as written cannot meet its goal), Medium (a rule or check that gives false comfort or leaves a gap), Low (cleanup).

### F-1 (High): the issue now has two jobs and one allowed-files list

The body asks for a plain-language section in owner-facing documents (decisions D1, D2). Comment 3 (2026-12-17) adds an ask template with categories and thresholds, a hook, 100 percent sweep capture including questions written into files, and fields for the Decide pipeline (issue 917) and the ledger (issue 989). The body's allowed files cover only the style and the issue templates, with a 400-line cap. The new scope reaches `WORKER-CONTRACT.md`, `cli/sweep/asks.py`, `hooks/`, `cli/pragmatic_helper.py` and every skill that repeats the `DECISION NEEDED:` sentence. This is more than one subsystem, so it is Complex by the rubric, and it needs a design before a plan.

### F-2 (High): a rule in `pragmatic.md` will not reach helper agents as written

Decision D2-a puts the rule in `pragmatic.md`. The helper style is generated from that file and today leaves out the Decision requests section. The body's caveat ("only works once 1273 is fixed") is out of date: 1273 is closed, but the fix gave helpers a smaller style that still lacks this part. If the rule goes under Decision requests, `pragmatic_helper.py` must be told to keep it, or the rule must go under the section the helper keeps.

### F-3 (Medium): the first "Done when" check cannot fail

`grep -n "plain-language" src/superclaude/output-styles/pragmatic.md` already matches `pragmatic.md:123` ("plain-language DONE / NEXT summary"). The second check, `-k plain_language`, names a test that does not exist yet. A plan should replace the first with a check on the new rule's own wording.

### F-4 (Medium): ask detection stops at the transcript

`asks.py` reads assistant text and tool uses from a transcript tail. An ask written only into a file (an owner-questions file, a plan decision section, a hold file) is not seen, which is the gap comment 3 names. The static test `test_turn_end_marker.py` also skips `src/superclaude/core/`, so the contract docs and issue templates are not covered by it. Making every ask machine-detectable means either a marker that also appears in files (and a file scan in the sweep) or a rule that a file-borne ask is always announced by a chat message that carries the marker. That choice is a design decision for the owner.

### F-5 (Medium): there is no hook that sees message content

The Stop hook that exists logs worker stops and reads no transcript. A content check needs a hook that reads the last assistant message (the Stop hook input carries a transcript path, which this worker did not verify against current Claude Code documentation). Whether a hook can block a message or only add feedback, and whether it runs in helper and subagent sessions, is not known yet and needs a context7 or live check before any plan relies on it.

### F-6 (Medium): three formats already exist; comment 3 asks to reuse them

Existing ask shapes: the one-line `DECISION NEEDED:` marker, the `[HUMAN]` decision table with reply codes (`D1-a`), and the decision-request prose rules in the style. They disagree on what an ask carries (the marker has only a question and options; the table has an authority label and a status; the style asks for context, implications and risks). The new template must be a superset that all three can be generated from or mapped to, or a fourth format appears.

### F-7 (Low): the marker sentence is copied into about 20 files

Each skill carries its own copy of "end that message with one line that starts exactly `DECISION NEEDED:`". Adding categories or required fields means editing all of them, or changing the sentence to point to one shared definition. This conflicts with the repo rule that content has one governing source.

### F-8 (Low): facts in the body have gone stale

Issues 1273 and 1081 are CLOSED, not open. The body's fact F6 and its related-issues line need an update before a plan quotes them.

## 3. Blast radius (from Grep, not the graph)

- `src/superclaude/output-styles/pragmatic.md`: read by every main session; PRs #1313 and #1378 and commits c8007b17e, 4838ec1a0 already edit it, so keep the diff small and re-read before editing.
- `src/superclaude/cli/pragmatic_helper.py`: any new section must be kept or dropped on purpose; its tests were not located in this pass.
- `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py`: changing the marker or its shape changes the ask id and relay behaviour (`WORKER-CONTRACT.md:146-150`; tests `tests/sweep/test_asks.py`, `test_relay_contract.py`, `test_terminal_ask.py`, `tests/skills/test_worker_contract.py`).
- `src/superclaude/hooks/hooks.json`: a new hook needs install and sync (`superclaude install`, `make sync-dev`) and a guard against over-blocking.
- Related open work: issue 917 (Decide, consumer of the ask format) and issue 989 (ledger that stores asks). The request contract named in comment 3 (`decide-request/1`) was not readable from this checkout.

## 4. Recommendations

1. Treat this as a Complex feature and go through `/sc:brainstorm` then `/sc:design`, not straight to a plan. The owner has two open decisions (D1, D2) and comment 3 adds more (hook placement, file-borne asks, categories).
2. Settle D1 and D2 in chat first, then add three more questions to the design: how a file-borne ask is made detectable, which hook event carries the check and what it does on failure (block or warn), and whether the ask template replaces or wraps the `[HUMAN]` table.
3. In the design, name `pragmatic_helper.py` as a touched file and say which section carries the rule so helpers receive it.
4. Replace the vacuous `grep` check with a check on the rule's own new wording, and write the test the body promises.
5. Use the 2026-12-11 fan-out over past session logs (50 sessions over 1 MB) as the coverage proof for ask detection; the design must say how it is run read-only and what counts as a miss.

## 5. Not checked

- No tests, lint or sync check was run.
- Other worktrees (issue 1081 hold file, issue 917 `spec/contract.md`) were not opened.
- `plugins/superclaude/` mirror copies were not compared.
- Current Claude Code hook behaviour (what a Stop hook can read or block) was not verified.
