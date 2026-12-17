# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/reflect/pre-ownerDecisionC-20261130204644/reviewer-cards/reviewer-1-card.md
**Rubric**: /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md (five reflection dimensions; the troubleshoot rubric was not used)
**Card tier**: 2 (persona analyzer)
**Timestamp**: 2026-11-30T21:00:30Z
**Calibrator class**: sonnet slot (claude-gw-tier1b), disjoint from the reviewers; equal to the executor class (three-way partition degraded).
Persisted by the orchestrator on receipt, 2026-11-30T21:03Z.

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.90 | Every citation re-read matched, and unread items are flagged by the card. One overstatement in F1: the plan forbids changing the helper, but it does not forbid a mode-restoring step inside the new function. |
| Coverage completeness | 0.75 | Tasks 1, 2, 4 and 6 get findings, and Task 5 gets one through F2. Task 3 (the `SKILL.md` and `claim.md` edits and their pinned test) and the Task 7 artifact get no analysis in "What I checked". There is no spec-item-to-task map. |
| Deviation-classification clarity | 0.70 | Each finding has one grade and a rationale. The label column (HIGH/MEDIUM/LOW) conflicts with the grade column: F9 is labelled LOW but graded "Medium", and F8 is LOW/Note. F1's grade rests on a precondition that the card itself marks [INFERRED]. Two grades would change (F1, F9). |
| Risk surface coverage | 0.85 | Covers secret exposure, error paths that escape, scope leaking into the main checkout, other repositories without the ignore rule, the warning-order test, a contract-loosening paraphrase, and the preflight interplay. Missing: Task 3's doc and test pin, and Task 5's read-only-folder test hazards beyond what the Tier 1 rebuttal says. |
| Recommendation actionability | 0.88 | Nine recommendations each name a task, line and measurable criterion. F10 and F12 have no recommendation, and F8 is folded into F7's. |

## Stage-2 trace

| Step | Value |
|---|---|
| Arithmetic mean of the five | (0.90 + 0.75 + 0.70 + 0.85 + 0.88) / 5 = 0.816 |
| Cap | none (no cap in the rubric applies; no `durable_sink` annotation exists in this plan) |
| **Calibrated C** | **0.82** |

Self-reported 0.70 (not used as an input). Delta +0.12: the citations are sound; the card's self-doubt is about F1's grade, and the calibrator agrees with that doubt. The rubric treats C < 0.85 as ESCALATE; that decision belongs to the orchestrator. Structural assertions skipped (no `assertions_path`).

## F1 verification (Blocking, Safety)

Everything the card cites for F1 was re-read, and the factual claim holds.

- The helper rewrites the mode. `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:183-201`: `mkstemp` creates the temp file at 0600; line 197 runs `os.chmod(tmp_name, 0o644)`; `os.replace` then swaps it in. Any rewrite of an existing file therefore ends at exactly 0644. A 0600 file becomes world-readable, and a 0664 file loses group-write.
- The plan routes the rewrite through the helper: plan:36 says to reuse `atomic_write_text` "as they are"; plan:43 writes with `atomic_write_text`; plan:58 lists `atomic_write_text` as "unchanged". No step in the plan reads or restores the old mode.
- Where the card overstates: the plan does not forbid a `chmod` to the old mode inside the new function after the write. Only edits to the helper are ruled out. The card's own fix (record the mode, re-apply it) is compatible with plan:58.

**Calibrator's grade for F1: Medium, not Blocking.** The exposure needs three things to be true together: (1) an existing `.claude/settings.local.json` narrower than 0644; (2) it holds a secret in `env`; (3) another local user can traverse to the worktree. The plan shows none of the three: plan:41 calls the file "worker-only"; a fresh worktree has no such file because it is untracked; only a reused worktree could hold a person's file; nothing read shows that Claude Code writes the file at 0600, and this could not be checked. It is a real weakness in substance (correcting it adds a step and a Task 5 test) but no named decision, outcome or quoted number changes, so Medium. It would be Blocking (Safety) if the precondition were established (evidence that these files are routinely 0600 with tokens in `env` on hosts shared with other users). With F1 at Medium, the card's FAIL becomes PASS with notes, as the card itself says in its self-report.

## Verdicts on F2 to F12

| Finding | Card grade | Calibrator grade | Reason |
|---|---|---|---|
| F2 | Medium | Medium (borderline) | `read_settings` catches `(OSError, ValueError)` at `:966`. The plan names only `OSError` at plan:43, and nothing in `main` (`:1947-1952`) catches anything. `UnicodeDecodeError` is a `ValueError`. Task 5 has no non-UTF-8 case. The plan text mostly covers it through "cannot be read", so this is close to Note. |
| F3 | Medium | Medium | `.gitignore:127-128` verified, and `SKILL.md:17` confirms agents commit and push. The consumer-unknown framing is right. |
| F4 | Medium | Medium (weak) | `guarded_record_path` (`:372-381`) checks only the git common directory. The Orca lookup skips the main worktree (`:408`) and the record path does not. The trigger is a hand-edited record, so Note is defensible. |
| F5 | Medium | Medium | `Outcome.fail` and `Outcome.as_dict` (`:270-288`) give the "also" format. A copy error returns at `:566-568` before the writer. A both-warnings case is reachable only via the `:569-570` note or the `:573-575` failure. The test is satisfiable. |
| F6 | Medium | Medium | The "optional out.note" at `:569-570` sits inside the `if real(source) != real(dest)` block (`:564`), so the placement is ambiguous. |
| F7 | Medium | Medium | `WORKER-CONTRACT.md:124`, `:139` and `:141` verified. The paraphrase is narrower than the existing gates. |
| F8 | Note | Note | `:311` verified ("apply only to an issue that the issue watcher claimed"). |
| F9 | "Medium" (label LOW) | **Note** | plan:42 already says "exactly". The `0 == False` hazard is an implementation slip that the plan wording does not invite, and the card admits little practical effect. |
| F10 | Note | Note | `json.dumps` default behaviour. |
| F11 | Note | Note | plan:68 against `:571-575` is true as the card says. |
| F12 | Note | Note | `test_worker_contract.py:903-908` verified. A backticked `orca_worktree.py` matches the `.py` alternative. |

Tier 1 rebuttal items checked: D1 and D2 correct; D7 correct (the fake serves `responses[min(n, len-1)]`); R3 correct; R4 correct (the preflight at `:1045-1048` already reads the file); R7 correct (Task 4, plan:89-98, has no `Depends on:` line).

## Citations re-read and found matching

Script `orca_worktree.py`: `:11`, `:48-51`, `:183-201` (including `:191-193`, `:197`, `:199-201`), `:372-381`, `:408`, `:425-432`, `:442-447`, `:518-535`, `:564-576`, `:652`, `:676`, `:737`, `:747-748`, `:966`, `:1045-1055`, `:1947-1952`, and `Outcome` at `:267-291`. Contract and skill files: `WORKER-CONTRACT.md:124`, `:139`, `:141`, `:311`, `:316`; `.gitignore:127-128`; `SKILL.md:17`; `refs/claim.md:109` and `:111`. Tests: `test_worker_contract.py:903-908`, `:3617-3620`, `:3787-3790`; `test_issue_orca_worktree.py:36`, `:61`, `:127-128`, `:2283-2290`. Plan: plan:15, 21, 25, 36, 39-43, 58, 64, 68, 70, 89-98, 91, 128 and 130 all match the card's use of them.

## Citations that could not be verified

- Python versions: the claim that `is_symlink` and `is_dir` raise `PermissionError` on Python 3.10 and 3.11 (needs the CPython source).
- Library behaviour from memory only: Node `JSON.parse` keeping the last duplicate key, and `git ls-files -- <path>` exiting 0 with no output for an untracked or ignored file.
- Not read by the card: `test_issue_orca_worktree.py:760-775` and `test_fo18` (D3, D4); R2's imports; issue 949's plan (R1).
- Not checked: how the pytest temp folder cleans up a read-only directory (R8); whether Claude Code writes `settings.local.json` at 0600 (F1's precondition).
- Model identity: `reviewer_model_self_report` names a gateway alias, so no vendor or model claim can be verified.
