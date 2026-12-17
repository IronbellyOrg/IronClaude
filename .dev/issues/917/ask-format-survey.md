# Survey: how agents ask a person a question or for a decision

Written 2026-12-17 by a read-only Explore agent for the coordinator COORD-IronClaude (saved by the coordinator; the agent had no write tool). Source tree: the Coordinator checkout, `src/`, `docs/`, `tests/`. Requested by the owner for issue 917 (addendum 1, section 3) and issues 989 and 1298. Not checked: `plugins/` copies, no tests run.

## 1 Ask formats

- **The `DECISION NEEDED:` line (WC-20).** Defined in `src/superclaude/core/WORKER-CONTRACT.md:73`. Any worker session that needs a decision, approval or answer from the owner or the coordinator must end that message with one line that starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options. "Nothing else counts as an ask."
  - Where a Dispatch exists, the worker still uses `ask` and puts the same line first in the ask body (`:74`).
  - The ask id is built from the transcript and never typed by the worker: `ask1:<session>:rec:<record uuid>#<n>` or `ask1:<session>:tu:<tool use id>`. An optional `[ask_id=<alias>]` is stored only as an alias (`:75`).
  - Words inside a quote, a code fence or a tool result do not count (`:76`).
  - The same sentence is repeated in many skills, for example `src/superclaude/commands/coordinator.md:43`, `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md:8`, `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:89`, `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:171`.
  - The issue launch prompt uses a fixed wording: `DECISION NEEDED: approve the plan at <path>?` (`src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:37`).
- **Terminal asks (state S14).** `WORKER-CONTRACT.md:146-152`. A worker is in this state when its last turn ends in the marker line or it stops at an unanswered `AskUserQuestion`. The relay to the person starts with `[ASK-RELAY] <ask id>`, then the question word for word and every option in order, within 10 minutes (15 when degraded) (`:148`). The coordinator never answers one by assumption (`:149`); one relay per ask id (`:150`).
- **`AskUserQuestion`.** Used in `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md:3`, `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:133`, `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1875-1924`. Forbidden in `src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md:52,160` and `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:215,648`.
- **`orca orchestration ask`.** WC-3 (`WORKER-CONTRACT.md:55-66`): under `On a blocked gate: ask the coordinator`, at most once per Task; a timeout resumes the same message id. WC-17 (`:67`): plan approval is the reply to the worker's own ask, checked with `superclaude issue-pipeline check-approval`.
- **What counts as a person's confirmation (WC-3).** `WORKER-CONTRACT.md:60-65`: (a) the person's own chat message, (b) a dashboard answer row, (c) a coordinator relay quoting the person's words. `:62` lists what never counts (any file, silence).
- **Decision tables in issue templates.** `src/superclaude/core/ISSUE-STANDARD.md:13-17`: a `[HUMAN]` table of ID, Question, Options with reply codes (`D1-a`, ...), Agent's pick (authority label), Status (`OPEN` or `ANSWERED (<date>, <the owner's words>)`); one decision per chat message. `src/superclaude/core/ISSUE-FULL.md:42-48` index, decision cards as the first comment (`:315-359`) with a premise table and authority label (`:342-344`). Lite: `src/superclaude/core/ISSUE-HANDOFF.md:11-13`, `src/superclaude/core/ISSUE-BACKLOG.md:11-13`, same reply codes, two authority labels only.
- **Decision-request rules in the output style.** `src/superclaude/output-styles/pragmatic.md:113-119`: context, implications and risks first; never ask what the agent can answer; exactly one question with a recommendation; one at a time, never a batched table. It does not mention the `DECISION NEEDED:` marker.
- **Ruling line.** `/sc:implement` ledger: `T<id>: Ruling: <what> — <why> — <cost-if-wrong>`, pattern-checked (`src/superclaude/skills/sc-implement-protocol/refs/ledger.md:62-71`; channel examples `:193-211`).
- **Plan approval text.** `approved` or `approved ap-<issue>-plan-<12 hex> plan-sha256=<64 hex>` (`src/superclaude/cli/issue_pipeline/approval_line.py:1-21`); the bare word is refused for a worker's check (`:50-51`).
- **Owner-questions file, "Owner decisions" template, hold file, decision-ledger template:** not found under `src/superclaude/skills/*/templates` or `refs` (searched `owner-questions`, `owner decisions`, `decision-ledger`, `hold file`, `.dev/decide`). "Owner decisions" appears only as free-text headings in design docs (`docs/designs/issue-watcher.md:37`, `docs/designs/surgical-remediation.md:147`, `docs/reference/model-aliases.md:48`) and a planned `owner-decisions.md` in `docs/designs/orchestrator-mode.md:936`. `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md:3,6` is a placeholder ("verbs not built yet").

## 2 Detection

- **`src/superclaude/cli/sweep/asks.py`** finds three kinds in a transcript tail (`:4-10`):
  - **Marker:** an assistant text line starting with `MARKER = "DECISION NEEDED:"` (`:31`, `ln.startswith(MARKER)` at `:105`). Fenced lines skipped only when fences balance (`:32`, `:95-98`). Alias `\[ask_id=([^\]\s]+)\]` (`:33`). Settled by a later human user record (`:120`), except injected prefixes (`:35-42`) and bare nudges (`continue`, `go on`, `keep going`, `status`, `?`, `:44`).
  - **Selection:** an `AskUserQuestion` tool use with no `tool_result` (`:152-209`).
  - **Dispatch:** a Bash tool use matching `\borchestration\s+ask\b` (`:212`), question from `--question` (`:213`); a timeout-like result does not count as an answer (`:216-219`, marked UNVERIFIED `:214-215`). A repeated marker line in the same exchange is the same ask (`:344-365`).
- **Where the sweep reads:** only top-level `*.jsonl` in `~/.claude/projects/<key>/` (`src/superclaude/cli/sweep/probes.py:2357-2395`), last 4 MiB of each (`probes.py:121`); detection called at `probes.py:951`.
- **Classification and report:** rule `terminal_ask` = "waiting" (`src/superclaude/cli/sweep/classify.py:318-338,481`); report section "## Asks waiting for the owner" (`src/superclaude/cli/sweep/report.py:91,370`).
- **`src/superclaude/cli/asks/relay.py`:** runs `superclaude sweep run` (`:51-76`), keeps this project's asks (`:157-174`); `check` exits 0 when there is something to relay, coverage is unknown or the scan failed, 1 only when a complete scan found nothing (`:371-389`); `send` relays each ask once with `orchestration send --to run:<id> --type status --subject "Ask relay"` (`:320-348`). Body (`format_body`, `:304-317`): `[ASK-RELAY] <ask_id>`, `Kind: … Handle: … First seen: …`, blank line, the question, numbered options `N. label - desc`, and `(a copy of this ask may already have been sent)` when a duplicate is possible.
- **`src/superclaude/cli/asks/module.py`:** wraps `relay.check` as engine module `asks`: Orca automation trigger, every 300 s, 120 s timeout (`:37-63,98-110`).
- **Other detectors:** `src/superclaude/cli/coord_watch/observation.py:50,77` and `changes.py:275-288` read `terminal_ask` to send `[SWEEP-CHANGE]` wakes (`WORKER-CONTRACT.md:161`). Static test `tests/skills/test_turn_end_marker.py:25-41`: every pause phrase in skills and commands must have the marker or `AskUserQuestion` within 8 non-blank lines; core docs are left out on purpose (`:8-9,289`).

## 3 Recording

- **Ask ledger:** `$XDG_STATE_HOME/superclaude/asks.json` (default `~/.local/state/superclaude/asks.json`), override `--ledger` or `SUPERCLAUDE_ASK_LEDGER`, lock `asks.lock` (`src/superclaude/cli/asks/store.py:3-4,32-45`). Shape `{"version":1,"asks":{<ask_id>:row}}`; row fields `ask_id, kind, row_id, question, options, payload_hash, project_key, first_seen, last_seen, run_id, delivery, resolution`, plus `relaying_at, delivered_at, receipt, duplicate_possible, conflict, resolved_at` (`:142-155,221-244`). Delivery `open|relaying|delivered|uncertain`; resolution `pending|reply_observed|coverage_excluded|cancelled|closed_unanswered` (`:8-16`). **It never stores the answer itself** (`:115-118`).
- **Run ledger:** `run-ledger.json`, key `last_scan_at` (`src/superclaude/cli/sweep/ledger.py:370,384,464,478`).
- **Issue-pipeline approvals:** one JSON per row in an approvals folder (`src/superclaude/cli/issue_pipeline/cli.py:57`); `adoption-<issue>-<stage>.json`, `approval-<issue>-<stage>-<hash>.json` (`approval_record.py:126-134`); fields `kind, record_id, issue, stage, plan_hash, state, evidence[{channel,id,actor,time}], created_at, updated_at` (`:137-153`); channels `label|comment|reply`, states `recorded|instructed|acked|revoked` (`:43-45`).
- **Ruling lines:** plain text in the `/sc:implement` progress ledger (`ledger.md:62-71`).
- **Issue decision tables:** Status column edited by hand in GitHub; no code reads it.
- **Dashboard answer rows:** named in WC-3 (`WORKER-CONTRACT.md:60,63`) and `ledger.md:202`; no code found (`answer row|question_id|ans_` in `src/superclaude/cli`): not built.
- **`.dev/decide`:** not found.
- Unrelated: `worker-stop-guard.sh:324-343` writes a Stop-hook `decisions.jsonl` of hook allow/block decisions, not asks.

## 4 Labels

- **Authority:** Owner answer, Owner ruling, Owner direction count as decided; Agent-accepted default, Agent triage, Inference, Unverified never do (`ISSUE-FULL.md:55`, used `:64,344`; prose `ISSUE-STANDARD.md:13`). Lite templates: only "Owner answer or Agent-accepted default" (`ISSUE-HANDOFF.md:13`, `ISSUE-BACKLOG.md:13`).
- **Classes:** Open, Decided, Locked in, Moved (`ISSUE-FULL.md:55`).
- **Fact tags:** VERIFIED, INFERRED, UNVERIFIED (`ISSUE-STANDARD.md:25`, `ISSUE-FULL.md:98`); `pragmatic.md:111` uses UNVERIFIED only.
- **Confirmation channels:** chat, dashboard, relay (`WORKER-CONTRACT.md:60`). **Approval evidence channels:** label, comment, reply (`approval_record.py:43`).
- **Ask resolution states:** section 3.

## 5 Gaps

1. Questions written only into files (issue decision tables, card comments, plan files, Ruling requests) are invisible to the sweep: only transcripts are scanned (`probes.py:2365-2384`).
2. Subagent transcripts are not scanned (top-level `*.jsonl` only, `probes.py:2384`); a subagent's `SendMessage` question is not one of the three kinds.
3. The marker match is exact and start-of-line (`asks.py:105`): `**DECISION NEEDED:**`, lowercase, indented or `>`-quoted lines are missed (tests confirm indented and quoted: `tests/sweep/test_asks.py:108-111`).
4. Any human reply settles every earlier marker ask, even a reply to a different question (`asks.py:120`); the contract accepts this as "reply observed; never approved" (`WORKER-CONTRACT.md:151`).
5. Dispatch asks are found only through a Bash `orchestration ask` command line (`asks.py:302-308`); a `--question "$(...)"` captures the command text, not the question (`:213`).
6. Pending-result and injected-prefix lists are UNVERIFIED against a live capture (`asks.py:20,214-215`).
7. Coverage exclusions: idle sessions past 6 h with a cut tail close as `coverage_excluded` (`WORKER-CONTRACT.md:158`, `store.py:186-188`); other projects' asks are dropped (`relay.py:157-174`); a file over 4 MiB is read only up to its cap (`probes.py:1042,1075,2419`).
8. Format conflicts: `pragmatic.md:118` says never a batched table while the issue templates use tables (`ISSUE-STANDARD.md:15`); `pragmatic.md` never requires the marker; core docs and issue templates say "stop and ask the owner" with no marker (`ISSUE-STANDARD.md:66`, `ISSUE-FULL.md:116`) and the marker test skips core docs (`test_turn_end_marker.py:289`); agent files and output styles are not scanned (`:25`); Lite templates offer 2 authority labels, Standard and Full 7; two channel vocabularies (chat/dashboard/relay vs label/comment/reply); the Ruling line requires em dashes (`ledger.md:71`) while the plain-English rules forbid them.
9. Docstring and code disagree: `asks.py:6-7` says the marker is read from the last assistant record with text; the code checks every assistant record after the last human reply (`:115-121`).
10. Stale citation: `docs/testing/master-51f0c9a1/sysop/E09-sweep-asks-contract.md:217` cites `probes.py:2245-2291`; that code is now at `probes.py:2357-2395`.
11. Not built: dashboard answer rows; the plan-approval coordinator verbs (`plan-approval.md:3,6`).

## 6 Summary table

| Mechanism | file:line | What it standardizes | Machine-detectable |
|---|---|---|---|
| `DECISION NEEDED:` line (WC-20) | `src/superclaude/core/WORKER-CONTRACT.md:73-76` | marker line, ask id, what is not an ask | yes (`src/superclaude/cli/sweep/asks.py:31,88-149`) |
| Terminal ask S14, `[ASK-RELAY]` | `WORKER-CONTRACT.md:146-152,177` | relay format, 10 minute limit, one relay per ask | yes (`classify.py:318`) |
| `AskUserQuestion` | `asks.py:152-209` | interactive choice question | yes |
| `orca orchestration ask` (WC-3, WC-17) | `WORKER-CONTRACT.md:55-67`; `asks.py:212-326` | worker asks coordinator, plan approval | yes, Bash route only |
| Confirmation channels | `WORKER-CONTRACT.md:60-65` | what counts as the person's answer | no |
| Ask relay | `src/superclaude/cli/asks/relay.py:304-348,371-434` | relay body, check/send exit codes | yes |
| Ask ledger | `src/superclaude/cli/asks/store.py:1-19,142-155` | JSON record of asks, delivery, resolution (no answer text) | yes |
| Issue decision table | `src/superclaude/core/ISSUE-STANDARD.md:13-17` | `D1-a` reply codes, authority, status | no |
| Decision cards | `src/superclaude/core/ISSUE-FULL.md:42-64,315-359` | cards, labels, settled table | no |
| Lite decision row | `src/superclaude/core/ISSUE-HANDOFF.md:11-13`; `ISSUE-BACKLOG.md:11-13` | reply codes, 2 labels | no |
| Decision requests rule | `src/superclaude/output-styles/pragmatic.md:113-119` | one question with a recommendation, context first | no |
| Ruling line | `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:62-71` | recorded acceptance with provenance | yes (pattern) |
| Plan approval text | `src/superclaude/cli/issue_pipeline/approval_line.py:18-62` | `approved …plan-sha256=` | yes |
| Approval records | `src/superclaude/cli/issue_pipeline/approval_record.py:126-153` | JSON approval rows and evidence | yes |
| Marker test | `tests/skills/test_turn_end_marker.py:25-41` | skill and command pauses carry the marker | yes, tests only |
