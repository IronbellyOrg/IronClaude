# Context preamble: everything a blind agent needs to understand this situation (2026-11-27)

Read this whole file before you do anything. It is written for an agent that has seen none of the conversation.

## 1. Who, where, rules

- **The owner** is the person you work for (GitHub login `ironbelly`). They run many Claude sessions at once and decide scope and priorities. A second team member, `clayphi`, reviews the dashboard.
- **Repository:** `IronbellyOrg/IronClaude`, a public fork of SuperClaude. The fork's default branch is `integration`; `master` is production. CLAUDE.md says pull requests target `master` via `/sc:pr-submit --monitor 3`, while recent merged PRs (for example 907) used `integration`; do not open a PR in this task, so this does not affect you.
- **Never interact with the upstream** `SuperClaude-Org/SuperClaude_Framework` (no push, pull, PR, issue, comment). Every `gh` call must pass `--repo IronbellyOrg/IronClaude`.
- **Your working directory:** `/home/coder/workspaces/worktrees/IronClaude/Coordinator` (an Orca-managed git worktree on branch `Coordinator`). Do not create worktrees. Use `uv run` for all Python. The Orca command-line tool here is `orca-ide`; never run bare `orca` (it is a screen reader on this machine).
- **Editing rules in this harness:** a hook requires you to Read a file in the same session (within 30 minutes) before you Edit it. `.dev/tasks/` is always staged; do not stage anything else and do not commit unless asked.
- **Owner preferences (from their memory notes):** acknowledge an answer once, briefly ("Received"), then ask the next question. Print full absolute file paths whenever you list files. Never default to Opus; pin named non-Opus models for comparisons. Do not use Artifacts. Approvals are given in chat (or by a dashboard response once one exists), never by asking the owner to write a file. Never touch the upstream repo.
- **Communication style that this owner insists on:** plain English; no em dashes; every internal code, issue number or label explained in a few words the first time; one decision at a time; after every question, one line per possible answer saying what that answer does; give the context, risks and implications before asking; state problems bluntly; do not hedge. A reply that exceeds the usual short length is fine when the owner asked for detail.

## 2. The project in plain words

IronClaude lets AI coding sessions work on many GitHub issues across many git worktrees while one person stays on top of everything. The chain of tools:

- **Orca** is the local app that runs Claude sessions in separate git worktrees and records who works on what. It has Runs (one coordinated piece of work), Tasks, Dispatches (one attempt) and workers (the sessions doing it).
- **The issue watcher** (`superclaude issue-watch`) notices an approved GitHub issue and starts a session that claims it. Since PR 591 it claims and ends; a person-opened coordinator then starts the worker.
- **The coordinator** is a Claude session a person opens (worktree `Coordinator`, session `COORD-<RepoName>`). It starts and supervises workers, keeps a decision ledger and does not edit code itself. This very session is one.
- **The sweep** (`superclaude sweep run`, `/sc:sweep`) is a read-only status report over Orca sessions: one dated Markdown report and one JSON object (schema v1) printed on screen. It is the agent-facing half of "orchestrator mode" (issue 339).
- **The observer / dashboard** (`superclaude observe`, code in `src/superclaude/cli/observe/`) is a read-only terminal dashboard showing Orca workers and the coordinator's open questions. It is the human-facing half (issue 409). Released: worker ledger (PR 503), questions (PR 514, 577), Decision Desk (PR 592), visual parity (PR 673). It sends nothing to Orca; question text stays on screen only (PR 598).
- **Orchestrator v2** (issue 423) would later share knowledge between agents. Not started.
- **Issue 727** is the owner's roadmap to make the dashboard two-way (vote and respond), with an architecture and storage evaluation first (a per-project Postgres database, one structured question format). Nothing from it is built or scheduled.

## 3. What the owner asked for, and what happened

**Task A (done): review issue 409's alignment decisions.** Issue 409 (https://github.com/IronbellyOrg/IronClaude/issues/409, "TUI Dashboard to Manage Orchestration at Scale") had a list of 10 "alignment decisions that need the owner". The owner asked the Coordinator to check each against the owner's earlier answers, related issues and recent PRs; record the ones already decided; debate the rest with small agents; and report recommendations, wider context and implications.

**Result of the review.**

| # | Topic | State | Authority |
|---|---|---|---|
| 1 | Where the dashboard gets its facts (sweep JSON or own reader) | Open | Q9 and Q17 are agent-accepted defaults, not owner answers; Q19 (owner) puts summaries first in the sweep report |
| 2 | Navigation only versus recommendation text | Settled by consequence | Owner ruling 2026-11-22 (on issue 726) relaxing read-only: an inference, flagged as such |
| 3 | Reviewer's asks versus Phase 1 data | Decided | Q19, owner answer 2026-11-15 |
| 4 | Click to open a session | Open | none |
| 5 | Several hosts and workspaces | Decided for now | Owner 2026-11-17 backlogged issue 604; Q3 owner answer; Q18 agent default; Q22 agent-deferred |
| 6 | One trust design | Decided | Q16, owner answer 2026-11-15 |
| 7 | Chat report versus dashboard | Decided in direction | Owner direction 2026-11-25; Q11 is an agent default |
| 8 | Orchestrator v2 reuse of sweep | Not this issue's | Q14, Q15 owner answers; the rest belongs to issue 423's brainstorm |
| 9 | Showing issue-watcher state | Open | none |
| 10 | Meaning of "management server" in issue 339 | Open | none |
| extra | Fate of branch `docs/409-orca-dashboard-designs` | Open | none |

**Authority vocabulary (this mattered; see section 5).** *Owner answer / ruling / direction*: the owner said it. *Agent-accepted default* (the decision record calls it ACCEPTED): a debated recommendation accepted for the agent; reversible; not an owner answer. *Agent triage* (DEFERRED, TRIMMED): an agent recommendation. *Inference*: the Coordinator's reading. *UNVERIFIED*: not checked. Only owner labels may be called "decided".

**What the Coordinator did.**
1. Read issue 409 and its 11 comments; issues 706, 604, 534, 339, 423, 450, 444, 606, 727, 726, 718, 716, 717; the owner's decision record on `origin/integration` (`.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md` and `owner-answers.md`) and the central list `.dev/research/open-decisions-20261115/OPEN-DECISIONS.md`.
2. Saved an evidence pack and a brief, then ran five single-agent debates (Sonnet).
3. Edited issue 409's "Alignment decisions" section (backup of the old body saved), then corrected it once for the authority labels. Another session had also corrected item 1 at 14:36 UTC; the Coordinator merged onto that.
4. Gave a first summary (useless; see `04-COUNTEREXAMPLE-original-summary.md`), then, after two owner prompts, decision cards (`03-EXEMPLAR-decision-pack.md`) and a what-if re-evaluation of Decision 1.

**Where it stands.** Issue 409's section is edited and corrected. The debate recommendations are NOT yet accepted by the owner: Decision 1 staged D with E's rules (about 70%), Decision 2 text-only plus disclosure (80%), Decision 3 defer to issue 727 (68%), Decision 4 the owner restates in one sentence (80%), Decision 5 repoint links then delete the branch (85%). No other GitHub object was changed. Q17 has not been lifted by the owner.

## 4. Artifacts (all under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/`)

| File | What it is |
|---|---|
| `issue-409-body-before-edit.md` | The issue body before the Coordinator's first edit |
| `issue-409-body-after-edit.md` | The body as last published (2026-11-27 14:47 UTC) |
| `new-alignment-section.md` | The replacement "Alignment decisions" section (first-draft wording; the published body has later corrections) |
| `BRIEF.md` | The brief the five debaters received (contains the mislabelled "Q17 (owner, accepted)" line; see section 5) |
| `debates/d1-data-source.md`, `d4-open-session.md`, `d9-watcher-state.md`, `d10-management-server.md`, `da-design-branch.md` | The five debate outputs |
| `evidence-issue-*.md`, `evidence-owner-answers-copy.md`, `issue-409-comments` | Copies of the evidence the debaters read |
| `handoff/01-CONTEXT-PREAMBLE.md` | This file |
| `handoff/02-PROCESS-EVALUATION.md` | Honest evaluation of the process and why the first summary failed |
| `handoff/03-EXEMPLAR-decision-pack.md` | The target-quality output: five decision cards |
| `handoff/04-COUNTEREXAMPLE-original-summary.md` | The failing output, verbatim |
| `handoff/00-LAUNCH-BRIEF.md` | Your assignment |

## 5. Mistakes already made (do not repeat)

1. Agent-accepted defaults were called owner decisions in the brief, in a public issue and in replies. The legend was in the record the Coordinator read. Fix: every premise carries an authority label and only owner labels count as decided.
2. The debates were single agents arguing with themselves, primed with the Coordinator's classification, mostly unverified.
3. The first summary was a list of conclusions with unexplained codes, compressed to fit a chat length rule.
4. Five decisions were bundled into one yes/no.
5. A public issue was edited with an inference recorded as a decision.

## 6. Useful verified facts

- The dashboard's adapter allows exactly three Orca command shapes: worker list, skills discovery, question check (`src/superclaude/cli/observe/adapter.py`).
- `superclaude issue-watch status --json` exists and is read-only (`src/superclaude/cli/issue_watch/cli.py`).
- Orca's own skill file documents no session link or focus command; `orca://` appears there only as a pairing code.
- 407 of 407 design-package files on `docs/409-orca-dashboard-designs` are byte-identical on `origin/integration`.
- Sweep runs at most every 5 minutes (rule WC-16); the dashboard polls every 15 seconds.
- `superclaude sweep ledger` (PR 907) writes a JSON file from its own command, leaving `sweep run`'s one-report-file rule alone.

## 7. Your assignment

See `00-LAUNCH-BRIEF.md`.
