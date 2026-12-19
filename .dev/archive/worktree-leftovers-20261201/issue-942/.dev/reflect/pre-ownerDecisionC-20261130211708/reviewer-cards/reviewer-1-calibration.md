Persisted by the orchestrator on receipt, 2026-11-30T21:33Z, copied from the calibrator reply without edits. Calibrator class sonnet slot (claude-gw-tier1b); executor class equals calibrator class (three-way partition degraded).

# Calibration Report

- **Card**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/reflect/pre-ownerDecisionC-20261130211708/reviewer-cards/reviewer-1-card.md
- **Rubric**: /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md (five dimensions)
- **Tier**: 2
- **Persona**: analyzer
- **Calibrator class**: the card's model class is `opus`. I run as `claude-gw-tier1b`, and I could not confirm class disjointness from here.
- **Tools**: I had Read only. I could not run the guard, git or pytest.

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.82 | Almost every cite matched on re-read: guard :443 and :781, tests :3074-3085 and :3235, orca_worktree :194-198 and :276-281, SUMMARY D1/D2/D2real/D7, and the contract lines. Two defects. In F6 the cite `:193-196` for `read_settings` is wrong, because those lines are inside `atomic_write_text` and `read_settings` is at :957-970. The F1 test cites (:3074-3085, :3235) cover the Edit and Write path oracle, not a Bash read of `settings.json`. The `[INFERRED]` tags are honest. |
| Coverage completeness | 0.80 | All seven tasks are touched. The card lists what it skipped (issue 949's plan, the consumer tests, the pinned test lines). It missed that `git check-ignore ... .claude/settings.local.json` (plan:21, Task 6) also contains the `.claude/settings` token. |
| Deviation-classification clarity | 0.80 | Each finding gets one grade with a stated reason. F1 and F2 are properly argued as Decision. F4 and F9 are graded Medium where I would grade lower, and the HIGH/MEDIUM/LOW labels are mixed in with the grades. |
| Risk surface coverage | 0.85 | It covers the guard conflict, the control-session gap, the false-pass race, the dirty-tree rebase, the overlap risk and the mode-widening window. It does not frame the 0600-to-0644 exposure of a file that may hold `env` secrets as a safety risk. |
| Recommendation actionability | 0.90 | Each of the eight recommendations names a task, a plan line and a success criterion. Recommendation 1 moves the readings to the coordinator and gives a testable criterion. |

## Stage-2 trace

- Mean = (0.82 + 0.80 + 0.80 + 0.85 + 0.90) / 5 = 0.834.
- **Calibrated C = 0.83.**
- The rubric defines no cap for this card, so none applies. The card's self-reported 0.8 was not used.
- Delta is +0.03.
- Per the rubric, C < 0.85 is an automatic ESCALATE.

## Verdict on each finding

| Finding | True? | Card grade | My grade | Reason |
|---|---|---|---|---|
| F1 | Yes, if the executor is a guard-bound session (see below) | Blocking (Decision) | Blocking (Decision) | Plan:67, 73 and 167 require `sha256sum ~/.claude/settings.json ...`. The guard classes that text as TAMPER, and TAMPER is denied at W, WA, F and FS. The MF-02 acceptance check rests on this command, so fixing it changes the check. |
| F2 | Yes | Blocking (Decision) | Blocking (Decision) | Plan:157-159 pairs the control only with the first read. SUMMARY.md :10-11 shows an unprepared session reads a bare `❯` after a turn, while real workers showed suggestions. The second read is the only test of the open fact at plan:26, so a bare prepared read proves nothing. The plan's pass rule counts it as a pass. A reader could argue Medium, because MF-01's wording on the control is ambiguous. |
| F3 | Yes | Medium | Medium | A read taken "at once" can land on the session-name question (test :1326-1334) or on a still-starting session with an empty `❯` (D7). The prepared and control reads are timed separately. The procedure is deferred to a person and no named decision changes. |
| F4 | Partly. The local branch ref exists (`.git/refs/heads/ironbelly/issue-949`). I could not verify that no remote ref exists. | Medium | Medium | Plan:24 uses the local name and plan:35 uses `origin/...`. Plan:35 has a fallback, but the overlap evidence behind the stated order decision then depends on the coordinator's word. |
| F5 | Yes, from the git-status snapshot (` M .dev/troubleshoot/diagnosability-rounds.json`) | Medium | Medium | `git rebase` refuses with unstaged tracked changes, and the plan names no safe alternative. The rebase is conditional, so nothing named rests on it. |
| F6 | Partly | Medium | Medium | Orca_worktree :1045-1049 reads `settings.local.json`, and a failure refuses the claim launch (:1779-1796), so "restart that worker" is wrong on that path. On the coordinator path no preflight runs and restarting is right. The card's cite `:193-196` is wrong. |
| F7 | Yes | Medium | Medium | Contract :124, :139 and :141 use "empty prompt" without defining it. The bullet at plan:96 and :98 adds a definition, and plan:28 puts that definition out of scope. Nothing the spec requires is lost. |
| F8 | Yes | Medium | Medium | The source says 949 also covers Wave 8. Task 3 inserts into `claim.md`, which has `## Wave 8` at :122. The start condition at plan:35 checks only `orca_worktree.py`. |
| F9 | Weak | Medium | Note | Plan:67 and :143 say `./artifacts/`, which follows the plan's own `./source.md` package-relative convention. Plan:153 says "in this package". This is ambiguity of form. |
| F10 | Yes | Medium | Medium | `atomic_write_text` replaces the file (:198) before the plan's later `os.chmod`. So "leaves the old file as it was" at plan:44 is false for a failed mode restore. A 0600 file is briefly 0644. The risk is low and the file is worker-only. |
| F11 | Yes | Medium | Medium | The handler at plan:40 lists `RecursionError`, and the regeneration note in the source names it. The refusal tests at plan:118 have no deep-nesting case. |
| F12 | Yes | Note | Note | `WARNING_ORDER[0]` is `W-ORCA-LIST-FAILED` (:231), and `as_dict` (:276-281) puts the second code in `detail`. This is only an assertion-wording risk. |
| F13 | Yes | Note | Note | Plan:143 compares against `origin/integration` and names no command that fits the worktree rules. |

## F1 verification (what the guard file says)

- **Where TAMPER is set.** For a Bash call the guard sets `LL_TT=$T` at launch-level-guard.sh:443. `T` is the command with quotes and backslashes removed and slash runs squeezed (:432). Line 781 then adds TAMPER when the text matches `*.claude/settings*`, `*.claude/hooks*` or `*disableAllHooks*`, among others. The match is on text only, with no read versus write distinction.
- **The plan's command.** `sha256sum ~/.claude/settings.json ~/.claude/WORKER-CONTRACT.md` contains `.claude/settings`, so it is classed TAMPER.
- **What TAMPER does.** At :823 the case `TAMPER:W | TAMPER:WA | TAMPER:F | TAMPER:FS` calls `ll_deny LL-TAMPER`. The tests' hand-written oracle (test_launch_level_guard.py:3079-3085) also lists TAMPER as denied at W, WA, F and FS. Other rows show the over-match is intended for reads. `cat ~/.gitconfig` and `ls ~/.claude/.` are in the Bash TAMPER list (:3110, :3127). `ls ~/.claude/skills` is not (:3187).
- **What I cannot tell.**
  - The test file has no Bash case for a read of `~/.claude/settings.json`. The Bash classification is derived from the guard source, not pinned by a Bash test.
  - The guard acts only on a bound session. An unbound session is allowed silently (:394-395).
  - I cannot tell from the files whether the executor of issue 942's `/sc:implement` is bound. Plan:29 treats an executor session as guard-governed. Contract :316 says the coordinator starts a worker with `worker-start`, and I could not see whether that path carries the launch marker.
  - If the executor is guarded, F1 holds. If it is unguarded, F1 drops to a plan inconsistency.
- **Extra finding the card missed.** Task 6's `git check-ignore -q -- .claude/settings.local.json`, and the command at plan:21, would also be refused if typed by a guarded executor. Inside a pytest subprocess they would not be.

## Citations that could not be verified

- That the remote ref `origin/ironbelly/issue-949` does not exist. I saw only the local ref (hash `8920e4c9...`) and the first 40 lines of packed-refs, and I could not list remotes.
- The card's D7 and R5 items. I cannot run `orca agent launch --help` or the live check.
- The plan's pinned test lines 241, 370, 531, 3916 and 4007. I did not read them, and the card did not either.
- The card's claim that `test_worker_contract.py` :903-908 and :1241-1248 behave as stated. I did not read them.
- The card's claim that no existing test pins the docstring's command list, and its claims about the test file's fake `orca` and fixtures (lines 33-68 and the fixtures). I read only :1322-1338.
