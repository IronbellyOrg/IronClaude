**Priority:** Medium

## In plain words

Background: The package behind `/sc:pr-submit` and its skill scripts have four medium and 25 low defects, and five captured review files under `tests/pr_submit/fixtures/` that no test loads. Three audits of the code base found this; they changed no source file.

What each answer does: No answer needed. A worker can plan and do this work from the steps below.

Risks: if nothing is done, this stays true: four medium defects in the pull request submit tooling (a lock gate that refuses any repository under a folder named `src`, a finish gate that lets conflict markers through) with workarounds. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The package behind `/sc:pr-submit` and its skill scripts have four medium and 25 low defects, and five captured review files under `tests/pr_submit/fixtures/` that no test loads. **Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: four medium defects in the pull request submit tooling (a lock gate that refuses any repository under a folder named `src`, a finish gate that lets conflict markers through) with workarounds.

**Decisions: 0 open.** N/A: no open decision

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Each finding in the list is fixed or has a recorded reason why not.
- G2: Unread test data is connected to a test or removed after a reference search.
- N1: Do not change the review monitor's round limits.
- N2: Do not add support for non-Python repositories here (issue 1247).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `tests/pr_submit/fixtures/rereview-then-decline.json` is named only in a comment. | VERIFIED | `git grep -n 'rereview-then-decline' -- tests src` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: 28 code review findings (4 medium) and 5 cleanup items; about 1 to 2 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Fix `pr_submit/conflicts.py:251`, `contract_setup/lockgate.py:192` and `skills/sc-pr-submit-protocol/scripts/finish-merge.sh:285`, each with a test.
  - Step 2: Rewrite the three gate tests at `tests/pr_submit/test_gate_helper_differentials.py:535` so they call the real helper.
  - Step 3: For each unread file under `tests/pr_submit/fixtures/`: load it in the test its comment plans, or remove it.
  - Step 4: Fix the low findings.

## Test plan

- Run before and after the change: `uv run pytest tests/pr_submit -q`.
- Run before and after the change: `make sync-dev && make verify-sync`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/pr_submit/**`, `src/superclaude/skills/sc-pr-submit-protocol/**`, `tests/pr_submit/**`; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/12-pr-submit.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/12-pr-submit.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1576 and #1247 open (pr-submit features and a bug).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/pr_submit -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] Tests, lint and sync pass: `uv run pytest tests/pr_submit -q`, `make sync-dev && make verify-sync`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `git grep -n 'rereview-then-decline' -- tests src`: must still show fact F1.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change the review monitor's round limits. Do not add support for non-Python repositories here (issue 1247).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** All findings here except the unread fixture.

## Findings

39 statements about 25 files or subjects (audit 1, the cleanup audit of 2026-12-23: 5; audit 2, the code review of 2026-12-25: 29; audit 3, the three-pass cleanup audit of 2026-12-25: 5). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/12-pr-submit.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/12-pr-submit.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `tests/pr_submit/fixtures/rereview-then-decline.json` (strongest grade: delete candidate; audits 1 and 3 disagree: audit 1 says delete, audit 3 says look at)
  - Re-read (VERIFIED): One hit, a comment at `tests/pr_submit/test_loop_guard.py:190` that names the scenario; no test loads the file.
  - C-0008 · audit 1 · delete candidate · never loaded; scenario tested inline at test_auggie_fallback.py:73; dynamic loads checked (grep outside .dev: 0 references, pattern: "rereview-then-decline\.json") [VERIFIED]
  - C-1568 · audit 3 · low · FLAG: STALE: unused fixture duplicated by an inline test. Action: delete it, or make `test_t1113_decline_at_s5_retrigger_poll_routes_to_fallback` load it with `load_fixture("rereview-then-decline.json")`. Evidence that would settle it: `uv run pytest` ... [NOT RE-READ]
- `src/superclaude/pr_submit/conflicts.py` (strongest grade: medium; only audit 2 names this file)
  - C-0705 · audit 2 · medium · `src/superclaude/pr_submit/conflicts.py:251` · Lock trust gate checks only the root pyproject and path sources, not workspace members or direct file references Evidence: `sources = uv.get("sources", {}) if isinstance(uv, dict) else None` [NOT RE-READ]
  - C-0761 · audit 2 · low · `src/superclaude/pr_submit/conflicts.py:935` · conflict_action can raise although it is documented as never raising Evidence: `if echoed and plan_reason not in _ECHO_PLAN_REASONS[plan_tier]:` [NOT RE-READ]
  - C-0872 · audit 2 · low · Constants and helpers repeated across pr_submit modules, kept equal only by tests [NOT RE-READ]
- `src/superclaude/pr_submit/contract_setup/lockgate.py` (strongest grade: medium; only audit 2 names this file)
  - C-0706 · audit 2 · medium · `src/superclaude/pr_submit/contract_setup/lockgate.py:192` · Lock write is refused whenever the repository sits under any directory named src Evidence: `forbidden = ".claude" in resolved.parts or "src" in resolved.parts` [NOT RE-READ]
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh` (strongest grade: medium; only audit 2 names this file)
  - C-0732 · audit 2 · medium · `src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh:285` · Finish gate lets a conflicted file with conflict markers through when the manifest leaves it out Evidence: `git diff --cached --name-only --no-renames --ignore-submodules=none -z "$MT_OID" \` [NOT RE-READ]
- `tests/pr_submit/fixtures/review-clean.json` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1546 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: the planned swap from inline data to this file never happened, so the file is unused data. A developer should either switch the tests at :49-66 to `load_fixture("review-clean.json")`, or delete the four `review-*.json` files and the ... [NOT RE-READ]
  - C-0313 · audit 1 · look at · never loaded; only comments (test_detection_contract.py:51) plan a later swap from inline data. [NOT RE-READ]
- `tests/pr_submit/fixtures/review-interleaved.json` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1547 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: unused data from the unfinished swap; wire it into the test at :321 or delete it with the other three and the comments. (full profile: `.claude-audit/pass2/batch-18.md`) [NOT RE-READ]
  - C-0314 · audit 1 · look at · never loaded; only a planned-swap comment (test_detection_contract.py:321). [NOT RE-READ]
- `tests/pr_submit/fixtures/review-non-augment.json` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1548 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: unused data from the unfinished swap; wire it into the test at :292 or delete it with the other three. (full profile: `.claude-audit/pass2/batch-18.md`) [NOT RE-READ]
  - C-0315 · audit 1 · look at · never loaded; only a planned-swap comment (test_detection_contract.py:292). [NOT RE-READ]
- `tests/pr_submit/fixtures/review-with-findings.json` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1549 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: unused data from the unfinished swap; wire it into the test at :71 or delete it with the other three. (full profile: `.claude-audit/pass2/batch-18.md`) [NOT RE-READ]
  - C-0316 · audit 1 · look at · never loaded; only a planned-swap comment (test_detection_contract.py:71). [NOT RE-READ]
- `tests/pr_submit/test_gate_helper_differentials.py` (strongest grade: medium; only audit 2 names this file)
  - C-1037 · audit 2 · medium · `tests/pr_submit/test_gate_helper_differentials.py:535` · Three 'differential' gate tests call the stand-in they just installed, so they check the test's own fake and not the product Evidence: `assert diagnosis_mod._stale_blockers(data, None, None, "bbb") == []` [NOT RE-READ]
- `src/superclaude/pr_submit/ci.py` (strongest grade: low; only audit 2 names this file)
  - C-0759 · audit 2 · low · `src/superclaude/pr_submit/ci.py:19` · CI log parser only recognises paths under src/ or tests/ Evidence: `_RUFF_LINE = re.compile(r"(?P<path>(?:src|tests)/\S+\.py):(?P<line>\d+):\d+:\s+\S+")` [NOT RE-READ]
  - C-0760 · audit 2 · low · `src/superclaude/pr_submit/ci.py:55` · CI classifier reports clean for checks it does not understand Evidence: `return STATE_CLEAN` [NOT RE-READ]
- `src/superclaude/pr_submit/contract_setup/candidate.py` (strongest grade: low; only audit 2 names this file)
  - C-0762 · audit 2 · low · `src/superclaude/pr_submit/contract_setup/candidate.py:325` · Expected-result guess reads the word 'issue' in a clean review as findings Evidence: `if _has_augmented_body(evidence, "finding") or _has_augmented_body(` [NOT RE-READ]
- `src/superclaude/pr_submit/contract_setup/diagnosis.py` (strongest grade: low; only audit 2 names this file)
  - C-0763 · audit 2 · low · `src/superclaude/pr_submit/contract_setup/diagnosis.py:357` · Readiness diagnosis treats a validation report without a hash, repo or PR as fresh Evidence: `if report_hash and report_hash != evidence_sha256:` [NOT RE-READ]
- `src/superclaude/pr_submit/contract_setup/validation.py` (strongest grade: low; only audit 2 names this file)
  - C-0764 · audit 2 · low · `src/superclaude/pr_submit/contract_setup/validation.py:180` · Three validation checks can never fail Evidence: `True,` [NOT RE-READ]
- `src/superclaude/pr_submit/contract_setup/writer.py` (strongest grade: low; only audit 2 names this file)
  - C-0765 · audit 2 · low · `src/superclaude/pr_submit/contract_setup/writer.py:119` · Report destination check accepts any path that merely contains the three folder names Evidence: `if ".dev" not in parts or "pr-monitor" not in parts or "probes" not in parts:` [NOT RE-READ]
- `src/superclaude/pr_submit/fsm.py` (strongest grade: low; only audit 2 names this file)
  - C-0766 · audit 2 · low · `src/superclaude/pr_submit/fsm.py:169` · --timeout has no lower bound and can pull the silence timeout under its own minimum Evidence: `silence_timeout=min(ns.silence_timeout, ns.timeout),` [NOT RE-READ]
  - C-0767 · audit 2 · low · `src/superclaude/pr_submit/fsm.py:562` · Validation gates accept any truthy value as green Evidence: `if not results.get(gate):` [NOT RE-READ]
  - C-0768 · audit 2 · low · `src/superclaude/pr_submit/fsm.py:609` · origin_ok accepts a different repository whose name starts with the target name plus a dot Evidence: `if rest == "" or rest.startswith("."):` [NOT RE-READ]
  - C-0769 · audit 2 · low · `src/superclaude/pr_submit/fsm.py:793` · is_cross_cutting counts tests/ as a second package, so a fix plus its test always escalates Evidence: `elif len(parts) >= 2:` [NOT RE-READ]
- `src/superclaude/pr_submit/recovery.py` (strongest grade: low; only audit 2 names this file)
  - C-0770 · audit 2 · low · `src/superclaude/pr_submit/recovery.py:65` · recovery.resume given a folder always reads monitor-run-0.jsonl and creates the folder Evidence: `rl = RunLog(pr_number, output_dir)` [NOT RE-READ]
  - C-0771 · audit 2 · low · `src/superclaude/pr_submit/recovery.py:90` · Crash-window detection ignores event order, so a crash during a re-driven push is never detected Evidence: `if key not in finalized: return ev` [NOT RE-READ]
- `src/superclaude/pr_submit/run_log.py` (strongest grade: low; only audit 2 names this file)
  - C-0772 · audit 2 · low · `src/superclaude/pr_submit/run_log.py:75` · Run-log redaction misses secrets stored under a named key and inside tuples Evidence: `return {k: _redact(v) for k, v in value.items()}` [NOT RE-READ]
  - C-0773 · audit 2 · low · `src/superclaude/pr_submit/run_log.py:131` · A caller-supplied event_id or schema_version overrides the log's own values Evidence: `**_redact(event),` [NOT RE-READ]
  - C-0774 · audit 2 · low · `src/superclaude/pr_submit/run_log.py:401` · Each idempotency check re-reads and re-folds the whole run log Evidence: `state = self.rebuild_state()` [NOT RE-READ]
- `src/superclaude/skills/sc-pr-submit-protocol/refs/troubleshoot-dispatch.md` (strongest grade: low; only audit 2 names this file)
  - C-0943 · audit 2 · low · `src/superclaude/skills/sc-pr-submit-protocol/refs/troubleshoot-dispatch.md:55` · A pr-submit ref cites line numbers in the troubleshoot skill that now point at unrelated text Evidence: `'sc-troubleshoot-protocol/SKILL.md:445-448', 'refs/remediation-handoff.md:78-92'). ...` [NOT RE-READ]
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` (strongest grade: low; only audit 2 names this file)
  - C-0831 · audit 2 · low · `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:36` · CI poller does not check --pr, so a bad value ends without the promised JSON line Evidence: `--pr) PR="${2:-}"; shift 2 ;;` [NOT RE-READ]
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh` (strongest grade: low; only audit 2 names this file)
  - C-0832 · audit 2 · low · `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh:140` · The merge probe can read a stale base when origin's fetch rule does not cover the base branch Evidence: `if ! git_blocking fetch --no-tags origin "$BASE" >/dev/null 2>"$TMP/fetch.err"; then` [NOT RE-READ]
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/reply-resolve-thread.sh` (strongest grade: low; only audit 2 names this file)
  - C-0833 · audit 2 · low · `src/superclaude/skills/sc-pr-submit-protocol/scripts/reply-resolve-thread.sh:131` · A retry after a failed resolve posts the reply a second time Evidence: `gh api --method POST "repos/${REPO}/pulls/${PR}/comments/${COMMENT_ID}/replies" \` [NOT RE-READ]
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/retrigger-review.sh` (strongest grade: low; only audit 2 names this file)
  - C-0834 · audit 2 · low · `src/superclaude/skills/sc-pr-submit-protocol/scripts/retrigger-review.sh:50` · Review scripts fall back to gh's default repository, which for a fork can be the parent Evidence: `[ -n "$REPO" ] || REPO="$(gh repo view --json nameWithOwner -q .nameWithOwner ...` [NOT RE-READ]
- `tests/pr_submit/test_edge_cases.py` (strongest grade: low; only audit 2 names this file)
  - C-1064 · audit 2 · low · `tests/pr_submit/test_edge_cases.py:267` · Edge case 16 test claims the missing base branch halt is documented but passes on the word 'behind' anywhere in the skill Evidence: `assert "Wrong origin" in text or "behind" in text or "wrong-owner" in text` [NOT RE-READ]
- `tests/pr_submit/test_monitor_arm.py` (strongest grade: low; only audit 2 names this file)
  - C-1065 · audit 2 · low · `tests/pr_submit/test_monitor_arm.py:46` · Test named for session close and resume neither closes a session nor resumes one Evidence: `def test_t230_session_close_midpoll_is_resumable():` [NOT RE-READ]
- `src/superclaude/pr_submit/severity_router.py` (strongest grade: nit; only audit 2 names this file)
  - C-0848 · audit 2 · nit · `src/superclaude/pr_submit/severity_router.py:219` · Unreachable invariant guard in the severity router Evidence: `if decision == "--depth quick --fix":` [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
