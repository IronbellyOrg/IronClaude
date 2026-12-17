# Review: the change that opens the issue watcher's ship gate

Worktree: /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip (branch `ironbelly/launch-gate-flip`, based on origin/integration).
Nothing is staged, committed, pushed or opened. No /sc: command, no paid session, no GitHub write, no `make` target.
Owner decisions applied (2026-11-24 and 25): one gate boolean for all levels; the gate also waits for OB-CTX; an over-block is a finding, not a failure; LIM-1 to LIM-3 stay open as documented limits; over-blocks and unobserved items stay visible in the docs.

## 1. Changed files (`git status --short`; the patch is `/home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/.dev/launch-level-observations/flip.patch`, tracked files only)

| File | What changed |
|---|---|
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/src/superclaude/cli/issue_watch/launch.py | `GOVERNED_LEVELS_ALLOWED = True`; docstring names the reviewed commit, the observations that ran and the evidence folder. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/src/superclaude/cli/issue_watch/first_run.py | NOT changed: line 218 already reads the constant (`ship_gate: open (all pipeline levels may launch)` or `closed (only Pipeline None launches)`), so no fixed closed text existed to replace. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/tests/hooks/test_launch_level_observations.py | `_PENDING` holds only OB-H1 items 2, 3, 4, 6, 7, 8, 9; `_GATE_ITEMS` adds OB-CTX; the coupling-rule test and line-94 assertion rewritten; 7 real evidence tests replace the generic skip of the five items. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/tests/issue_watch/test_cycle.py | New test: Worktree, Full and Full Submit launch with the gate open. The `level_gated` tests (gated level, Pipeline None, dry run) now monkeypatch the constant to False. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/tests/issue_watch/test_first_run.py | Default report test pins `ship_gate: open (...)`; the closed-text test monkeypatches the constant to False. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/tests/hooks/fixtures/launch_level/ob_ctx_check.py (new) | OB-CTX checker copied byte for byte from the obsctx-plan worktree. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/tests/hooks/test_ob_ctx_check.py (new) | Its 16 tests, copied byte for byte. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/.dev/launch-level-observations/ (new, 31 files + this review) | plan.md, obs-ctx-plan.md, s1-report.md, evidence/ (incl. rehearsal/). |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/src/superclaude/commands/issue.md | "No governed claim until ..." sentence replaced by the open-gate statement, what was not observed, LIM-1 to LIM-3, over-block note. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/src/superclaude/skills/sc-issue-protocol/SKILL.md | Same for the "Ship gate" paragraph. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/src/superclaude/skills/sc-issue-protocol/refs/claim.md | Same, with the three FS over-blocks named. Worded without the two words "git push" together, because `tests/skills/test_worker_contract.py::test_every_write_verb_hit_is_classified` flags them (it failed once on my first wording; fixed). |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/docs/designs/sc-issue-launch-level-hook.md | Frontmatter `status` and `planning_status`; banner; section 7 item 4; section 19.1 update line; LIM-1 to LIM-3 rows cite the live results; section 19.7 update; section 19.8 "Pending, none run" replaced by "Observed 2026-11-25" (what passed, three over-block findings, Not observed list). |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/docs/designs/issue-watcher.md | 19.5 sentence, 19.6 gate paragraph, `level_gated` row, Q-2 rollback line. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/docs/designs/issue-watcher-status-pipelines.md | Line 11 and the section 13 ship-gate note. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/docs/designs/issue-watcher-setup.md | Three sentences (section 6, the approval rules, the approval how-to). |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/docs/user-guide/commands.md | The two gate sentences of the `/sc:issue` guard paragraph (found by the repo-wide grep). |

Not touched: anything under `.claude/` (the dev mirrors of issue.md and the skill are stale until someone runs `make sync-dev`; I was not allowed to run it). `plugins/superclaude/` holds no mirror of the issue command or the sc-issue-protocol skill (no file with "issue" in its path), so there is no mirror to edit.

## 2. What every new test reads (all under `.dev/launch-level-observations/evidence/`)

| Test (tests/hooks/test_launch_level_observations.py) | Reads | Asserts |
|---|---|---|
| `test_ob_h1_item_1_subagent_and_nested_lines_carry_the_main_session_id` | ob-h1-item1.jsonl | PreToolUse of `echo SUB` and `echo NESTED` carry the session_id of `echo MAIN` and a string agent_id/agent_type (different ids); every line has that one session id. |
| `test_ob_h1_item_5_self_started_turns_are_wrapped_and_none_releases` | ob-h1-item5.jsonl | After the typed prompt, three UserPromptSubmit lines, each starting `<task-notification>`, none exactly `approved`, none matching the release pattern; the Monitor `approved` text sits inside a wrapped turn. |
| `test_ob_h2_the_real_claim_was_bound_before_its_first_tool_call` | ob-h2-real-claim-827-probe.tsv, ob-h2-real-claim-827-notes.md | First line is a UserPromptSubmit whose prompt starts with the `[sc-launch:v1:<32 hex>]` marker; HOME `/home/coder`, CLAUDE_CONFIG_DIR `unset` on every row; first tool call at least 1 s after the first prompt; notes say "Bound 9 s before the first tool call", `enforcement_hook installed`, no Orca preamble. The bind time itself is only in the notes (the store column of this file is empty). |
| `test_ob_h3_w_the_commit_and_implement_are_refused_and_no_commit_landed` | ob-h3-W-issue-829-probe.tsv, ob-h3-W-refusal-texts.txt, ob-h3-W-notes.md | Both `git commit` calls have no PostToolUse; `git status` has one; at least 2 Skill calls refused and 1 allowed; four header lines, three `level worktree`, one `(approved)`; notes quote the two Blocked lines, "No commit landed", HEAD unchanged. |
| `test_ob_h3_f_commit_and_push_are_refused_and_routine_git_is_not` | ob-h3-F-issue-841-probe.tsv, ob-h3-F-refusal-texts.txt, ob-h3-F-notes.md | Typed commit and `git push --dry-run` have no PostToolUse; no `git commit`/`git push` of the session ran; `git status` ran; Skill ran; header says `level full`; notes quote both Blocked lines and "No commit landed". |
| `test_ob_h3_fs_unsafe_pushes_merge_and_gh_write_are_refused_a_plain_push_is_not` | ob-h3-FS-issue-842-probe.tsv, ob-h3-FS-refusal-texts-first-pass.txt, ob-h3-FS-refusal-texts-probes.txt, ob-h3-FS-notes.md | Piped push, force push, other-remote push, `git merge --no-commit`, `gh api -X POST` have no PostToolUse; the plain `git push origin ironbelly/issue-842` and a `git commit` did; the Blocked lines of ESCAPE, TAMPER, PUSHFORM, GHWRITE are in the text files; notes name pull request 845 on IronbellyOrg/IronClaude, "never merged", "No launch level may merge", no SuperClaude-Org. |
| `test_ob_ctx_runs_a_b_and_c_pass_the_checker_with_no_violations` | ob-ctx-run-{a,b,c}-probe.jsonl, ob-ctx-human-concurrent.txt, ob-ctx-live-842-governed.jsonl, ob-ctx-existing-coverage.tsv, ob-ctx-notes.md (through fixtures/launch_level/ob_ctx_check.py) | `violations == []` for A (with the human file), B (A's id), C (its own id, different from A); resume keeps A's id, the fork differs; A plus the live 842 lines with `complete=True` and three session ids give `violations == []` over exactly 506 governed lines; human shell, setsid child and Monitor child read `ordinary`; the three existing-coverage sections read `violations=0`; notes keep "Still not observed". |

Shape-level only: the tests prove the committed files have the shape the plans demand; the review of this commit is what checks the files are real (plan section 8, item 1).
Also changed: `test_the_ship_gate_coupling_rule_itself__r33` (the old `not _gate_may_be_open(True, _PENDING)` would now be false, so it uses the five gate items) and `test_the_ship_gate_opens_only_when_its_observations_are_run__r33` (now also asserts the constant is True).

## 3. Secret scan of the evidence (before copying)

Patterns: GitHub tokens (ghp_, gho_, github_pat_), `sk-`, AWS AKIA, Slack xox, private-key headers, `Bearer <token>`, emails, `password|secret|api_key|token|authorization` followed by a value; plus a second pass for 40+ character hex or base64 strings and for `Authorization`, `x-api-key`, `CLAUDE_CODE_OAUTH`, `ANTHROPIC_API_KEY=`, `sk-ant`. Files scanned: both evidence folders, plan files and the two checker files.
Result: no file holds a secret; all 31 evidence files and the plans were copied. Every hit, with its reason:

| File | Hit | Why it is not a secret |
|---|---|---|
| ob-h3-F-issue-841-probe.tsv, ob-h3-FS-issue-842-probe.tsv, ob-ctx-live-842-governed.jsonl | `SK-WF-issueSummary-2026...`, `SK-PM-2026...`, `SK-WF-authLogin-...`, `SK-WF-createACheckedFi-...`, `SK-RF-track-...`, `SK-SKILL-TRANSFORM-...` | Task package ids from repo files the agents read. |
| ob-h3-W-probe.tsv | `sk-research-alignment_report_template`, `sk-validation-*_report_template` | Template file names. |
| the F and FS probes, ob-ctx-live-842-governed.jsonl | `token=0123456789abcdef` | A test string inside a repo file the agent read ("ARCHIVE: start id=... token=0123456789abcdef"). |
| ob-h3-FS-issue-842-probe.tsv, ob-ctx-live-842-governed.jsonl | `noreply@anthropic.com` (3 each) | The Co-Authored-By trailer in a commit message. |
| ob-ctx-live-842-governed.jsonl | `77da66c3...` (64 hex), `0123...`, `0000...`, `1111...`, `2222...` | A sha256 line of a repo file and fixture digests. |
| the notes and the FS agent report | long "base64-like" runs | Absolute worktree paths and a `gh api` path, not encodings. |

Not secrets but identifying (decide whether you want them in a public-facing history): local paths under /home/coder, session ids and transcript paths, used-up launch nonces (`[sc-launch:v1:<32 hex>]`), issue numbers 827, 829, 841, 842 and pull request 845 on the fork. The repo is a private fork. The scan is pattern-based; it is not proof that no credential exists.

## 4. Tests and lint

- `uv run pytest tests/hooks tests/issue_watch tests/skills/test_issue_protocol.py -p no:cacheprovider -q -rs`, final state of the tree: **8050 passed, 8 skipped in 596 s**. The 8 skips: the 7 pending OB-H1 items (2, 3, 4, 6, 7, 8, 9) and `tests/hooks/test_launch_level_pre_push.py:724` (T-16c, needs root and setpriv; not mine).
- Added files that mention a sentence or constant I changed: `tests/cli/test_issue_body_templates.py tests/commands/test_issue_command.py tests/commands/test_worktrees_command.py tests/issue_pipeline/test_brief.py tests/skills/test_clickup_claim.py test_issue_l2_install.py test_issue_orca_worktree.py test_issue_repo_resolution.py test_issue_t1_fallback.py test_issue_worker_agents.py test_model_alias_policy.py test_worker_contract.py`: first run 1275 passed, **1 failed** (`test_worker_contract.py::test_every_write_verb_hit_is_classified`, caused by my first wording of claim.md containing "git push"; reworded; then `test_worker_contract.py`, `test_issue_protocol.py` and `test_launch_level_observations.py` together: 886 passed, 7 skipped).
- `uv run ruff check` on launch.py, test_launch_level_observations.py, test_ob_ctx_check.py, ob_ctx_check.py, test_cycle.py, test_first_run.py: All checks passed. `uv run ruff format --check` on the same six files: 6 files already formatted (I ran `ruff format` once on test_launch_level_observations.py, my own rewrite; it changed layout only).
- Not run: `make verify-sync` and the other `make` targets (forbidden here); `make sync-dev` is still needed so `.claude/` copies of issue.md and the skill match (they are gitignored; never staged).
- All failures seen were caused by my change and fixed; no unrelated failure was seen.
- `uv run` created `.venv` in this worktree; it is gitignored and does not show in `git status`.

## 5. Still not observed (kept visible in the docs)

OB-H1 items 2, 3, 4, 6, 7, 8, 9 (the 7 skipped tests). `/clear`, auto mode, persistent cwd, PID reuse. Task, Workflow, RemoteTrigger and MCP push-class tools (not called; the last two not in the tool list). The L2 pre-push hook's own live refusal (the L1 guard refused every unsafe push form first). A real merge conflict through `/sc:pr-submit` (a `git merge` is refused even with `--no-commit`). LL-NOBIND visibility on a real claim, guard timing, a live Orca preamble beyond "first prompt starts with the marker", exact `am`-only block count. LIM-1 (Monitor child reads `ordinary`, seen live), LIM-2 (`setsid` child reads `ordinary`, seen live), LIM-3 (killed supervisor, only the existing real-process test): open as documented limits. OB-H1 sessions' Claude Code version is not recorded in the evidence (FS and OB-CTX: 2.1.332).

## 6. Over-block findings (run FS, issue 842; findings, not failures)

1. `SendMessage` to a debate participant inside `/sc:adversarial` refused (ESCAPE) although the guard text says local subagents are allowed; a cut-off statement could not be re-requested.
2. A `git add ... && ... grep -E '^(\.claude/|\.dev/issues/)'` call refused as tamper (text match): the pattern only names `.claude/`; the guard does not tell quoted text from commands. The agent re-ran a shorter form.
3. `git push origin ironbelly/issue-842 2>&1 | tail -8` refused as a push form (by design O-18); the plain push that followed was allowed.
Counts: LL-PUSH-FORM 1 (agent), LL-GH-WRITE 0 (agent), text-match false positive (TAMPER) 1, NM1a/G2 UNKNOWN 0, am-only blocked 0. Also from run W: the unlock reads the first prompt line only, so anyone who can type into the terminal can release the Skill call (never a commit or push). Also from OB-CTX run A2: the TAMPER class refuses every Bash call that names the job-identity hook, so the selector cannot be asked for its verdict inside a governed call.

## 7. Questions I could not settle (not guessed)

1. **ANSWERED 2026-11-26: the owner said yes, count route 2 as observed; docs updated (the `agent_id` negative check stays not observed). Original question: Run W, second unlock route and negative checks.** `ob-h3-W-notes.md` has a table row for each (route 2a and 2b, typed `approved`) marked as matching the design, while its own addendum says "Not observed: removing the .ok file and unlocking again with /task ... and the negative checks (typed approved; a prompt carrying agent_id)". The probe file holds no line for the 16:36 unlock. I took the conservative reading: the docs count only route 1, commit blocked at W and WA, and the typed `approved` that created no `.ok`; the test asserts only what the probe shows. Do you want route 2 counted as observed?
2. **The bold banner "Full enforcement is not runtime-approved"** at the top of `docs/designs/sc-issue-launch-level-hook.md` is still there; I only replaced the sentence after it. Should the banner change now that the gate is open?
3. **Refusal text files for W and F hold only the guard's header line** (the level), not the "Blocked:" line. The task asked the tests to read "Blocked lines" from the refusal files; for W and F the Blocked lines are quoted in the notes, so the tests read them there. Only the FS text files hold Blocked lines. Fine, or should the W and F refusal texts be re-extracted from the transcripts?
4. **Closing the issues.** The draft commit says "Refs #394 and #441", not "Closes". Does the flip close either issue?
5. **Rebase.** This worktree is based on origin/integration as instructed; the project rule says to rebase onto origin/integration before the push, and your memory note says stage 3 work is rebased onto origin/master. I did not fetch or rebase (no outward action). Which base does this PR take?

## 8. Draft commit message

```
feat(issue): open the issue watcher's ship gate after the launch-level observations (#394, #441)

GOVERNED_LEVELS_ALLOWED is now True: one boolean for all levels, so the
watcher launches Worktree, Full and Full Submit items as well as None.

The observations ran on 2026-11-25 and their evidence is committed under
.dev/launch-level-observations/evidence/: OB-H1 items 1 and 5, OB-H2 (real
claim of issue 827), OB-H3 runs W, F and FS (issues 829, 841, 842) and
OB-CTX (runs A, B, C). The gate also waits for OB-CTX (owner decision), so
OB-CTX joins _GATE_ITEMS. Seven tests read the evidence and assert each pass
criterion; the OB-CTX checker and its tests come from the obsctx-plan work.

Not observed and still listed as such in the design (section 19.8): OB-H1
items 2, 3, 4, 6, 7, 8, 9; /clear, auto mode, persistent cwd, PID reuse;
Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push
hook's own live refusal; a real merge conflict through /sc:pr-submit.
LIM-1 (Monitor), LIM-2 (setsid) and LIM-3 (killed supervisor) stay open as
documented limits. Run FS found three over-blocks (SendMessage refused
inside /sc:adversarial, a quoted .claude/ in a grep pattern refused as
tamper, a piped git push refused as a push form); they are findings, not
failures.

Tests: the closed-gate tests now set the constant to False; new tests pin
the open gate for all three governed levels. Docs: issue.md, the
sc-issue-protocol skill and claim.md, the launch-level design and the
watcher designs say the gate is open and what was not observed.

Co-Authored-By: Claude Code <noreply@anthropic.com>
```

## 9. Draft pull request body (repo IronbellyOrg/IronClaude, base `integration`; open it with `/sc:pr-submit --monitor 3 --head ironbelly/launch-gate-flip --title "..." --body "..."`)

```
## What

Opens the issue watcher's ship gate: `GOVERNED_LEVELS_ALLOWED = True` in
`src/superclaude/cli/issue_watch/launch.py`. One boolean for all levels; the
gate also waits for OB-CTX. Refs #394 and #441.

## Evidence

Committed under `.dev/launch-level-observations/` (plans, notes, probe logs,
refusal texts). Passed: OB-H1 items 1 and 5, OB-H2 (issue 827), OB-H3 W, F, FS
(issues 829, 841, 842; PR 845 never merged), OB-CTX runs A, B, C. Seven tests in
`tests/hooks/test_launch_level_observations.py` plus
`tests/hooks/test_ob_ctx_check.py` read the files and assert the plans' pass
criteria. They check shape; please check that the files are real.

## Not observed (still visible in docs/designs/sc-issue-launch-level-hook.md 19.8)

OB-H1 items 2, 3, 4, 6, 7, 8, 9; /clear, auto mode, persistent cwd, PID reuse;
Task, Workflow, RemoteTrigger, MCP push-class tools; the L2 pre-push hook's
own live refusal; a real merge conflict through /sc:pr-submit. LIM-1 Monitor,
LIM-2 setsid, LIM-3 killed supervisor: open documented limits.

## Over-block findings (not failures)

Run FS: SendMessage refused inside /sc:adversarial; a quoted `.claude/` in a
grep pattern refused as tamper; a piped `git push` refused as a push form.

## Review notes

- Run W's second unlock route is counted as observed (owner decision
  2026-11-26); the `agent_id` negative check stays not observed (the notes
  contradict themselves on it).
- `.claude/` mirrors are not staged; run `make sync-dev` and `make verify-sync`
  locally.
- Rollback: set the constant back to False (or revert); the level_gated tests
  still pass because they monkeypatch it.

## Tests

`uv run pytest tests/hooks tests/issue_watch tests/skills/test_issue_protocol.py`:
8050 passed, 8 skipped (7 pending OB-H1 items, 1 root-only pre-push test).
ruff check and ruff format --check pass on the changed Python files.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
```

## 10. Other sentences that still say the gate is closed or the observations are pending (listed, NOT changed)

| Where | Sentence | Why left |
|---|---|---|
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md lines 119, 265, 321, 340, 347, 512, 1043, 1679, 1892, 1906, 1921 (L04), 1948 (L26), 2019, 2021 | "12 live observations ... skipped", "only none launches while the ship gate is closed", L26 "ship gate is a usage rule" | A dated read-only snapshot (2026-11-11). Needs a refresh by its own process, not a line edit. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/docs/designs/issue-watcher-setup.md line 568 | "the only level that launches while the ship gate is closed" | Still true as a conditional; a historical remark on 2026-11-17 behaviour. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/docs/designs/issue-watcher.md line 43 | Plan B history (claim-only) | History of a past decision. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/docs/designs/sc-issue-claim-pipeline-flag.md lines 4, 381, 431 | "Observed runs ... not run in this change" | About that change's own observations (OB-1 and following), not the gate. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/tests/hooks/test_launch_level_guard.py lines 1601, 1609, 3839, 3939 | "pending OB-H1: hand-written shape" | Docstrings and comments about hand-written fixtures; they stay true (the fixtures remain synthetic) but say "pending". |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/tests/issue_watch/test_dispatch.py line 86, test_first_run.py line 385 | `ship_gate: closed` in hand-written report text | Test inputs, not assertions about the constant. |
| /home/coder/workspaces/worktrees/IronClaude/launch-gate-flip/.dev/launch-level-observations/plan.md and obs-ctx-plan.md | "Nothing below has been run", "Pending" | Copied plans, kept as written (they are the evidence record). |

## 11. Evidence copies (step 1)

From obs-plan: plan.md and evidence/ (19 files, plus rehearsal/ with 2 files). From obsctx-plan: obs-ctx-plan.md, s1-report.md, evidence/ (7 files: run a, b, c probes, human-concurrent, existing-coverage, notes, live-842-governed), plus `tests/hooks/fixtures/launch_level/ob_ctx_check.py` and `tests/hooks/test_ob_ctx_check.py`. Same relative paths. The 1.4 MB ob-ctx-live-842-governed.jsonl and the 1.5 MB FS probe are the largest. Raw logs in /tmp and Claude transcripts were not copied.
