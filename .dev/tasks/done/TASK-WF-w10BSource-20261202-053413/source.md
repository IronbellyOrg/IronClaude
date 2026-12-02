# W10b source: the live-test record with permission modes, and the dropped second-approver gate (issue 818)

Status: planning input only. Owner go in chat: 2026-12-01 21:13 ("proceed with the 2 follow-up items now"). Docs only. No code, no refusal, no flag. No commit, no push. Do not stage `.dev/issues/`.

## 1. What to build

One new file, `docs/designs/issue-watcher-live-test.md`, the place that `docs/designs/issue-watcher-setup.md` section 14.1.2 names ("a table in `docs/designs/issue-watcher-live-test.md`"). It holds:

1. A short header: what the file is, that it is a partial record written from read-only observation on 2026-12-01, and that the live test (section 14.1) has NOT been run, so the section 8.5 and 14.2 gates are still closed.
2. The permission-mode table with the seven fields of section 14.1.2: session kind; session id or association; timestamp with timezone; launch method (`hand` or `poll`); evidence reference; acceptance reference; verdict.
3. A section "What was read and how" (read-only, argv only, no environment read, no secret printed).
4. A section "Launch code that sets the argv" (facts only, not a verdict source).
5. A section "Second-approver gate: dropped by owner decision" with the evidence.
6. A section "Not observed" listing every UNVERIFIED row and what would observe it.

The file must not claim the live test passed and must not set `enabled` or edit any gate text.

## 2. Verdict rule (copy from runbook section 14.1.2, do not weaken)

Verdict is exactly one of `bypass (at launch)`, `default`, `other: <mode>`, `conflict`, `unobserved`. `bypass (at launch)` needs the exact token `--dangerously-skip-permissions` or the pair `--permission-mode bypassPermissions` on the argv of the live `claude` process of THAT session kind, or an in-session indicator. Never take a verdict from a missing flag, a `mode=` item in the session-context envelope, the hook fallback to `default`, an environment value, the ccsession or Orca source, the launch receipt, or absent prompts. `--allow-dangerously-skip-permissions` is not bypass. Never read the process environment. A row for one kind never covers another kind. The session id is "unavailable" unless an association is demonstrated; never infer it from timing.

## 3. Observations made read-only on 2026-12-01 (UTC), around 21:14 to 21:17

Tool versions: Orca CLI 1.4.245-aidev02.5fa1a6608658; Claude Code 2.1.333 (`claude --version`).

Method: `pgrep -x claude`, then `ps -o args= -p <pid>`, counting the exact tokens `--dangerously-skip-permissions` and the other mode tokens; only the counts were kept. No environment was read. `orca terminal list --json` gave terminal handle, worktree path and title only; it has no process id, so no process is tied to a terminal.

Result: 25 live `claude` processes. Every one carries `--dangerously-skip-permissions` (once on 17 of them, twice on 8). None carries `--permission-mode`, `--allow-dangerously-skip-permissions`, `acceptEdits`, `plan`, `bypassPermissions` or `dontAsk`.

| worktree folder (cwd leaf) | processes | start times (UTC, 2026-12-01) | token count per process |
|---|---|---|---|
| Coordinator (IronClaude) | 16 | 12 at 18:20:49 to 18:20:55; 4 at 18:25:03, 18:25:43, 18:26:23, 18:27:00 | 1 on the 12, 2 on the 4 |
| Ironeye | 1 | 19:23:16 | 1 |
| issue-549-rpanel | 1 | 18:21:24 | 1 |
| issue-790 | 2 | 18:24:48; 21:12:34 | 2; 1 |
| issue-816 | 1 | 18:22:41 | 2 |
| issue-818 | 2 | 21:14:04 (this planning session, pid 2115209); 21:14:59 | 2; 1 |
| issue-890 | 2 | 21:10:00; 21:11:17 | 1; 2 |

(The 25 processes counted: 16 + 1 + 1 + 2 + 1 + 2 + 2. Folder names are cwd only; they do not prove a session kind. The directory name `Coordinator` is a worktree name, not proof of the `COORD-<RepoName>` kind.)

Claim marker search: no live `claude` argv holds `[sc-launch:v1:` or "launch-prompt.md and follow it". So no live process can be shown to be the session started by `orca agent launch` in the claim step. `orca terminal list` shows three terminals whose title carries `sc-launch-v1` (worktrees issue-790, issue-818, issue-890, started 2026-12-01 05:25 to 08:27 UTC by their titles), but the claude process of those launches was not read when it started and no process is tied to a terminal now.

Worker kind: no live process was shown to be a `worker-start` session. The only worker observation is the 2026-11-17 one cited from `docs/designs/issue-pipeline-fu1.md` section 6, line a (line 152 of that file at the merge of PR 1027): argv `claude --dangerously-skip-permissions --allowedTools=Grep --settings {...}`, `CCSESSION_PERMISSIONS` and `CC_CLAUDE_FLAGS` not set, Orca 1.4.245-aidev02.9cfecdd30b2a, throwaway issue 452. The acceptance for that kind is the owner's quote at line 18 of the same file (plan-writing worker, permission checks off, no launch-level guard, test issue only) and the 2026-11-14 quote ("Yes, first test session runs with permission checks off", runbook section 14.2).

Oddity to record, not to explain: eight processes carry the token twice. This is consistent with a second source adding the same flag, but the cause was not read (that would need the ccsession or Orca source, which is not an acceptable verdict source), so the cause is UNVERIFIED.

## 4. Launch code facts (mechanism, not verdict source)

- `src/superclaude/cli/issue_watch/launch.py`, `launch_argv` (lines 145 to 166): returns exactly 12 elements `[orca, agent, launch, --agent, ORCA_AGENT, --worktree, path:<worktree>, --surface, terminal, --prompt, <prompt>, --json]`. No permission flag. `retry_argv` (lines 169 to 182) inserts `--retry-launch <id>` and is 14 elements. The poll launch uses this argv, so the poll-launched mode comes from Orca's Claude command, its environment, `CC_CLAUDE_FLAGS` and Claude Code settings, as runbook section 14.2 says.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, lines 2012 to 2016: the claim launcher builds `orca agent launch --agent claude --worktree path:<wt> --surface terminal --prompt "[sc-launch:v1:<nonce>] Read .dev/issues/<N>/launch-prompt.md and follow it." --json`. No permission flag. It then checks that the terminal screen shows ccsession text (`behind_ccsession`, warning `W-LAUNCH-NOT-CCSESSION`).

## 5. Rows to write

| # | kind | method | verdict | basis |
|---|---|---|---|---|
| 1 | worker | hand | `bypass (at launch)` | cited row of 2026-11-17 (section 3), acceptance ref fu1 line 18 |
| 2 | claim | hand | `unobserved` | tried: section 3 claim marker search and terminal list; would observe: within seconds of a hand launch `ps -o args= -p <pid>` of the new claude, tied to the launch reply's terminal handle |
| 3 | claim | poll | `unobserved` | cannot exist before `enabled` is `true`; first real cycle |
| 4 | coordinator | hand | `unobserved` | 16 live processes in the Coordinator worktree carry the token, but nothing ties any of them to `COORD-<RepoName>` or to a launch by the test; would observe: the argv of the process whose terminal title is `COORD-IronClaude-...`, tied by a demonstrated process-to-terminal link (for example the Orca terminal record carrying a pid, or `ps` read at the moment of `orca orchestration` start) |

Plus a separate table "Context observations (not live-test rows)": the section 3 table, labelled as argv facts of live processes whose session kind is not demonstrated. The context table must not be used as a verdict for any kind.

Section 14.2 rule: before `enabled` becomes true each kind needs a `hand` row of `default`, or of `bypass (at launch)` / `other` with the owner's acceptance for that kind. Row 2 and row 4 are `unobserved`, so they give no pass. State this plainly.

## 6. Item 2: the second-approver gate

State in the record: the gate is dropped by the owner's decision of 2026-12-01 (no block, no flag, no refusal code). Evidence:
- Merged pull request 1027 on 2026-12-01 21:11:31Z, merge commit 51fc627 (the branch holds commit 0422b11d1, which reads "drops the FU-6 second-approver gate and re-keys FU-6 to #722"); its body: "The second-approver rule is dropped as a gate (owner decision 2026-12-01): no block, no flag."
- `docs/designs/issue-watcher-setup.md` section 15.1 row R19 (proposed, awaits the owner's acceptance): "An approval is trusted by login only: while the owner and the AI helpers share one login (#722) the watcher cannot tell a person's approval from an agent's, whatever the number of approvers (#753)".
- Section 15.3 row FU-6 now reads "Per-actor permission checks in the launched session | After #722 gives agents their own login".
- The owner's own words are in chat (2026-12-01); the record cites the PR, not a file the owner wrote.
Build NO refusal, flag or check code. R19 stays "proposed, awaits acceptance"; do not mark it accepted.

## 7. What issue 818's text still says that conflicts (to list in the final report, not to edit)

The issue body (read 2026-12-01 via `gh issue view 818`):
1. "What to build": "block a second approver until per-actor permission checks exist" conflicts with the drop (no block).
2. "Done when": "adding a second approver is refused or flagged until a check exists" conflicts (no refusal, no flag).
3. "Research and debate results": S11-F17 quotes SETUP section 14.2: "Do not add a second approver before FU-6." That sentence is no longer in `docs/designs/issue-watcher-setup.md` after PR 1027 (grep of "second approver" on 2026-12-01 21:15 UTC finds only R19 and FU-6 rows).
4. "Watch out": S11-F17 says the plan keeps the approver list so a second approver stays possible, and cites D01 "an allowed approver" (`DECISIONS.md:152`): consistent with the drop, but its framing as a problem to block is outdated.
5. "Done when" also says "the S17 record names the observed permission mode": the S17 record does not exist (accuracy check of 2026-12-01 said so); the real place is `docs/designs/issue-watcher-live-test.md` (section 14.1.2). "state it in the go/no-go record" has the same problem.
6. "What to build" says "the session the poll launches during the live test": the live test must not run a poll launch (runbook 14.1); the poll row stays `unobserved` until the first real cycle.
The coordinator should ask the owner to amend items 1, 2 and 5 and 6 on the issue (or to record "dropped" for the second-approver half, which the issue's own "Done when" allows: "or the owner records in chat that it is dropped").

## 8. Acceptance for the later implementation

- The new file exists, every row in section 5 is present with all seven fields, every `unobserved` row says what was tried and what would observe it.
- No secret, token value, environment value, login name beyond what the repo already publishes, or `--settings` JSON content is printed in the file.
- Every quoted token, line number and version in the file matches a live re-read at write time.
- `grep -n "live-test" docs/designs/issue-watcher-setup.md` links still resolve; no other doc is changed except an optional one-line pointer if a plan task shows one is required.
- `uv run pytest tests/issue_watch/ -q` and `make verify-sync` still pass (no code touched).
- The file's header says plainly: the live test has not run and the gates stay closed.

## Revision 1 (regenerated 2026-12-02 after review of TASK-WF-w10BSource-20261201-211753)

The first plan failed review with 4 Blocking, 5 Medium and 3 Note findings (review folder `.dev/reflect/pre-w10bsource-20261201212013/`, merged verdict `adversarial/merged-verdict.md`). This section is part of the source. It overrides section 3 to 8 above where they differ.

### Blocking findings the new plan must fix

- M1 (Decision). Section 3 and section 5 call `docs/designs/issue-pipeline-fu1.md` line 18 "the owner's quote". Line 18 is the sentence the owner is told to send, with `#<N>` still in it. Lines 150, 152 and 163 of that file record only that the acceptance "is given in chat" and that the steps were run on the owner's instruction; none records the acceptance sentence. The worker row's acceptance reference must therefore say "none recorded" and explain this, so the worker row gives no section 14.2 mode pass. The acceptance check must test that wording against lines 16 to 18, 150, 152 and 163.
- M2 (Safety). The plan forbids printing the `--settings` JSON but section 3 uses the raw `ps -o args= -p <pid>`, which prints it. Every read of a process argv must be filtered inside the same command so that only counts and non-secret fields reach the output. The plan must give the exact filtered commands and forbid any raw argv print or storage. Whether a secret could appear at write time stays unknown to the plan, so the filter, not an assumption, is the control.
- M3 (Decision). `grep -c "dangerously-skip-permissions"` counts lines, also counts the required `--allow-dangerously-skip-permissions` line, and cannot show the token carries no value. Replace it with a check that lists every distinct token (`grep -o`, sorted, counted) and with a check that the only `--settings` text is the elided form `--settings {...}`.
- M4 (Decision). `git diff --stat origin/integration -- src tests` compares with a branch that moves and ignores untracked files. Record the start commit (`git rev-parse HEAD`) in a package file before the first edit, and check against that commit and against `git status --porcelain -- src tests`, which lists untracked files.

### Medium and Note findings the new plan must not repeat

- M5. Do not prescribe the live result ("every process carries the exact token") or freeze counts. The report comes from the write-time read, and checks must allow zero, one, two or more tokens per process. The planning-time counts changed between readings (25 processes at 21:14 UTC, 32 at 21:27 UTC on 2026-12-01).
- M6. The six-item conflict list of section 7 and the amend request go in the final report of the run that executes the plan, to the coordinator, not in the file. The plan must say so and carry it as a reporting step.
- M7. Row 1 timestamp: "2026-11-17, date only; time and timezone not recorded".
- M8. Do not state the value of `enabled`. Say only that the gates stay closed until the live test is run and each kind passes the section 14.2 rule.
- M9. Carry "No commit, no push. Do not stage `.dev/issues/`." into the constraints. Staging `.dev/tasks` is allowed by repo rule.
- M10. The statement in section 7 item 3 that a grep for "second approver" finds only the R19 and FU-6 rows is false. The true statement: a case-insensitive grep for "second approver" and "second-approver" in `docs/designs/` finds nothing, so the sentence of the issue's text is no longer in the runbook.
- M11. Copy the whole never-take-a-verdict-from list into the constraints (include the `mode=` item of the session-context envelope and the hook's fallback to `default`).
- M12. Say the elided quote `--settings {...}` is allowed and any real `--settings` JSON content is not.

## Revision 2

- Replaces package: TASK-WF-w10BSource-20261202-053034 (archived under .dev/tasks/archive/TASK-WF-w10BSource-20261202-053034/)
- Review report: .dev/reflect/pre-w10bsource-20261201212013/rereview-report-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
