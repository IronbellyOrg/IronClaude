# Round 2: advocate for Variant 1 (one Orca Run per project, architect) - rebuttal

Sources: V1, V2, DA, AR, R1A1 (my Round 1) and R1A2 (opponent Round 1), all in `.dev/issues/755/run-policy-debate/` (`adversarial/` for all but AR). I opened these real files this round, each in a piece of at most 55 lines: `src/superclaude/core/WORKER-CONTRACT.md` lines 95-124 and 205-234, `src/superclaude/cli/sweep/commands.py` lines 260-289, `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` lines 1126-1179, `src/superclaude/cli/observe/commands.py` lines 70-81. I did not open `ledger.py`, `probes.py`, `adapter.py`, `launch-level-guard.sh`, `run-ledger-record.sh` or `docs/user-guide/run-ledger.md`; every claim about them is still second-hand (UNVERIFIED). I ran no git or Orca command, so every Orca behavior stays UNVERIFIED unless a file states it.

## 1. Answers to the opponent's criticisms of Variant 1

### W1. "Fix the handler" does not cover every cause of a stuck batch (notes-write failure, unknown-type sender, `consumer_fenced`)

Partly conceded. I checked the contract: `WORKER-CONTRACT.md:107` says "If the notes write fails, the batch is not acked", and `:108` says an unknown type puts its sender in S11 and "is shown to the person, never silently acked". So a batch can stall for causes other than a slow handler, and V1's sentence "a slow handler is a coordinator defect" (V1:22) was too narrow.

What the opponent does not show is that splitting Runs would fix this. A notes-write failure is a coordinator-side fault: the coordinator is the one consumer of every Run, so it fails on every Run at once. The contract text (`:107`) has the coordinator write notes for every batch from every inbox, so the fault does not stay in one Run. An unknown-type sender blocks one batch only; that stays inside the Run that sender belongs to, but the contract's own answer is S11 plus showing it to the person, which is the same under one Run or many. So the blast-radius benefit of V2 holds only for faults in a sender or message, not for faults in the coordinator, and the contract's reply (S11, `:108`) is not a "slow handler" fix either. V1's text should be widened to name these three causes (slow handler, failed notes write, unknown type) and send each to the existing rule. This concedes the wording, not the position.

On `consumer_fenced`: the opponent says "report to the person at once" is a human round trip on the failure that cost 10 hours. Conceded that it is a human round trip. But the mitigation in V1 is the rebind (`run-use`, V1:21), and the report is the fallback, not the first step. The 10-hour failure was an unread inbox that nobody was told about; "tell the person at once" is the specific thing that was missing. `consumer_fenced` behavior is still UNVERIFIED (not in any file I read).

### W2. No exit for a growing Run; "rollover" is a second Run that V1 forbids

Conceded as a real tension in V1's wording. V1:24 defines a rollover trigger but V1:5 forbids a second Run without an owner decision. The fix is consistent with V1's own text: a rollover is the one case that is the owner decision. Rewrite: "A rollover is a second Run created only on the trigger plus a chat decision by the owner, after which the old Run is drained and the coordinator binds to the new one with `run-use`; at no time are two Runs open for new dispatches." That removes the tension and keeps the single-open-Run property. It also answers the opponent's strength 2 ("no exit"): V1 has an exit, gated by a person. I do not claim this is verified against Orca; whether a drained Run needs a close step is UNVERIFIED (A-004).

### W3. The rule has never been obeyed; V1 has no detection

Conceded, and I now adopt V2's U-004 (and U-006) into V1. Under V1 the coordinator's open list has exactly one entry, so the same check reports any ledgered Run other than that one as stray. This costs one sweep check and no new contract machinery. The opponent is right that a rule without detection is weak (AR:23: the launch guard covers launched agents only). But this does not favour V2's wider rule: the detector is cheaper and more precise when the allowed set is one. Detection is also the point where V2's list of 4 conditions plus a cap of undefined size (V2:9) makes "stray" harder to define. I verified one relevant fact: `sweep/commands.py:266-281` already reads the Run ledger when there is no bound Run and builds the list from `data["runs"]`, so a "ledger has more than one entry" check sits next to code that already exists. (It does not itself prove the ledger lists only non-legacy Runs; that is `ledger.py`, which I did not open.)

### W4. Per-task history is a naming convention, not a structure

Conceded as a fact, and strengthened as a requirement. New evidence from `settle.sh:1149-1165` (which I read): when closeout has no dispatch id, it finds the Task by exact `title` match among the Tasks of the bound Run; "several [open matches] are escalated, never guessed" (`:1157-1160`). So under one Run, Task titles must be unique among open Tasks or closeout escalates. That is a real cost of V1: the "descriptive Task name with the issue number" mitigation (V1:23) is not just good manners, it is what closeout needs. It also means the convention is machine-checked at the one place that matters (an escalation, not a silent miss), which is better than the opponent's description of it as merely cosmetic. V1 should make the title rule normative: one open Task title per issue number.

The opponent's X-002 point (a post-mortem is a single read under per-objective Runs) is a convenience; I still say ids separate work (`WORKER-CONTRACT.md:109`: checks use the sender's current Task ID and Dispatch ID).

### W5. "One Run removes the class of failure" overstates; a single Run can still have an unread inbox if the wait stops

Conceded. The correct claim is narrower: one Run removes the failure mode where the unread inbox is in a Run the terminal is not bound to (AR:11, the 2026-11-23 case). It does not remove the failure where the coordinator's wait loop stops. For that, the contract already has the three-empty-waits rule and the 5-minute sweep (`WORKER-CONTRACT.md:110`, `:113`). Those rules are identical under V1 and V2, so they do not separate the variants. V1 should say "removes the unbound-inbox class", not "the class of failure". I take back the stronger wording used in Round 1 (position summary and V1:11).

### W6. Restart depends on an untested `run-use`

Agreed, and the opponent agrees it is not a differentiator. Nothing in the files I read says whether `run-use` loses queued messages. `settle.sh:1128-1130` only shows closeout needs a bound Run (`run-current` with `.result.run != null`) and otherwise escalates `no_orca_run`; that is consistent with a rebind being necessary after restart, but proves nothing about message loss. Still UNVERIFIED; the disposable test stays a precondition.

## 2. My updated view of Variant 2

V2 is stronger than my Round 1 steelman gave it credit for on three points, and weaker on one.

Stronger:
- V2's concession set in Round 1 (R1A2 concessions 1-6) shows the two papers are close: V2's own abandonment rule makes the cap one if two waits cannot coexist (V2:32). Its policy is a conditional, and I now treat it as a conditional extension of V1, not a rival.
- Its preconditions (U-005) are valuable and I adopt them as conditions on the owner decision: no second Run until closeout passes `--run` (or checks the ledger) and the observer names every open Run. I confirmed the closeout gap: `settle.sh:1128` calls `run-current`, and `:1135` and `:1143` call `worker-list` and `task-list` with no `--run` flag. And `observe/commands.py:74-76` states "--questions needs --run <runId>: it reads the questions of one named Run only".
- Its detection (U-004) is a real contribution, as above.

Weaker:
- One fact I checked cuts against V2's claim 5 (that "many Runs are observable by sweep today"). `sweep/commands.py:266-281` shows that the sweep reads many Runs only in a fallback (`if not runs:` then bind, and only on `BindingError` the ledger list). It does accept an explicit `runs` tuple (the `if not runs` guard implies a `--run` option can supply several), so listing many Runs is supported. But this is observation of workers and tasks, and AR:25 says neither sweep nor ledger reads messages. So V2's claim 5 is true as far as it goes and is irrelevant to the unread-inbox failure; I leave that point as I had it.

Where my Round 1 verdict changes:
- C-003 and X-003: I move to near tie (V1 52%). The contract confirms that failure of the notes write or an unknown-type sender holds the batch (`:107-108`), so V1's reply was too narrow. But the fault sits in the coordinator for the notes case, which splitting does not help, so V1 does not lose.
- C-007: V2 stays ahead on enforcement in Round 1, but after adopting U-004 into V1 the gap closes; I keep V2 narrowly ahead only for the text as submitted (V1 lacks it), 55%.
- S-002: I lower V1's lead to 55%. Both allow a second Run; V2 writes the conditions down. My W2 fix lets V1 write the owner-decision conditions too, so the difference is small, but V2's written four conditions are already in the paper and V1's are not.

## 3. New evidence not presented before

1. `settle.sh:1149-1165`: closeout matches Tasks by exact title among the bound Run and escalates when more than one open Task matches. This makes unique Task titles a hard requirement under V1 (W4 above), and also shows that under many Runs the same title in two Runs would never even be compared, because only the bound Run is searched (`:1143` `task-list` with no `--run`).
2. `settle.sh:1128-1130`: closeout escalates `no_orca_run` when no Run is bound. After a restart, a coordinator that forgets `run-use` makes every closeout escalate; this supports V1's "run `run-current` first thing and after every resume" (V1:25) as load-bearing, not just advice.
3. `WORKER-CONTRACT.md:219` (read): the contract itself lists "whether two consumers on one mailbox both get a batch" as UNVERIFIED and answers it with "the coordinator runs one wait per Run inbox". So the design avoids the question by having one wait per inbox. That supports V1's reading that the contract was written for one consumer per inbox, but also shows it does not forbid several inboxes: it says "per Run inbox", which fits one wait per Run. I withdraw the stronger reading in Round 1 strength 2 ("many Runs require a second wait the repo has not shown can exist"): the contract text allows one wait per Run, and what is unknown is whether one terminal can hold two. The argument now rests on A-001 alone.
4. `WORKER-CONTRACT.md:215-219` lists the open (UNVERIFIED) points, and none of them is "two bindings from one terminal". So the claim that a terminal binds one Run (AR:11) comes from the issue text, not from the contract. A-001 stays QUALIFY.

## 4. Revised per-point verdicts

| Point | Superior variant | Confidence | One-line evidence |
|---|---|---|---|
| S-001 | Tie | 50% | Same five sections (DA:13). |
| S-002 | V1 | 55% | Hard rule is simpler to pin in a test, but V2 already writes its conditions and V1's owner-decision text needs the same list (W2). |
| C-001 | V1 | 75% | AR:32: all existing code works unchanged with one Run; V2's second Run is gated on code outside this issue (V2:26-27; `settle.sh:1135,1143` no `--run`). |
| C-002 | V1 | 75% | The failure follows from the bound-Run limit (AR:11); V2's fix needs two bindings, UNVERIFIED (V2:24); I narrow V1's claim to "removes the unbound-inbox class" (W5). |
| C-003 | Tie | 50% | Contract confirms notes-write failure and unknown type hold the batch (`:107-108`), so V1's answer was too narrow; but the notes fault is in the one coordinator and persists across Runs. |
| C-004 | V1 | 88% | Read: `settle.sh:1128-1143` has no `--run`; V2 concedes a code change first (V2:26). |
| C-005 | V1 | 55% | V2's per-objective end needs a ledger done-mark not shown to exist (AR:28, V2:25); V1's rollover now = owner-decided new Run plus `run-use` (W2). Both weak. |
| C-006 | V1 | 85% | Cost grows per Run (AR:25); V2 calls it unmeasured (V2:25, V2:45). |
| C-007 | V2 | 55% | V2's text has stray-Run detection (U-004); V1 can adopt it with a list of one, so the gap is only in the text as submitted. Neither has a mechanical block (AR:23, V2:28). |
| X-001 | V1 | 72% | A single terminal binding (AR:11) makes V2's answer conditional on an UNVERIFIED second binding; V2 concedes this (R1A2 concession 1). |
| X-002 | V1 | 58% | Task and Dispatch ids separate work (`WORKER-CONTRACT.md:109`) and closeout title matching enforces unique titles (`settle.sh:1153-1160`); V2's one-read post-mortem is a convenience, partly inference. |
| X-003 | Tie | 50% | Replay holds the whole batch (`:106-107`) for more than slow handlers; splitting helps only sender-side faults and only with a live wait per Run. |

## 5. Revised shared-assumption responses

| ID | Verdict | Reasoning |
|---|---|---|
| A-001 | QUALIFY | One bound Run per terminal comes from the issue (AR:11), not from any file I read; `WORKER-CONTRACT.md:215-219` does not list it. Needs the disposable two-wait test. If false, V2's mitigation exists but V1's rule still works. |
| A-002 | ACCEPT | The project is the unit for the ledger, the pipeline duties and the coordinator (AR:14, AR:19); both advocates agree. |
| A-003 | QUALIFY | One wait per Run inbox is written in the contract (`:219`); one coordinator with one loop is not stated. Name the coordinator role, not a session, in the rule. |
| A-004 | QUALIFY | Still rests on AR:28 reading `docs/user-guide/run-ledger.md`, which no one opened. A one-line read is needed before the rollover wording is final. |
| A-005 | QUALIFY | Spot check: `WORKER-CONTRACT.md:106,107,219`, `sweep/commands.py:266-281`, `settle.sh:1126-1178` and `observe/commands.py` (the questions text at `:74-76`) match what the papers say. Not checked: the observer `:491` and `adapter.py:43-44` lines, `ledger.py`, `probes.py`, `launch-level-guard.sh`, `run-ledger-record.sh`. Rule text should cite phrases, not lines. |
| A-006 | QUALIFY | Obedience is untested (the failure happened with no rule). The remedy is the phrase-pinned test plus the stray-Run check (adopted from V2), and it applies equally to both variants. |

## 6. Net position

I keep V1 as the default, with three amendments taken from the opponent: widen the stuck-batch wording (W1), make rollover an owner-decided Run swap (W2), and add the stray-Run check and the V2 preconditions (U-004, U-005, U-006) as the written conditions for any owner-approved second Run. With those, the remaining difference between the variants is the one fact neither of us can check: whether one terminal can hold two Run bindings. Until the disposable test answers it, the safer default is one Run.
