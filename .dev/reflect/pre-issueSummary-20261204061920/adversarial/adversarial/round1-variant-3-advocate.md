# Round 1, advocate for Variant 3 (reviewer 3 card)

Plan = `.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md` (PLAN). Every file:line below was Read in this round. Grading rule applied: Blocking only for Decision, Missing or Safety; a real substance defect nothing named rests on is Medium; a form defect is a Note.

## Summary table

| DP | my grade | real? | evidence (Read this round) |
|---|---|---|---|
| DP-1 | Blocking (Decision) | real | PLAN:94, 98, 101, 112, 119; tests/sweep/test_probes_allowlist.py:2540-2548 |
| DP-2 | Blocking (Decision) | real | PLAN:27, 171, 175; src/superclaude/core/WORKER-CONTRACT.md:95-99; .dev/issues/954/issue-body.md:72 |
| DP-3 | Medium (INFERRED) | real in part (V2's "absent" sub-case is not) | PLAN:94, 171; probes.py:1883, 1893-1901, 2004-2012, 2030-2031; models.py:53, 83-84 |
| DP-4 | Medium | real | PLAN:23, 96, 155; probes.py:1251-1266 |
| DP-5 | Medium | real | PLAN:96, 98, 102 |
| DP-6 | Medium | real | PLAN:52, 155; WORKER-CONTRACT.md:291; models.py:42-55 |
| DP-7 | Medium (narrow, fails closed) | real | PLAN:127, 129; classify.py:123-128, 359-366, 457-479 |
| DP-8 | Medium | real | PLAN:52, 98, 112, 142; tests/sweep/conftest.py:169-172 |
| DP-9 | Note (I downgrade my own variant's Medium) | real as a consequence, intended by the source | PLAN:27, 110, 169, 171; source.md:36 |
| DP-10 | Note (all three parts) | real | PLAN:26, 35, 159; probes.py:824-836; tests/skills/test_run_use_procedure.py:18 |

## Per diff point

### DP-1. Task 6's skip label breaks Task 5's acceptance

- Steelman (V2): Task 6 is later and its skip label is required by B2, so the change is intended; Task 5's checks pass when Task 5 runs, and an implementer at Task 6 reruns the file and naturally edits the earlier tests.
- Critique: the acceptance criterion is not a moment-in-time check. Task 5 says an accepted copy gives exactly one row "with coverage `read (kept copy)`" (PLAN:94, 101) and tells the tests to use the `_read` helper style (PLAN:98). That helper builds the Orca row with no dispatch times (test_probes_allowlist.py:2540-2548). After Task 6, a row with no `dispatch_ended` must carry `read (kept copy; window check skipped: dispatch_ended absent)` (PLAN:112), and Task 6's own check requires the same file to pass (PLAN:119). No task says to edit Task 5's tests or criterion. The final review of the finished plan checks every task's criteria against the final code, and PLAN:101 is then false.
- It also cannot be dodged silently: if Task 5's tests add dispatch times to keep the plain label, the writer round trip (PLAN:98) stamps a real-clock `kept_at` (PLAN:52) that falls outside the window once Task 6 lands (see DP-8). Either fork breaks a named check.
- Grade: Blocking (Decision). Correcting it changes a named acceptance check (PLAN:101) or adds a required edit to Task 6.

### DP-2. Task 10 requires a new Run, against the one-Run rule

- Steelman (V1, V2 silent): the issue's own acceptance criterion asks for "A live run on a new Run, started after the change" (.dev/issues/954/issue-body.md:72), so the plan copies the source faithfully. The Run rule allows a second Run on the owner's chat decision (WORKER-CONTRACT.md:98), and Task 10 already says "authorized coordinator and worktree operations only" and stops blocked when a step cannot run (PLAN:171), so nothing unsafe follows.
- Critique: the rule says one Run per project (WORKER-CONTRACT.md:95), `run-create` only when the person's live instruction names it (:96), a second Run only on the owner's decision in chat (:98), and never while the old Run has open workers (:99). The plan lists the owner decisions it needs (PLAN:27) and this is not among them, and Task 10's acceptance names "on the new Run" (PLAN:175). An executor either makes a Run the coordinator may not make, or always stops blocked with no route to unblock. The real purpose (a dispatch admitted after the change) does not need a new Run at all; reusing the bound Run meets it.
- Grade: Blocking (Decision). Correcting it changes the named owner-decision list (PLAN:27) and Task 10's acceptance (PLAN:175). The "authorized only" clause is the strongest counter and is why this is not Safety.

### DP-3. Fallback fires only for `WORKTREE_GONE_REASON`

- Steelman (V2, Blocking): Task 5's criterion promises recovery whenever the original's worktree is gone (PLAN:101), but the activation rule (PLAN:94) needs `_outside_reason` to return the gone reason, which needs a known `obs.worktree_path` (probes.py:2006-2009); a relative brief path with no worktree path gives no candidate at all (models.py:53, 83-84). If Orca drops the path after removal, the whole feature never fires.
- Critique: V2's other sub-case ("a removed worktree beneath an allowed root yields absent") is not real in this layout. The allowed bases are the listed worktree paths (probes.py:1883, 1901); a removed worktree is no longer listed, so its candidate fails the inside check and goes to `_outside_reason` (probes.py:2030-2031), not to "absent". The remaining risk depends on Orca keeping `worktree_path` after `orca worktree rm`, which no reviewer could read [INFERRED]; collect does handle a None path (probes.py:1896). Task 10 has a stop-blocked branch that records exactly this outcome (PLAN:171).
- Grade: Medium (INFERRED). Not shown to change any named check; if the live check shows Orca drops the path, it becomes Blocking then.

### DP-4. "Source path named in the brief" also accepts paths from the result body

- Steelman (V2, Blocking): `_contract_candidates` reads both `task_spec_text` and `body_text` (probes.py:1254), and `body_text` is worker-written, so the check named "not named in the brief" (PLAN:96) is weaker than its name, and the negative test cannot tell "absent everywhere" from "only in the result body".
- Critique: the defect is real, but no safety boundary rests on it. The receipt is written only by the coordinator (PLAN:23) with `--from` taken from the brief (PLAN:155); a worker cannot forge a receipt through its result body. Today's original-contract read already trusts the same `body_text` candidates (probes.py:1254-1266), so the kept-copy check is no weaker than the existing path.
- Grade: Medium. Fix: restrict the comparison to `task_spec_text` candidates, or rename the reason.

### DP-5. "Every refusal has its own distinct reason" against shared reasons

- Steelman (V2, Blocking): PLAN:102 literally requires a distinct reason per refusal in the list at PLAN:98, while PLAN:96 gives one reason to several of those cases (dispatch mismatch and a prior dispatch's copy; invalid YAML, a list and a missing status; a symlinked folder and a folder outside the root both fall to "outside root"). A literal verifier fails PLAN:102.
- Critique: PLAN:96 is explicit about the sharing ("which also refuses a prior dispatch's copy placed in this folder"), so the intended behaviour is unambiguous: one constant per check. Correcting the wording of PLAN:102 changes no behaviour, decision or number.
- Grade: Medium (it is inside an acceptance check, so more than form, but nothing built changes).

### DP-6. Task 9's `--from` "exactly as the brief names it" against Task 2's rules

- Steelman (V2 silent): M13 asks that the receipt's path be spelled as the brief spells it, and both sides normalize, so the phrase carries M13's intent.
- Critique: Task 2 refuses a non-absolute `--from` and any file not named `return-contract.yaml` (PLAN:52). A child's brief names an absolute report directory (WORKER-CONTRACT.md:291), and report folders are what the sweep turns into candidates (models.py:42-55). Taken literally, keep refuses. It fails closed: no copy, `--check` fails, the worktree is not removed.
- Grade: Medium. Fix: "the brief's report folder joined with `return-contract.yaml`, as an absolute path".

### DP-7. Conflict force against the guard-refused finish

- Steelman (V1): `classify` forces after the rules ran (classify.py:457-479), so a guard-refused row (classify.py:361-365) holding a disagreeing kept copy is forced to could not determine, contradicting PLAN:127's "finishes a row ... for a row that happens to hold a kept copy".
- Critique: the planned test (kept `blocked` with a guard-refused body, PLAN:129) has Orca `failed`, and `blocked` maps to `failed` (classify.py:123-128), so it agrees and passes. The conflict only appears for a kept `succeeded` or `partial` copy with a guard-refused body, and the result is fail-closed (unknown, not finished).
- Grade: Medium, narrow. State the order in PLAN:127.

### DP-8. Real-clock `kept_at` against fixed-clock tests

- Steelman (V1, V2 silent): tests can patch the clock or build rows without `dispatch_ended`.
- Critique: the writer stamps the real UTC time and has no override (PLAN:52); sweep tests use a fixed 2026-11-08 clock and "never read the real clock" (conftest.py:169-172). Task 5's round trip (PLAN:98) and Task 8's accepted-copy run (PLAN:142) use the real writer; any such row with a `dispatch_ended` is refused by the window (PLAN:112). The plan names neither workaround.
- Grade: Medium. It compounds DP-1.

### DP-9. Slack can only come from the owner

- Steelman (V1, V2): source B1 requires exactly this stop-and-ask (source.md:36), and the plan flags it (PLAN:27). It is a gate, not a defect.
- Critique: that is right. The only defect left is wording: PLAN:171 calls Task 10's measurement "the measurement behind the Task 6 slack", while Task 10 depends on Task 6 (PLAN:169), so in practice the owner states the value and Task 10 only validates it (which PLAN:171's last sentence already handles).
- Grade: Note. I withdraw Variant 3's Medium.

### DP-10. Notes

- `contract_status` "only when `_yaml_top(text)` is a mapping" (PLAN:35): `_yaml_top` always returns a dict (probes.py:836), so the condition is always true; the outcome is still right. Note, real.
- Edit constraint omits the package's `./artifacts/` (PLAN:26), which Tasks 6 and 10 write; PLAN:23 already calls them plan artifacts. Note, real.
- Task 9's list of dependents (PLAN:159) misses tests/skills/test_run_use_procedure.py, which reads the file (line 18). Note, real; nothing found that the new bullets would break.

## Defects all three variants missed

None at Blocking or Medium after checking: the reuse targets exist (probes.py:54-55, 108, 150, 484, 674, 692; commands.py:91), `models.py` imports only the standard library and `.scope` (models.py:12-18), the registration point (main.py:585-587) and `.gitignore` line 256 match, and `FORBIDDEN_VERBS` is tested by whole-string equality (test_probes_allowlist.py:89-102, 563-572), so reason texts that contain "check" or "dispatch" are safe.

One Note: PLAN:157 pins the phrase `only the coordinator writes a kept copy` in lower case and requires it exactly once, while PLAN:155 puts it at the start of a bullet, where it would naturally be capitalized. A case-sensitive check (as the existing ones are, test_worker_contract.py:488-497) fails unless the bullet is worded around it.
