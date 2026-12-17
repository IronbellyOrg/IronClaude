# Round 2: Advocate for Variant 2 (many Runs under explicit rules; analyzer persona) - rebuttal

Abbreviations: V1, V2 = the two position papers; DA = `adversarial/diff-analysis.md`; AR = `analyze-report.md`; R1A1 = opponent Round 1; R1A2 = my Round 1; R2A1 = opponent Round 2. All debate files are in `/home/coder/workspaces/worktrees/IronClaude/issue-755/.dev/issues/755/run-policy-debate/`.

Files I opened this round (each piece at most 55 lines): `src/superclaude/core/WORKER-CONTRACT.md` lines 100-124 and 205-234, `src/superclaude/cli/sweep/commands.py` lines 255-294, `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` lines 1126-1180, `src/superclaude/cli/observe/commands.py` lines 68-83. Not opened (second-hand, UNVERIFIED): `ledger.py`, `probes.py`, `adapter.py`, `launch-level-guard.sh`, `run-ledger-record.sh`, `docs/user-guide/run-ledger.md`. I ran no git or Orca command, so every Orca behavior stays UNVERIFIED unless a file I read states it.

## 1. Answers to the criticisms of Variant 2

### K1. The central mitigation (one wait per open Run) rests on an UNVERIFIED fact (R1A1 W1; R2A1 X-001)

Conceded in full. I checked the contract again. `WORKER-CONTRACT.md:219` says "the coordinator runs one wait per Run inbox", and the open-points list at `:213-219` does not name "two bindings from one terminal" at all. The claim that a terminal binds to one Run at a time comes from the issue text via AR:11 and DA A-001, not from a file I can read. That cuts both ways: it is not shown false, and it is not shown true. But V2 needs it to be false, V1 does not. So until the disposable test runs, V1 is the safer default. V2's own abandon rule (V2:32) already says the cap becomes one if the test fails. I do not defend V2 as a default today; I defend it as a conditional extension.

One partial counter. R2A1 withdrew its Round 1 claim that the contract assumes one inbox. `:219` is written "per Run inbox", which fits many Runs with one wait each. So the contract text does not block V2; only the untested binding limit does.

### K2. Preconditions make V2 empty today, and the exception clause invites use before they are met (R1A1 W2)

Partly conceded. Closeout and the observer are single-Run, and V2 makes both hard preconditions (V2:26-27). Until they ship, V2's practical effect equals V1's. Two corrections to the opponent's framing:

1. The observer precondition is lighter than I wrote in Round 1. I read `observe/commands.py:74-76`: "--questions needs --run <runId>: it reads the questions of one named Run only". So the observer already takes an explicit `--run` per invocation. Reading many Runs needs a loop of invocations (V2:27 already offers "run once per Run"), not a code change. Whether the observer can name several Runs in one call is UNVERIFIED. Concession: it is still one read per Run, so the cost argument stands.
2. The exception clause does not "invite use": V2's condition 2 and the preconditions make a second Run a gated event. If that is still judged too permissive, the fix is wording (add the preconditions to the clause text), not removal of the clause. I accept that amendment.

### K3. The cap's value is undefined, so it cannot be tested (R1A1 W3)

Conceded as a defect of the text. A phrase-pinned test cannot check "a small fixed number". Fix: write the cap into the rule as an explicit default of 2 open Runs per project, owner can raise it in chat; or, until the two-wait test passes, 1. I mark the number 2 as my proposal, not a source fact.

### K4. Sprawl enforcement is detection only, so more rules means more drift (R1A1 W4)

Partly conceded. Both variants lack a mechanical block for the coordinator (AR:23; V2:28). But the opponent's own R2A1 W3 adopts V2's U-004 detector into V1, which concedes that detection is the value-adding part. The disagreement is only the size of the allowed set. I note a point the opponent made that I should accept: a detector is simpler when the allowed set is one. That is a real simplicity advantage for V1 and I count it.

### K5. Several V2 arguments are admitted inference (R1A1 W5)

Conceded, and my paper marked them (V2:16-19, :47). Argument 5 (many Runs are observable today) is sourced: I read `sweep/commands.py:266-281` and confirm it falls back to every ledgered Run when none is bound (`runs = tuple(entry["id"] for entry in data["runs"])`, line 279), and accepts an explicit `runs` tuple (the `if not runs:` guard at line 268). But the opponent is right that listing Runs does not read messages (AR:25), so argument 5 does not answer the unread-inbox failure. It only answers "is observation of many Runs coded?", where the answer is: workers and tasks yes, messages no.

### K6. Per-task history is covered by existing ids (R1A1 W6; R2A1 W4)

Partly conceded. `WORKER-CONTRACT.md:109` checks messages against the sender's Task ID and Dispatch ID, and `:107` keeps one notes line per message ID, so work is separable inside one Run. The opponent's new evidence helps V2 as much as V1, though. `settle.sh:1149-1165` matches by exact title among Tasks in the bound Run and escalates when more than one is not final (`:1157-1160`). That means under one Run every open Task title must be unique across all projects' work in that Run, or closeout escalates. It is a constraint that V1 must write as a rule and that a per-objective Run would loosen. But I must also state the limit: the title path is a fallback; with a dispatch id the lookup goes `worker-list` -> `taskId` (`:1133-1142`) and never uses the title. So the title-collision risk is real only when no dispatch id is available. I count this as a small point for V2 and do not lean on it.

### K7. "Closing and ledger-marking a Run as done" is not shown to exist (R1A1 W7)

Conceded (already in R1A2 concession 5). Nothing I read shows a done mark honored by the sweep. `sweep/commands.py:279` reads all ledger entries without a status filter, so on the code I read there is no skip. I withdraw that mitigation from V2 and rate C-005 as a tie: neither variant has a close path.

### K8. R2A1 W1: a stuck batch is mostly a coordinator-side fault, and splitting Runs does not help (the "notes write fails" case)

Conceded for the notes-write case. `:107` says the batch is not acked if the notes write fails, and the coordinator is the single consumer of every Run, so that fault follows the coordinator to every inbox. My Round 1 weakness 1 about V1 used it too broadly.

New honest correction on the unknown-type case, which I also used: `:108` says an unknown type "puts its sender in S11 and is shown to the person, never silently acked". That text does not say the batch is held. It says the ack is not silent. So "unknown-type sender blocks the whole batch" is my inference and may be wrong. I retract it as a source-backed example.

What survives: the replay rule at `:106` ("the whole FIFO batch, replayed until `--ack`, and shared by every wait on one Run inbox"). A message the coordinator cannot finish handling (for example one waiting on a person's answer) can in principle hold its batch's other messages. Whether the contract lets the coordinator ack the rest is not stated in the lines I read. So the blast-radius argument is real only for sender-side or message-side stalls, not coordinator faults, and it is partly inference. I move C-003 and X-003 to a tie.

## 2. My updated view of Variant 1

V1 is stronger than my Round 1 gave credit for in three ways:

1. R2A1 made V1's wording tighter and adopted my stray-Run detector (U-004), my preconditions (U-005) and my abandon trigger (U-006). After that, V1 plus amendments covers most of what V2 offered, on a smaller allowed set.
2. V1's rollover tension (R1A2 weakness 2) is resolved by R2A1 W2: a rollover is an owner-decided Run swap with `run-use`, never two open Runs for new dispatches. That is coherent. I withdraw weakness 2 as stated, though the "what happens to the drained Run" step is still unspecified because no close path exists (K7).
3. The narrowing of "removes the class" to "removes the unbound-inbox class" (R2A1 W5) is accurate and makes V1's claim honest.

Where my Round 1 verdict changes:

- C-003: from V2 (55%) to Tie (50%), per K8.
- X-003: from V2 (55%) to Tie (50%), per K8.
- X-002: from V2 (55%) to Tie (50%). Ids separate work (`:109`), and the title rule is machine-checked in closeout (`settle.sh:1153-1160`); the one-read post-mortem is a convenience and partly inference.
- C-005: from V1 (55%) to Tie (50%). V1's rollover has its Run-swap fix but no close path; V2's done mark is not shown to exist. Neither has a mechanism.
- C-006: V1 lead rises from 80% to 80% (unchanged); I note the observer takes `--run` already, which makes V2's cost slightly lower than I implied, but the cost still multiplies per Run and is unmeasured.
- S-002: stays V2 at 52%, down from 55%. After R2A1's amendments V1 can write the same conditions, so only the text as submitted differs.
- C-001: V1 confidence rises from 60% to 68%. V2 is gated on the untested binding plus two code changes, and the contract does not itself forbid a second Run, which keeps it from being higher.

## 3. New evidence not presented before

1. `sweep/commands.py:266-281` (read): the no-binding fallback builds `runs` from every ledger entry with no status filter. Consequence for both variants: if a stray or finished Run is in the ledger, the sweep will read it. So a stray-Run detector is cheap for V1 (any entry beyond one), but for V2 a finished Run also keeps being read unless a filter is added. This is a mild cost against V2's "done mark skips it" claim (K7), and it supports V1's simpler detection.
2. `observe/commands.py:74-76` (read): `--questions` requires `--run <runId>` and reads one named Run. This shows a per-Run observer call exists today, so the observer gap is a cost multiplier (one call per Run), not missing capability. It lowers the weight of V2's observer precondition.
3. `settle.sh:1128-1130, :1135, :1143` (read): closeout uses `run-current`, then `worker-list` and `task-list` with no `--run` flag. It escalates `no_orca_run` when no Run is bound. This confirms C-004 for V1 (closeout is Run-blind) and shows that after any restart a coordinator that has not run `run-use` makes every closeout escalate, which supports V1's restart rule. It is also a point against V2 that needs no new inference.
4. `WORKER-CONTRACT.md:108` (read): an unknown type is "never silently acked", which does not say the batch is held. This weakens a premise I used in Round 1 (K8).
5. `WORKER-CONTRACT.md:213-219` (read): the open list names five UNVERIFIED points; two bindings per terminal is not one of them, so the contract authors did not treat it as an open question. UNVERIFIED either way.

None of these favors V2 strongly. I am reporting them because an honest rebuttal should include evidence that cuts against its own side.

## 4. Revised per-point verdicts

| Point | Superior variant | Confidence | One-line evidence |
|---|---|---|---|
| S-001 | Tie | 50% | Same five sections (DA:13). |
| S-002 | V2 | 52% | V2 states the second-Run conditions in advance (V2:5-10); V1 can add the same list (R2A1 W2), so the edge is only the text as submitted. |
| C-001 | V1 | 68% | One Run needs no untested binding and no code change (AR:32); V2 is gated on both (V2:24, :26-27; `settle.sh:1135,1143`). |
| C-002 | V1 | 70% | The 755 failure follows from the bound-Run limit (AR:11); V2's fix needs two bindings, UNVERIFIED (V2:24; `WORKER-CONTRACT.md:213-219`). |
| C-003 | Tie | 50% | Notes-write failure follows the coordinator to every Run (`:107`); sender-side stall isolation is inference and `:108` does not say the batch is held. |
| C-004 | V1 | 85% | `settle.sh:1128-1143` has no `--run`; V2 concedes a code change first (V2:26). |
| C-005 | Tie | 50% | V1 rollover = owner-decided Run swap with no close path; V2 done-mark not shown to exist and the sweep reads all ledger entries (`sweep/commands.py:279`). |
| C-006 | V1 | 78% | Cost grows per Run (AR:25), unmeasured in V2 (V2:45); the observer's `--run` flag (`observe/commands.py:74-76`) makes the per-Run call cheap to add, so a little lower than before. |
| C-007 | V2 | 55% | V2's text has the stray-Run detector (V2:28); V1 can adopt it with a list of one (R2A1 W3), so the edge is only in the submitted text, and V1's detector is simpler. |
| X-001 | V1 | 70% | One bound Run per terminal (AR:11) makes V2's answer conditional on an UNVERIFIED second binding; I concede (K1). |
| X-002 | Tie | 50% | Ids separate work in one Run (`:109`) and closeout title matching is checked (`settle.sh:1153-1160`); the single-read post-mortem is a convenience, partly inference. |
| X-003 | Tie | 50% | Replay holds the batch (`:106`), but coordinator-side faults persist across Runs (`:107`) and the unknown-type case is not shown to hold it (`:108`). |

## 5. Revised shared-assumption responses

| ID | Verdict | Reasoning |
|---|---|---|
| A-001 | QUALIFY | Source is the issue (AR:11), not a file I read; `WORKER-CONTRACT.md:213-219` does not list it. A disposable two-wait test settles it. If one binding per terminal holds, V2's cap is one and V1's rule is enough. |
| A-002 | ACCEPT | The project is the unit for the ledger, the pipeline duties and the coordinator (AR:14, AR:19); both advocates agree. |
| A-003 | QUALIFY | `:219` states one wait per Run inbox; one coordinator with one loop is not stated. V2 needs several waits from one coordinator, so name the coordinator role in the rule, not a session. |
| A-004 | QUALIFY | Still rests on AR:28; nobody opened `docs/user-guide/run-ledger.md`. A one-line read is needed before either rollover or done-mark wording is final. |
| A-005 | QUALIFY | Spot-checked and matching: `WORKER-CONTRACT.md:106-108,219`, `sweep/commands.py:266-281`, `settle.sh:1126-1178`, `observe/commands.py:74-76`. Not checked: observer `:491`, `adapter.py:43-44`, `ledger.py`, `probes.py`, `launch-level-guard.sh`, `run-ledger-record.sh`. Rule text should cite phrases, not lines. |
| A-006 | QUALIFY | Obedience is untested (the failure happened with no rule). A stray-Run check helps both variants; it is simpler when the allowed set is one. |

## 6. Net position

I now treat V1 as the right default and V2 as a written, gated extension: a second Run only after (a) a disposable test shows one coordinator can hold two live waits and `run-use` loses no queued messages, (b) closeout passes or checks a Run, and (c) the observer is called once per open Run. The rule text should state the cap number, the owner-in-chat decision, and the stray-Run detector. The only remaining real disagreement with V1 is whether to write those gated conditions into the rule now (V2) or leave them to the owner's decision later (V1). That is a low-stakes drafting choice (S-002 at 52%), not a difference in the safe default.

UNVERIFIED across this document: all Orca behavior beyond what the files state (two waits per session, `run-use` restart message loss, `consumer_fenced`, Run close or archive, a sweep done flag, whether a stalled message holds the rest of its batch), the observer's ability to name several Runs in one call, and every line number in files I did not open.
