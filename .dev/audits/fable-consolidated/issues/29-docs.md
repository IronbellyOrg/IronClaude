**Priority:** Low

## In plain words

Background: Documents outside `docs/testing/` still describe commands and folders that were removed, give counts that the tree contradicts (42 or 44 commands where there are 46; 44 agents where there are 58), and `docs/memory/reflect/` keeps a note per finished worktree that nothing reads again. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: yes: remove the 21 flagged notes after `orca worktree list` shows their worktrees are gone on every machine in use, and write the rule down.
- `D1-b`: no: keep all notes.
- `D1-c`: leave it as it is.
- `D2-a`: move `docs/dev/lens-contribution-policy.md` onto `docs/swarm/lens-contribution-policy.md` (replacing the pointer page) and update the 4 files that name it.
- `D2-b`: keep it in `docs/dev/` and remove the pointer page, which nothing links.
- `D2-c`: leave both as they are.

Risks: if nothing is done, this stays true: documents that describe removed features or another project, wrong counts and 21 leftover notes; docs only. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** Documents outside `docs/testing/` still describe commands and folders that were removed, give counts that the tree contradicts (42 or 44 commands where there are 46; 44 agents where there are 58), and `docs/memory/reflect/` keeps a note per finished worktree that nothing reads again. **The owner is asked to answer the 2 decisions in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Low: documents that describe removed features or another project, wrong counts and 21 leftover notes; docs only.

**Decisions: 2 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Remove a note under `docs/memory/reflect/` once its worktree is gone? | `D1-a`: yes: remove the 21 flagged notes after `orca worktree list` shows their worktrees are gone on every machine in use, and write the rule down. `D1-b`: no: keep all notes. `D1-c`: leave it as it is. | `D1-a`, because the notes point at reports that are not in the tree any more (Agent triage) | OPEN. N/A: no dependency |
| D2 | Where should the lens contribution policy live? | `D2-a`: move `docs/dev/lens-contribution-policy.md` onto `docs/swarm/lens-contribution-policy.md` (replacing the pointer page) and update the 4 files that name it. `D2-b`: keep it in `docs/dev/` and remove the pointer page, which nothing links. `D2-c`: leave both as they are. | `D2-b`, because it needs no reference updates: the pointer has 0 links and every reference already names `docs/dev/` (Inference) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: No document in `docs/` (outside `docs/testing/`) describes a command, path or count that the tree contradicts.
- G2: Each design document says whether it was built.
- N1: Do not edit `docs/testing/**` (its own sub-issue).
- N2: Do not rewrite documents that are correct.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `docs/swarm/lens-contribution-policy.md` is a pointer page nothing links to. | VERIFIED | `git grep -n 'swarm/lens-contribution-policy' -- . ':!.dev' ':!.claude-audit'` |
| F2 | `docs/designs/spec-panel-review-loop.md:3` says nothing is implemented, and the command exists. | VERIFIED | `sed -n '3p' docs/designs/spec-panel-review-loop.md; ls src/superclaude/commands/spec-panel.md` |
| F3 | `docs/Templates/__init__.py` has no reference. | VERIFIED | `git grep -n -E 'docs/Templates\|docs\.Templates' -- . ':!.dev' ':!.claude-audit'` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: about 70 documents to correct, merge or remove, all by reading; about 1 to 2 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Answer D1 and D2.
  - Step 2: Add a 'Historical: shipped' or 'Historical: removed' line to the design documents in the list.
  - Step 3: Correct the counts in `docs/user-guide/commands.md`, `docs/user-guide/agents.md`, `docs/developer-guide/technical-architecture.md` and `agent-dispositions.md` from the tree.
  - Step 4: Read `docs/reference/common-issues.md` beside `troubleshooting.md` and `documentation-index.md` beside `README.md` in full before merging anything (measured similarity 34% and 4%).
  - Step 5: Remove `docs/Templates/__init__.py` and the stale generated bundle `docs/generated/contributor-knowledge-base/` after a reference search; settle the rest of the list.

## Test plan

- Run before and after the change: `uv run pytest tests/docs -q`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `docs/**` without `docs/testing/**` and `docs/eval/**`; `src/superclaude/cli/swarm/lenses/__init__.py` (the one path at line 89, only for D2-a); keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/29-docs.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/29-docs.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1413 open (a wrong sentence in the user guide); #869 open (routing guide); #1442 open (housekeeping of `.dev/`, which has the same kind of leftover notes).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/docs -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] `uv run pytest tests/docs -q` passes, and the pull request lists each removed or merged document with the result of its reference search.
- [ ] Tests, lint and sync pass: `uv run pytest tests/docs -q`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `git grep -n 'swarm/lens-contribution-policy' -- . ':!.dev' ':!.claude-audit'`: must still show fact F1.
3. `sed -n '3p' docs/designs/spec-panel-review-loop.md; ls src/superclaude/commands/spec-panel.md`: must still show fact F2.
4. `git grep -n -E 'docs/Templates|docs\.Templates' -- . ':!.dev' ':!.claude-audit'`: must still show fact F3.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not edit `docs/testing/**` (its own sub-issue). Do not rewrite documents that are correct.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Most per-file claims of the two cleanup audits about documents (55 look-at items); the two merge candidates.

## Findings

95 statements about 72 files or subjects (audit 1, the cleanup audit of 2026-12-23: 30; audit 2, the code review of 2026-12-25: 4; audit 3, the three-pass cleanup audit of 2026-12-25: 61). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/29-docs.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/29-docs.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `docs/agents/pm-agent-guide.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (VERIFIED): Line 5 points at `superclaude/agents/pm-agent.md`, a path that does not exist (the file is under `src/superclaude/agents/`). The three 'auto' claims were not checked.
  - C-1456 · audit 3 · high · FLAG: STALE and BROKEN REFS. A developer should delete it (the agent file already holds the content) or fix line 5 and the three "auto" claims. A side-by-side diff with `src/superclaude/agents/pm-agent.md:540-680` would settle whether anything is unique to ... [VERIFIED]
  - C-0103 · audit 1 · look at · detail guide for the project-manager agent; zero references; points to outdated path `superclaude/agents/pm-agent.md`. [NOT RE-READ]
- `docs/designs/prd-spec-flag.md` (strongest grade: high; only audit 3 names this file)
  - Re-read (VERIFIED): The document describes a `superclaude prd` command; `src/superclaude/cli/prd` does not exist.
  - C-1457 · audit 3 · high · FLAG: STALE and BROKEN REFS: the doc describes a CLI that does not exist. A developer should either add a "Historical: the `prd` CLI was removed" banner or delete it and reword `docs/designs/sc-issue-command.md:452`; the release note or commit that removed ... [VERIFIED]
- `docs/designs/spec-panel-review-loop.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (VERIFIED): Line 3 says 'Design only (nothing implemented)' while `src/superclaude/commands/spec-panel.md` and the stop-rule skill exist.
  - C-1458 · audit 3 · high · FLAG: STALE and BROKEN REFS: the design shipped but its status line says nothing was built, and it names two files that no longer exist. A developer should replace line 3 with a "Historical: shipped, see `src/superclaude/commands/spec-panel.md`" banner (the ... [VERIFIED]
  - C-0108 · audit 1 · look at · Design record; outside itself, only generated post-release records under `docs/testing/` mention it. [NOT RE-READ]
- `docs/dev/migration-skill.md` (strongest grade: high; only audit 3 names this file)
  - Re-read (UNVERIFIED): Lines 3-6 describe the bare-review migration in the present tense. Whether the legacy scripts are gone everywhere was not checked beyond `t2_normalize.py`, which is gone.
  - C-1459 · audit 3 · high · FLAG: STALE and BROKEN REFS: the migration is over but the doc speaks in the present tense about legacy shell scripts that are gone. A developer should rewrite the status block to "migration complete; the hook stays as a parity check", or retire the doc ... [UNVERIFIED]
- `docs/developer-guide/git-standards-protocols.md` (strongest grade: high; only audit 3 names this file)
  - Re-read (UNVERIFIED): The file links other documents by relative paths such as `../10_development_process.md` (line 52). The six missing targets were not checked one by one.
  - C-1460 · audit 3 · high · FLAG: STALE and BROKEN REFS: it documents another project's process, both indexes say not to follow it, and six of its link targets do not exist. Recommended action: delete it and remove `docs/developer-guide/README.md:76` and `documentation-index.md:46`. I ... [UNVERIFIED]
- `docs/generated/contributor-knowledge-base/contributor-workflow.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Line 32 gives the command `make dev`; the Makefile has no `dev` target.
  - C-1461 · audit 3 · high · FLAG: STALE and BROKEN REFS: it gives a setup command the Makefile does not have, and the maintained `CLAUDE.md` already covers the same ground. Decide with the bundle; if the bundle is kept, this page is the first to fix. (full profile: ... [VERIFIED]
  - C-1111 · audit 2 · low · `docs/generated/contributor-knowledge-base/contributor-workflow.md:32` · Generated contributor guide lists a missing make target and a missing test folder Evidence: `make dev` [NOT RE-READ]
  - C-0114 · audit 1 · look at · Linked only inside the stale generated bundle (`README.md:12`). [NOT RE-READ]
- `docs/mcp/mcp-optional-design.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (UNVERIFIED): The section 'PM Agent Without MCPs' starts at line 57. The claims about missing folders and the Japanese headings were not checked.
  - C-1462 · audit 3 · high · FLAG: STALE and BROKEN REFS: the install paragraph is current but the "PM Agent Without MCPs" part describes folders that do not exist and behaviour the agent definition denies. A developer should cut lines 57-120 or rewrite them against ... [UNVERIFIED]
  - C-0120 · audit 1 · look at · Design note on optional MCP use, partly Japanese; only `.dev/` records mention it. [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-issue-1062.md` (strongest grade: high; only audit 3 names this file)
  - Re-read (VERIFIED): Line 9 points at `.dev/reflect/pre-designSpec-20261211174528/REPORT.md`, which is not in this checkout. Whether the worktree is retired was not checked.
  - C-1463 · audit 3 · high · FLAG: STALE and BROKEN REFS: no `issue-1062` folder on this machine (S3), and line 9 points at `.dev/reflect/pre-designSpec-20261211174528/REPORT.md`, which is not in this checkout. Action: the owner decides on pruning; confirming that issue 1062 is closed ... [VERIFIED]
- `docs/memory/reflect/deviation-patterns-issue-610.md` (strongest grade: high; only audit 3 names this file)
  - Re-read (UNVERIFIED): Line 4 points at a report under `.dev/reflect/pre-issue-610-20261126032134/`. Its absence and the state of the worktree were not checked.
  - C-1464 · audit 3 · high · FLAG: STALE and BROKEN REFS: no folder named `issue-610` exists on this host and the review report it points to is missing; confirm the worktree is retired, then delete with the other orphaned slugs. (full profile: `.claude-audit/pass2/batch-05.md`) [UNVERIFIED]
- `docs/swarm/post-release-metrics.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (UNVERIFIED): `docs/swarm/README.md` does not name the file. The unfilled placeholders and the two dead citations were not found by a pattern search and were not read.
  - C-1465 · audit 3 · high · FLAG: STALE and BROKEN REFS: an orphaned handoff document with unfilled placeholders and two dead source citations; the swarm owner should say whether this review is ever run: if yes, fill the date and owner and add it to `docs/swarm/README.md`; if no, delete ... [UNVERIFIED]
  - C-0129 · audit 1 · look at · metrics review framework from a past project phase; no live referrers, only .dev records. [NOT RE-READ]
- `docs/Templates/__init__.py` (strongest grade: delete candidate; audits 1 and 3 agree (delete))
  - Re-read (VERIFIED): Search for `docs/Templates` and `docs.Templates`: 0 hits.
  - C-0001 · audit 1 · delete candidate · empty, outside package and tests, no loader found (grep: 0 references outside `.dev/`, pattern: "docs/Templates|docs\.Templates") [VERIFIED]
  - C-1455 · audit 3 · delete candidate · 0-byte file, only file in its folder; no `docs/__init__.py` parent. grep `docs/Templates|docs\.Templates|import plugins` in src/, tests/, scripts/, plugins/, docs/, root files, .github/: 0 matches. Not in wheel/sdist globs (pyproject.toml:73-92). Real ... [VERIFIED]
- `docs/swarm/lens-contribution-policy.md` (strongest grade: delete candidate; the audits disagree: audit 1 would delete this pointer page; audit 3 would keep the path and move the real document onto it)
  - Re-read (VERIFIED): Nothing links to this pointer page (0 hits for `swarm/lens-contribution-policy`). The audits disagree: audit 1 would delete the pointer, audit 3 would keep the path and move the real document onto it. Audit 3's reason for keeping it is wrong in one detail: ...
  - C-0002 · audit 1 · delete candidate · pointer only; successor `docs/dev/lens-contribution-policy.md`; no dynamic loading (all 5 patterns) (grep: 0 references outside .dev and docs/testing, pattern: "swarm/lens-contribution-policy") [VERIFIED]
- `docs/dev/lens-contribution-policy.md` (strongest grade: move; only audit 3 names this file)
  - Re-read (VERIFIED): The file exists. Four files name it: `docs/swarm/lens-contribution-policy.md`, `docs/swarm/oq-resolutions.md`, `docs/swarm/release-notes-v1.md` and `src/superclaude/cli/swarm/lenses/__init__.py:89`.
  - C-1518 · audit 3 · move · `docs/dev/lens-contribution-policy.md`: MOVE to `docs/swarm/lens-contribution-policy.md`, replacing the pointer stub; 5 references to update. Evidence: profile 8. [VERIFIED]
- `docs/developer-guide/documentation-index.md` (strongest grade: merge candidate; only audit 3 names this file)
  - Re-read (UNVERIFIED): Both files exist; measured line similarity with `docs/developer-guide/README.md` is 4%, against the audit's estimate of about 55%. Treat this as a look-at item, not a merge, until someone reads both.
  - C-1517 · audit 3 · merge candidate · `docs/developer-guide/documentation-index.md`: CONSOLIDATE into `docs/developer-guide/README.md`. Evidence: profile 3. [UNVERIFIED]
- `docs/reference/common-issues.md` (strongest grade: merge candidate; only audit 3 names this file)
  - Re-read (UNVERIFIED): Both files exist; measured line similarity with `docs/reference/troubleshooting.md` is 34%, against the audit's estimate of about 60%. The merge was not tested by a full read.
  - C-1516 · audit 3 · merge candidate · `docs/reference/common-issues.md`: CONSOLIDATE into `docs/reference/troubleshooting.md`. Evidence: profile 1. [UNVERIFIED]
- `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-P1.md` (strongest grade: medium; only audit 3 names this file)
  - C-1466 · audit 3 · medium · FLAG: STALE: orphaned per-worktree memory: no folder named `OrcaCLICommandRefactor-P1` exists on this machine (S3), so nothing reads it, and the 90-day trim can never run on it because it only runs on write (`SKILL.md:611`). Action: the owner decides on ... [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-P2.md` (strongest grade: medium; only audit 3 names this file)
  - C-1467 · audit 3 · medium · FLAG: STALE: orphaned per-worktree memory: no folder of this name on this machine (S3), and the trim never runs without a write (`SKILL.md:611`). Action: same owner decision as for `-P1`; `orca worktree list` settles it. (full profile: ... [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-Specs.md` (strongest grade: medium; only audit 3 names this file)
  - C-1468 · audit 3 · medium · FLAG: STALE: orphaned per-worktree memory: no folder of this name on this machine (S3). Action: same owner decision; if the lessons have lasting value, fold them into a repo-level notes file before removal. (full profile: `.claude-audit/pass2/batch-04.md`) [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-WorkerContractFollowups.md` (strongest grade: medium; only audit 3 names this file)
  - C-1469 · audit 3 · medium · FLAG: STALE: orphaned per-worktree memory: no folder of this name on this machine (S3). Action: same owner decision; `orca worktree list` settles it. (full profile: `.claude-audit/pass2/batch-04.md`) [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-brainstorm-reflect-panel.md` (strongest grade: medium; only audit 3 names this file)
  - C-1470 · audit 3 · medium · FLAG: STALE: orphaned per-worktree memory with format drift: no folder of this name on this machine (S3); the file has no title line; entries are not in date order (the 2026-11-13 entries come before the 2026-11-04-named ones) and most carry no date. That ... [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-fix-flaky-parallel-thread-test.md` (strongest grade: medium; only audit 3 names this file)
  - C-1471 · audit 3 · medium · FLAG: STALE: orphaned per-worktree memory: no folder of this name on this machine (S3). The file's name is also misleading, since the content is about the Orca worktree-agent plan and not a flaky test; that is the reused worktree's name, not an error in the ... [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-issue-1078-fu.md` (strongest grade: medium; only audit 3 names this file)
  - C-1472 · audit 3 · medium · FLAG: STALE: orphaned per-worktree memory: no `issue-1078-fu` folder on this machine (S3). Action: same owner decision; the worktree's retirement record settles it. (full profile: `.claude-audit/pass2/batch-04.md`) [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-issue-1105.md` (strongest grade: medium; only audit 3 names this file)
  - C-1473 · audit 3 · medium · FLAG: STALE: orphaned per-worktree memory: no `issue-1105` folder on this machine (S3). The content is still accurate: `AUTO_RETRY_ALLOWED = False` is at `src/superclaude/cli/issue_watch/launch.py:135`, as the entry says. Action: same owner decision. (full ... [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-issue-1273.md` (strongest grade: medium; only audit 3 names this file)
  - C-1474 · audit 3 · medium · FLAG: STALE: orphaned per-worktree memory: no `issue-1273` folder on this machine (S3). Action: same owner decision. (full profile: `.claude-audit/pass2/batch-04.md`) [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-issue-1319.md` (strongest grade: medium; only audit 3 names this file)
  - C-1475 · audit 3 · medium · FLAG: STALE: orphaned per-worktree memory: no `issue-1319` folder on this machine (S3). Action: same owner decision. (full profile: `.claude-audit/pass2/batch-04.md`) [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-issue-305-pr-submit-conflicts.md` (strongest grade: medium; only audit 3 names this file)
  - C-1476 · audit 3 · medium · FLAG: STALE: orphaned per-worktree memory: no folder of this name on this machine (S3), and the name uses the old long worktree form, so a new worktree for issue 305 would be called `issue-305-...` differently and would not read it. Action: same owner ... [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-issue-315-ccsession-name-prompt.md` (strongest grade: medium; only audit 3 names this file)
  - C-1477 · audit 3 · medium · FLAG: STALE: orphaned per-worktree memory: no folder of this name on this machine (S3). The `validate_label` function it discusses still exists in `src/superclaude/skills/ccsession-tag/ccsession`, so the lesson is still about live code. Action: same owner ... [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-issue-326-git-pm-workflows.md` (strongest grade: medium; only audit 3 names this file)
  - C-1478 · audit 3 · medium · FLAG: STALE: orphaned per-worktree memory: no folder of this name on this machine (S3). Action: same owner decision; `orca worktree list` settles it. (full profile: `.claude-audit/pass2/batch-04.md`) [NOT RE-READ]
- `docs/memory/workflow_metrics.jsonl` (strongest grade: medium; only audit 3 names this file)
  - C-1479 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: the file breaks the only two scripts that read it; decide the fate of the file and both scripts together: either remove all three plus `WORKFLOW_METRICS_SCHEMA.md` and the README sections, or put the record on one line so it is valid ... [NOT RE-READ]
- `docs/developer-guide/agent-dispositions.md` (strongest grade: broken reference; the code review and the cleanup audit name different faults here; no conflict)
  - C-1533 · audit 3 · broken reference · `docs/developer-guide/agent-dispositions.md:40` · `docs/developer-guide/agent-dispositions.md:40` and `:42` -> agents `issue-judge-t1` and `issue-judge-t3`, listed as "keep"; `src/superclaude/agents/issue-judge-t1.md` and `issue-judge-t3.md` do not exist (Glob `src/superclaude/agents/*.md`). [NOT RE-READ]
  - C-1109 · audit 2 · low · `docs/developer-guide/agent-dispositions.md:40` · Agent disposition table still marks two removed agents as kept Evidence: `| issue-judge-t1 | keep | Tier 1 judge of related issues for /sc:issue --create; it ...` [NOT RE-READ]
  - C-1520 · audit 3 · note · `docs/developer-guide/agent-dispositions.md`: FLAG, table is behind the tree (two removed agents marked keep, 14 agents missing). Evidence: profile 4. [NOT RE-READ]
- `docs/designs/surgical-remediation.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1480 · audit 3 · low · FLAG: STALE: the design shipped and was then changed by issue 1319, but only one line was updated. A developer should put a "Historical: shipped, current rule in the sc-workflow-protocol skill's `refs/remediation.md`" banner at the top; no content needs ... [NOT RE-READ]
  - C-0109 · audit 1 · look at · Says "planning only, no code", but `remediate.py` now exists; only release records mention it. [NOT RE-READ]
- `docs/generated/contributor-knowledge-base/README.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1481 · audit 3 · low · FLAG: STALE: the index is incomplete and fronts a snapshot that was never regenerated. Decide for the seven files as one set: regenerate from the current tree or delete the folder. If deleted, adding the seven paths to `_RETIRED` in ... [NOT RE-READ]
  - C-0110 · audit 1 · look at · Stale bundle entry page (overview says version 4.2.0, project is 6.5.0); no outside links. Decide bundle together. [NOT RE-READ]
- `docs/generated/contributor-knowledge-base/architecture-guide.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1482 · audit 3 · low · FLAG: STALE: decide with the rest of the bundle (see the README profile); on its own this page is the least wrong of the seven. (full profile: `.claude-audit/pass2/batch-03.md`) [NOT RE-READ]
  - C-0111 · audit 1 · look at · Linked only inside the stale generated bundle (`README.md:10`); earlier cleanups still edited it. [NOT RE-READ]
- `docs/generated/contributor-knowledge-base/cli-api-inventory.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1483 · audit 3 · low · FLAG: STALE: an inventory that omits 15 of 17 subpackages and all 16 registered command groups is wrong as an inventory. Regenerate or delete with the bundle. (full profile: `.claude-audit/pass2/batch-03.md`) [NOT RE-READ]
  - C-0112 · audit 1 · look at · Dated 2026-03-09; only linked from `visual-architecture-summary.md:462`. [NOT RE-READ]
- `docs/generated/contributor-knowledge-base/components-guide.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1484 · audit 3 · low · FLAG: STALE: same snapshot problem as the CLI inventory; decide with the bundle. (full profile: `.claude-audit/pass2/batch-03.md`) [NOT RE-READ]
  - C-0113 · audit 1 · look at · Linked only inside the stale generated bundle (`README.md:11`). [NOT RE-READ]
- `docs/generated/contributor-knowledge-base/repository-overview.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1485 · audit 3 · low · FLAG: STALE: the Pass 1 note is confirmed: the version it quotes is wrong. Decide with the bundle. (full profile: `.claude-audit/pass2/batch-03.md`) [NOT RE-READ]
  - C-0115 · audit 1 · look at · States version 4.2.0; linked only inside the bundle (`README.md:9`). [NOT RE-READ]
- `docs/generated/contributor-knowledge-base/visual-architecture-summary.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1486 · audit 3 · low · FLAG: STALE: an unlinked diagram page of an older tree; decide with the bundle. It is the only page that links `cli-api-inventory.md`, so the two go together. (full profile: `.claude-audit/pass2/batch-03.md`) [NOT RE-READ]
  - C-0116 · audit 1 · look at · No document links to it; only a release inventory lists it. Strongest removal candidate. [NOT RE-READ]
- `docs/guides/RELEASE-GUIDE-INSTRUCTIONS.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1487 · audit 3 · low · FLAG: STALE: the naming rule and its own examples disagree, and no file in the folder follows the rule. A developer should either fix lines 25-32 to the naming actually in use (`<name>-guide.md`) or remove this file and the template together. Whether anyone ... [NOT RE-READ]
  - C-0117 · audit 1 · look at · Authoring instructions for release guides; no document, code or test points to it, only a release inventory. [NOT RE-READ]
- `docs/guides/RELEASE-GUIDE-TEMPLATE.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1488 · audit 3 · low · FLAG: STALE: it stands or falls with the instructions file; take the same decision for both. If kept, no change is needed in the template itself. (full profile: `.claude-audit/pass2/batch-03.md`) [NOT RE-READ]
  - C-0118 · audit 1 · look at · Template referenced only by the instructions file above (line 34); keep or remove both together. [NOT RE-READ]
- `docs/memory/WORKFLOW_METRICS_SCHEMA.md` (strongest grade: low; only audit 2 names this file)
  - C-1112 · audit 2 · low · `docs/memory/WORKFLOW_METRICS_SCHEMA.md:203` · Memory documents show bare python and pip commands that the repository rules forbid Evidence: `python scripts/analyze_workflow_metrics.py --period week` [NOT RE-READ]
- `docs/memory/last_session.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1489 · audit 3 · low · FLAG: STALE: it describes things that do not exist. `tests/pm_agent/` (lines 223, 275) is absent (Glob `tests/pm_agent/*`: 0 files). Lines 102-103 and 119 tell the reader to run `python scripts/...` and line 266 `pip install scipy`, which the project's ... [NOT RE-READ]
  - C-0121 · audit 1 · look at · Session notes dated 2025-10-17; listed at `docs/memory/README.md:90`; the PM agent uses `.superclaude/memory/` instead. [NOT RE-READ]
- `docs/memory/next_actions.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1490 · audit 3 · low · FLAG: STALE: false or expired claims. `tests/pm_agent/` (lines 51-60, 251) is absent. `pytest.ini` (line 252) is absent at the root (Glob: 0). `docker compose exec workspace` (line 21) has no compose file at the root (Glob `docker-compose*.yml`, ... [NOT RE-READ]
  - C-0122 · audit 1 · look at · Old to-do list dated 2025-10-17; listed at `docs/memory/README.md:94`; test fixture only creates empty namesakes. [NOT RE-READ]
- `docs/memory/patterns_learned.jsonl` (strongest grade: low; only audit 3 names this file)
  - C-1491 · audit 3 · low · FLAG: STALE: the single record is no longer true, because the PM agent now reads `.superclaude/memory/` (`src/superclaude/agents/pm-agent.md:34-37`), and nothing consumes the file. Action: a maintainer decides whether to keep the README's "leave in place" ... [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-issue-331-github-issue-watcher.md` (strongest grade: low; only audit 3 names this file)
  - C-1492 · audit 3 · low · FLAG: STALE: no folder with this name exists on this host, so nothing can read it; a developer should confirm the issue 331 branch is merged and its worktree retired (`orca worktree list`, `git branch -a`), then delete this file with the other orphaned slugs ... [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-issue-339-orchestrator-mode.md` (strongest grade: low; only audit 3 names this file)
  - C-1493 · audit 3 · low · FLAG: STALE: no folder with this name exists on this host; confirm the issue 339 worktree is retired, then delete with the other orphaned slugs. (full profile: `.claude-audit/pass2/batch-05.md`) [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-issue-394-launch-level-hook.md` (strongest grade: low; only audit 3 names this file)
  - C-1494 · audit 3 · low · FLAG: STALE: no folder with this name exists on this host; confirm the issue 394 worktree is retired, then delete with the other orphaned slugs. (full profile: `.claude-audit/pass2/batch-05.md`) [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-issue-438.md` (strongest grade: low; only audit 3 names this file)
  - C-1495 · audit 3 · low · FLAG: STALE: no folder named `issue-438` exists on this host; confirm the worktree is retired, then delete with the other orphaned slugs. (full profile: `.claude-audit/pass2/batch-05.md`) [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-issue-618.md` (strongest grade: low; only audit 3 names this file)
  - C-1496 · audit 3 · low · FLAG: STALE (unconfirmed): no folder named `issue-618` exists on this host, but the notes are 3 days old; check whether issue 618 is still open and has a worktree elsewhere before touching it, and keep it if so. (full profile: ... [NOT RE-READ]
- `docs/memory/reflect/deviation-patterns-issue-774.md` (strongest grade: low; only audit 3 names this file)
  - C-1497 · audit 3 · low · FLAG: STALE: no folder named `issue-774` exists on this host; confirm the worktree is retired, then delete with the other orphaned slugs. (full profile: `.claude-audit/pass2/batch-05.md`) [NOT RE-READ]
- `docs/memory/token_efficiency_validation.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1498 · audit 3 · low · FLAG: STALE: the report describes things that do not exist; a developer should delete it and remove `docs/memory/README.md:86-88`, or move it to an archive folder and update that entry. (full profile: `.claude-audit/pass2/batch-05.md`) [NOT RE-READ]
  - C-0124 · audit 1 · look at · Calls itself a historical, unmeasured 2025-10-17 record; listed at `docs/memory/README.md:86`. [NOT RE-READ]
- `docs/reference/pm-agent-autonomous-reflection.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1499 · audit 3 · low · FLAG: STALE: the document describes sections that no longer exist and is indexed as current; reword `docs/reference/README.md:18` to say "historical design, 2025-10-17", or move the file to an archive folder and update the three links. (full profile: ... [NOT RE-READ]
  - C-0125 · audit 1 · look at · calls itself a historical 2025 design, not current behavior; still linked (docs/memory/README.md:225). Keep in reference? [NOT RE-READ]
- `docs/releases/v6.3.0.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1500 · audit 3 · low · FLAG: STALE: published notes for a release that never happened; delete the file (v6.4.0.md carries the content), after confirming `git tag -l v6.3.0` prints nothing. (full profile: `.claude-audit/pass2/batch-05.md`) [NOT RE-READ]
  - C-0126 · audit 1 · look at · published notes tell users to install a v6.3.0 tag never made (upgrading.md:10); tests glob it (test_check.py:721). [NOT RE-READ]
- `docs/designs/issue-881-run-evidence-handover/README-paragraph.md` (strongest grade: look at; only audit 1 names this file)
  - C-0104 · audit 1 · look at · paragraph on saving worktrees; only `.dev` mentions, though the neighbouring script is tested. [NOT RE-READ]
- `docs/designs/issue-pipeline-guard-g2-no-to.md` (strongest grade: look at; only audit 1 names this file)
  - C-0105 · audit 1 · look at · design record for a worker message-guard change; only `.dev` mentions. [NOT RE-READ]
- `docs/designs/issue-watcher-chain-map.md` (strongest grade: look at; only audit 1 names this file)
  - C-0106 · audit 1 · look at · map from issue filing to merge; mentioned only by itself and generated release-test records. [NOT RE-READ]
- `docs/designs/orchestrator-mode-review-3.md` (strongest grade: look at; only audit 1 names this file)
  - C-0107 · audit 1 · look at · third design review, verdict FAIL; no live references; keep-or-archive as design history. [NOT RE-READ]
- `docs/mcp/mcp-integration-policy.md` (strongest grade: look at; only audit 1 names this file)
  - C-0119 · audit 1 · look at · MCP server policy with current codegraph content; only `.dev/` records mention it. [NOT RE-READ]
- `docs/memory/pm_context.md` (strongest grade: look at; only audit 1 names this file)
  - C-0123 · audit 1 · look at · Calls itself historical, partly superseded 2025-10-17 design notes; still listed at `docs/memory/README.md:82`. [NOT RE-READ]
- `docs/swarm/observability-procedure.md` (strongest grade: look at; only audit 1 names this file)
  - C-0127 · audit 1 · look at · operating procedure; linked only by operator-runbook.md:35 and post-release-metrics.md:173, not the swarm index. [NOT RE-READ]
- `docs/swarm/operator-runbook.md` (strongest grade: look at; only audit 1 names this file)
  - C-0128 · audit 1 · look at · workflow runbook; only referrer is post-release-metrics.md:174, itself unlinked. [NOT RE-READ]
- `docs/swarm/rollback-procedure.md` (strongest grade: look at; only audit 1 names this file)
  - C-0130 · audit 1 · look at · rollback steps for a past migration; only referrer is operator-runbook.md:36. [NOT RE-READ]
- `docs/user-guide/cli-groups.md` (strongest grade: nit; only audit 2 names this file)
  - C-1124 · audit 2 · nit · Current documentation matched the command line program in every scripted check [NOT RE-READ]
- `docs/designs/sc-closeout.md` (strongest grade: note; only audit 3 names this file)
  - C-1523 · audit 3 · note · `docs/designs/sc-closeout.md`: FLAG, status line says nothing is built; command and skill exist. Evidence: profile 6. [NOT RE-READ]
- `docs/designs/sc-issue-command.md` (strongest grade: note; only audit 3 names this file)
  - C-1524 · audit 3 · note · `docs/designs/sc-issue-command.md`: FLAG, same defect. Evidence: profile 6. [NOT RE-READ]
- `docs/dev/sync-discipline.md` (strongest grade: note; only audit 3 names this file)
  - C-1525 · audit 3 · note · `docs/dev/sync-discipline.md`: FLAG, decide with `docs/dev/migration-skill.md`. Evidence: profile 7. [NOT RE-READ]
- `docs/memory/` (strongest grade: note; only audit 3 names this file)
  - C-1527 · audit 3 · note · `docs/memory/` (folder): FLAG, runtime output of reflect and the error-learning class is tracked under `docs/`. Evidence: profile 10. [NOT RE-READ]
- `docs/onboarding/ironclaude-onboarding.html` (strongest grade: note; only audit 3 names this file)
  - C-1529 · audit 3 · note · `docs/onboarding/ironclaude-onboarding.html`: FLAG, no live link, stale per its own release record. Evidence: profile 12. [NOT RE-READ]
- `docs/reference/diagnostic-reference.md` (strongest grade: note; only audit 3 names this file)
  - C-1519 · audit 3 · note · `docs/reference/diagnostic-reference.md` and `docs/developer-guide/testing-debugging.md`: FLAG, merge into one page after a full read. Evidence: profile 2. [NOT RE-READ]
- `docs/swarm/README.md` (strongest grade: note; only audit 3 names this file)
  - C-1526 · audit 3 · note · `docs/swarm/README.md`: FLAG, document map omits 5 files. Evidence: profile 9. [NOT RE-READ]
- `docs/user-guide/agents.md` (strongest grade: note; only audit 3 names this file)
  - C-1522 · audit 3 · note · `docs/user-guide/agents.md` and `docs/developer-guide/technical-architecture.md`: FLAG, agent count 44 vs 58 in the tree; "42 slash commands" vs 46. Evidence: profile 5. [NOT RE-READ]
- `docs/user-guide/commands.md` (strongest grade: note; only audit 3 names this file)
  - C-1521 · audit 3 · note · `docs/user-guide/commands.md`: FLAG, `/sc:decide` missing; the count line (44), its own table (45) and the tree (46) disagree. Evidence: profile 5. [NOT RE-READ]
- `docs/user-guide/mcp-installation.md` (strongest grade: note; only audit 3 names this file)
  - C-1528 · audit 3 · note · MCP server table in 4 documents: FLAG, make `docs/user-guide/mcp-installation.md` the one place. Evidence: profile 11. [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
