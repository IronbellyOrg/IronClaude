**Priority:** Medium

## In plain words

Background: `docs/testing/` keeps every release's test records with no rule for how long. The current release test still reuses 11 guides from `docs/testing/v5.0.0/`, two newer generations of guides have no reader, and `.gitignore` drops the `audit.log` the post-release skill treats as required. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: keep the last two releases in the tree; older folders are removed after the release test stops reading them (they stay in git history).
- `D1-b`: keep everything in the tree.
- `D1-c`: leave it as it is.

Risks: if nothing is done, this stays true: the live release test reads guides from the oldest record folder, and a required record file (`audit.log`) is ignored by git, so three release folders have it and three do not. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** `docs/testing/` keeps every release's test records with no rule for how long. The current release test still reuses 11 guides from `docs/testing/v5.0.0/`, two newer generations of guides have no reader, and `.gitignore` drops the `audit.log` the post-release skill treats as required. **The owner is asked to answer the 1 decision in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: the live release test reads guides from the oldest record folder, and a required record file (`audit.log`) is ignored by git, so three release folders have it and three do not.

**Decisions: 1 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Does 'release records stay as history' mean 'in the working tree for good'? | `D1-a`: keep the last two releases in the tree; older folders are removed after the release test stops reading them (they stay in git history). `D1-b`: keep everything in the tree. `D1-c`: leave it as it is. | `D1-b`, because removing records is hard to notice later and gains only size (Agent triage) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: The release test reads guides from one maintained place.
- G2: `audit.log` is either tracked for every release or required by none.
- N1: Do not edit old records to make them current (they are history), except the one line a test already forces (`docs/testing/v5.0.0/user/D12-reflect.md`).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | 41 `reuse:` lines in 10 files of `docs/testing/release/` point at `docs/testing/v5.0.0/`. | VERIFIED | `grep -rn 'reuse:' docs/testing/release \| grep -c 'v5.0.0'` |
| F2 | `.gitignore:86` is `*.log` and three `audit.log` files are tracked. | VERIFIED | `sed -n '86p' .gitignore; git ls-files 'docs/testing/**/audit.log'` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: small to medium: one retention rule, 41 `reuse:` lines to repoint, one ignore rule; about 1 day. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Answer D1.
  - Step 2: Copy the 11 reused guides into `docs/testing/release/` (or a `guides/` folder beside it) and repoint the `reuse:` lines; run the release-test catalogue check.
  - Step 3: Add `!docs/testing/**/audit.log` to `.gitignore`, or change `src/superclaude/skills/sc-post-release-protocol/SKILL.md:114-126` so the file is optional.
  - Step 4: Settle the per-file items of the list.

## Test plan

- Run before and after the change: `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `docs/testing/**`, `.gitignore` (one rule), `src/superclaude/skills/sc-post-release-protocol/SKILL.md` (the `audit.log` lines only), the tests that read `docs/testing/release/`; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/28-docs-release-records.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/28-docs-release-records.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1466 (the release test candidate and its rows read these folders); #429 open; the plugin sub-issue changes `docs/testing/release/plugin-drift.md`.

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` prints 0.
- [ ] `git check-ignore -v docs/testing/v6.5.0/audit.log` prints nothing, or the skill no longer requires the file.
- [ ] Tests, lint and sync pass: `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'`: must still show fact F1.
3. `sed -n '86p' .gitignore; git ls-files 'docs/testing/**/audit.log'`: must still show fact F2.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not edit old records to make them current (they are history), except the one line a test already forces (`docs/testing/v5.0.0/user/D12-reflect.md`).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Which guides under `docs/testing/v6.4.0/` and `master-51f0c9a1/` still have a reader (audit 3 found none).

## Findings

25 statements about 18 files or subjects (audit 1, the cleanup audit of 2026-12-23: 12; audit 2, the code review of 2026-12-25: 0; audit 3, the three-pass cleanup audit of 2026-12-25: 13). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/28-docs-release-records.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/28-docs-release-records.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `docs/testing/v6.4.1/post-release-report.md` (strongest grade: broken reference; audits 1 and 3 agree (both ask for a look))
  - C-1514 · audit 3 · broken reference · `docs/testing/v6.4.1/post-release-report.md:120` · `docs/testing/v6.4.1/post-release-report.md:120` -> `docs/testing/v6.4.1/audit.log` (missing; Glob `docs/testing/**/audit.log` returns only the `master-51f0c9a1`, `v6.0.0`, `v6.4.0` copies) [NOT RE-READ]
  - C-0138 · audit 1 · look at · release record; only `.dev/` and itself mention it by path; likely keep as history. [NOT RE-READ]
- `docs/testing/v6.5.0/post-release-report.md` (strongest grade: broken reference; audits 1 and 3 agree (both ask for a look))
  - C-1515 · audit 3 · broken reference · `docs/testing/v6.5.0/post-release-report.md:103` · `docs/testing/v6.5.0/post-release-report.md:103` -> `docs/testing/v6.5.0/audit.log` (missing; same Glob) [NOT RE-READ]
  - C-0139 · audit 1 · look at · release record; no outside path mention found; status partial; likely keep as history. [NOT RE-READ]
- `docs/testing/v5.0.0/README.md` (strongest grade: low; only audit 3 names this file)
  - C-1501 · audit 3 · low · FLAG: STALE: add a short banner at the top saying the folder is the 5.0.0 record, that D04, D10, D11 and D13 describe commands removed since, and that 11 guides are still reused by `docs/testing/release/` through `reuse:` lines (so the folder must not be ... [NOT RE-READ]
- `docs/testing/v5.0.0/impact-validation/leandro.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1502 · audit 3 · low · FLAG: MISPLACED: a dated task brief for one person, not a test guide; once issue 354 is confirmed closed, move it to the issue's record folder (for example `.dev/issues/354/`) or delete it, with no references to update. Evidence that settles it: `gh issue` ... [NOT RE-READ]
  - C-0131 · audit 1 · look at · one-person instructions for issue 354; only `.dev/` records mention it; issue state not checked. [NOT RE-READ]
- `docs/testing/v5.0.0/impact-validation/william.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1503 · audit 3 · low · FLAG: MISPLACED: same as `leandro.md`: a dated task brief, to be moved to the issue's record folder or deleted once issue 354 is confirmed closed; the fixture string is historical data and needs no update. Evidence that settles it: the state of issue 354, and ... [NOT RE-READ]
  - C-0132 · audit 1 · look at · same kind of one-off instructions; only outside mention is captured comment data in a test fixture (line 31). [NOT RE-READ]
- `docs/testing/v5.0.0/user/D04-session-memory.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1504 · audit 3 · low · FLAG: STALE: this guide describes things that do not exist: mark it at the top as covering removed commands, and decide whether the surviving part (`/sc:pm` reading `.superclaude/memory/`) needs a current guide, since the v6.4.0 manifest shows none. Evidence ... [NOT RE-READ]
  - C-0133 · audit 1 · look at · tests `/sc:save` and `/sc:load`, whose command files are gone; historical record, listed at v5.0.0/README.md:38 [NOT RE-READ]
- `docs/testing/v5.0.0/user/D10-sprint.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1505 · audit 3 · low · FLAG: STALE: this guide describes a command group that does not exist: either add a "removed in 6.0.0" banner (cheapest, keeps the v5.0.0 record whole) or delete it together with its README row and manifest entries. Evidence that settles it: the owner's rule ... [NOT RE-READ]
  - C-0134 · audit 1 · look at · tests the removed `superclaude sprint` commands; historical record, listed at v5.0.0/README.md:44 [NOT RE-READ]
- `docs/testing/v5.0.0/user/D11-roadmap-tasklist.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1506 · audit 3 · low · FLAG: STALE: this guide describes two command groups that do not exist: same action as D10 (banner or removal together with its README row and manifest entries), and both should be decided together. (full profile: `.claude-audit/pass2/batch-06.md`) [NOT RE-READ]
  - C-0135 · audit 1 · look at · tests removed roadmap and tasklist commands; historical record, listed at v5.0.0/README.md:45 [NOT RE-READ]
- `docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt` (strongest grade: low; only audit 3 names this file)
  - C-1507 · audit 3 · low · FLAG - STALE - a 4,420-line generated log whose only unique content is its last 15 lines. Action: the owner decides whether to replace it with those lines plus a sha256 and update the 6 references. The owner's recorded rule for such files (memory file ... [NOT RE-READ]
- `docs/testing/master-51f0c9a1/audit.log` (strongest grade: look at; only audit 1 names this file)
  - C-0328 · audit 1 · look at · tracked in git but also matched by .gitignore [NOT RE-READ]
- `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md` (strongest grade: look at; only audit 1 names this file)
  - C-0136 · audit 1 · look at · tests removed command-line pipelines; still cited by v6.4.0/user/D13-cleanup-audit-swarm-wizard.md:7 [NOT RE-READ]
- `docs/testing/v6.0.0/audit.log` (strongest grade: look at; only audit 1 names this file)
  - C-0329 · audit 1 · look at · tracked in git but also matched by .gitignore [NOT RE-READ]
- `docs/testing/v6.4.0/README.md` (strongest grade: look at; only audit 1 names this file)
  - C-0137 · audit 1 · look at · folder index for the 6.4.0 record; no file links to it; recommend keeping [NOT RE-READ]
- `docs/testing/v6.4.0/audit.log` (strongest grade: look at; only audit 1 names this file)
  - C-0330 · audit 1 · look at · tracked in git but also matched by .gitignore [NOT RE-READ]
- `docs/testing/` (strongest grade: note; only audit 3 names this file)
  - Re-read (VERIFIED): `.gitignore:86` is `*.log`; three `audit.log` files are tracked (`master-51f0c9a1`, `v6.0.0`, `v6.4.0`).
  - C-1510 · audit 3 · note · `audit.log` · **FLAG 3: `audit.log` is a required record file that git ignores.** `resolve.py:856` and `src/superclaude/skills/sc-post-release-protocol/SKILL.md:114-126,289-332` treat `audit.log` as part of the record; `.gitignore:86` ignores `*.log`. Result: three folders ... [NOT RE-READ]
- `docs/testing/master-51f0c9a1/` (strongest grade: note; only audit 3 names this file)
  - C-1508 · audit 3 · note · **FLAG 1: no retention rule, and two guide generations with no reader.** Paths: `docs/testing/master-51f0c9a1/` (31 files) and the 36 guides under `docs/testing/v6.4.0/{user,sysop}/`. Evidence: 0 outside references to either guide set (search above); 87% ... [NOT RE-READ]
- `docs/testing/release/` (strongest grade: note; only audit 3 names this file)
  - Re-read (VERIFIED): 41 `reuse:` lines in 10 files of `docs/testing/release/` point at `docs/testing/v5.0.0/` (the audit counted 38 lines in 9 files).
  - C-1509 · audit 3 · note · `reuse:` · **FLAG 2: the live release test depends on the oldest folder.** 38 `reuse:` lines in 9 files of `docs/testing/release/` point at 11 guides of `docs/testing/v5.0.0/` (`D03`, `D05`, `D06`, `D07`, `D08`, `D09`, `D12`, `D14`, `D16`, `E01`, `E02`), although ... [NOT RE-READ]
- `docs/testing/v5.0.0/user/D12-reflect.md` (strongest grade: note; only audit 3 names this file)
  - C-1511 · audit 3 · note · `v5.0.0` · **FLAG 4: "history, never edited" is contradicted in `v5.0.0`.** `tests/skills/test_model_alias_policy.py:376-381` fails if `docs/testing/v5.0.0/user/D12-reflect.md` contains `claude-opus-4-8`, and `docs/testing/v5.0.0/user/D07-pr-submit.md:3` carries a ... [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
