# Round 1: advocate for Variant 1 (one Orca Run per project, architect)

Sources: V1 = `adversarial/variant-1-sonnet-architect.md`, V2 = `adversarial/variant-2-sonnet-analyzer.md`, DA = `adversarial/diff-analysis.md`, AR = `analyze-report.md` (all in `.dev/issues/755/run-policy-debate/`). Line numbers cited as "V1:n", "V2:n", "DA:n", "AR:n" are lines of those files; `WORKER-CONTRACT.md:n` and code paths are cited only as the files cite them. I opened none of the code files, so every code line number is second-hand (see A-005).

## Position summary

The coordinator should use exactly one Run per repository, because the failure that started issue 755 is an unread inbox in a Run the terminal was not bound to, and one Run removes that failure class instead of managing it. A second Run is possible only by an owner decision recorded in chat; the rule is one contract paragraph plus a phrase-pinned test, with no new code.

## Steelman of Variant 2

The strongest version of V2: a single inbox is a single point of failure. A delivery is the whole FIFO batch, replayed until `--ack` and shared by every wait on that inbox (`WORKER-CONTRACT.md:106`), and the coordinator writes a notes line per message before acking (`:107`). One failing or slow handler therefore holds back every worker in the Run (V2:16). A Run with no close or archive path (AR:28) never ends, so every batch, quarantined message and settled Task accumulates forever (V2:17). Per-objective Runs give bounded lifetime and a one-read post-mortem (V2:18). V2 is also honest about cost: it admits that sweep and ledger cost grows, that closeout is Run-blind (AR:17, V2:26) and that the observer sees one Run (V2:27), and it makes fixing those hard preconditions before any second Run (DA:44, U-005). Its sprawl answer is also real: it adds a sweep check that reports ledgered Runs not on the coordinator's open list (U-004), and V2 sets its own abandonment triggers (V2:30-37). What V2 gets right: isolation and bounded lifetime are real engineering values, and a mechanism-free "never" rule is brittle if the owner genuinely wants a second Run.

## Strengths claimed (Variant 1)

1. The 755 failure is a many-Run failure. A session reads only the inbox of the Run it is bound to; with several Runs a worker question went unread about 10 hours (V1:11; AR:11, AR:34). With one Run the class cannot occur; with many it is detected at best.
2. The contract is already written for one inbox. "Shared by every wait on one Run inbox" (`WORKER-CONTRACT.md:106`) and "one wait per Run inbox" (`:219`) are cited by both variants (V1:12, V2:24). Many Runs require a second wait that the repo has not shown can exist.
3. Every existing reader is single-Run and works unchanged: `/sc:sweep` binds the one Run from `run-current` (`cli/sweep/commands.py:266-281`), the observer reads one named Run (`cli/observe/commands.py:75`, `:491`), closeout searches only the bound Run (`settle.sh:1126-1178`) (AR:13, AR:15, AR:17; V1:13). AR itself says that under one Run "the existing contract, sweep, ledger, observer and closeout all work unchanged" (AR:32).
4. Observation cost stays flat; under many Runs it multiplies per Run (AR:25, AR:34; V1:14), and the extra reads buy nothing for the unread-inbox risk because neither sweep nor ledger reads messages (AR:25).
5. Smallest enforceable change. The launch guard already blocks `run-create` and `run-use` for launched agents (`launch-level-guard.sh:499-501`; AR:18); the gap is the coordinator and a person's own session (AR:23). A contract rule plus a phrase-pinned test closes it. The many-Run route needs new code in sweep, observer and closeout, plus a naming and ownership scheme (AR:34, recommendation AR:39).
6. The restart path is defined: bind to the existing Run with `run-use`, never create a new one (V1:5, DA:40 U-001). The 59 earlier Runs the issue reports (AR:14, V2:28) are what an undefined restart path produced.
7. The abandon triggers are concrete and testable (V1:27-33), including the one that matters most: if the disposable `run-use` test shows lost messages, V1 gives up.

## Weaknesses identified in Variant 2

1. Its central mitigation rests on an UNVERIFIED fact. "One wait per open Run inbox" only works if one coordinator can hold two bindings, which V2 itself marks UNVERIFIED (V2:24, V2:43) and whose failure it says makes "the cap one and this position collapses" (V2:24, V2:32). The evidence on file (AR:11: "a terminal binds to only one Run at a time") points the other way. V2's policy is therefore a conditional on the exact thing in doubt.
2. Its preconditions make the policy empty today. No second Run may exist until closeout passes `--run` and the observer names every Run (V2:26-27), and both are "outside this issue" code changes (AR:24). Until they ship, V2's rule reduces to V1's rule, but with an exception clause that invites use before the preconditions are met.
3. The "small fixed number" of open Runs is undefined and left to the owner (V2:9). A cap whose value is missing cannot be tested by a phrase-pinned test or any other check.
4. Its sprawl enforcement is detection, not prevention: "A mechanical block for the coordinator does not exist" (V2:28). That is the same enforcement level as V1's, yet V2 adds the open-list, owner, end-condition, ledger row and wait per Run to maintain. More rules with the same weak enforcement means more places to drift. The history it cites (59 Runs, AR:14) argues for fewer permitted creations, not a richer permission scheme.
5. Several of its main arguments are admitted inference: blast radius (V2:16, V2:47), per-task history (V2:18 "partly inference"), unbounded growth (V2:17 "inference from Finding 6"), lineage and size (V2:19 "Inference"). Its sourced argument 5 (ledger and sweep already list many Runs, V2:20) shows only that listing works, and AR:25 says listing does not read messages, so it does not answer the unread-inbox failure.
6. The per-task history point is answered by existing ids: every message is checked against the sender's Task ID and Dispatch ID (`WORKER-CONTRACT.md:109`) and notes keep one line per message ID (`:107`) (V1:20). AR:27 calls the mixing "a cost of one Run, not of the code", and it is a documentation cost, not a failure.
7. "Closing and ledger-marking a Run as done so the sweep skips it" (V2:25) is not shown to exist. AR:28 says the repo has no close or archive path and nothing in the files shows the sweep honours a "done" mark. UNVERIFIED.

## Concessions

- Blast radius is real. A stuck handler delays the whole batch (`WORKER-CONTRACT.md:106-107`), and V1's answer ("a slow handler is a coordinator defect", V1:22) is a mitigation, not a proof. V1 does not remove the stuck-consumer risk; it argues that splitting Runs would not remove it either unless a wait exists per Run.
- A single Run has no close or archive path (AR:28), and V1 offers only a rollover trigger (V1:24). The trigger conditions for rollover are still undefined beyond "fenced consumer or Run size" (DA:41).
- V1's restart story is UNVERIFIED: whether `run-use` loses queued messages is untested (V1:25, V1:37; AR:26). V1's claim 3 is only as good as that test.
- `consumer_fenced` behavior is not described in the source material, so V1's fenced-consumer mitigation (V1:21) is a guess.
- V1's argument 6 (rule simplicity) is stated as inference (V1:16, V1:42).
- V2's U-004 (a sweep check that reports ledgered Runs outside the coordinator's own list) and U-006 (the "stray Run twice in a month" abandon trigger) are useful and V1 should adopt them: under V1 the list has exactly one entry and any other ledgered Run is stray. This strengthens V1 rather than V2.
- A-006 below applies to V1 equally: rule obedience is untested.

## Shared assumptions

| ID | Verdict | Reasoning |
|---|---|---|
| A-001 | QUALIFY | One bound Run per terminal is stated in the issue and in AR:11, but nobody has tested it here. V1 does not need it to be absolute: even if a second binding were possible, one Run needs no second wait. V2 needs it to be false, so the test favours V1 either way. |
| A-002 | ACCEPT | The project (repository) is the natural unit: the ledger, the issue pipeline duties and the coordinator duties are all per project (AR:19). A rule per coordinator session would give a restart the freedom to create a new Run, which is the original failure. |
| A-003 | QUALIFY | One coordinator with one wait loop holds for the current contract (`WORKER-CONTRACT.md:219`). The owner has talked about a narrow orchestrator plus separate conversation agents (memory note, dashboard goal), so this may change; UNVERIFIED for that design. The rule should name the coordinator role, not a session. |
| A-004 | QUALIFY | Both cite AR:28 and neither opened `docs/user-guide/run-ledger.md` (V1:41, V2:44 as UNVERIFIED). It is probably right, but a one-line read is needed before the rule leans on it. It affects V1's rollover design and V2's "end a Run per objective" more than the core question. |
| A-005 | QUALIFY | V2 says it did not open the files (V2:46) and V1 relied on AR. Line numbers are probably right but unchecked. I have not checked them either. The rule text should cite functions or phrases, not lines. |
| A-006 | QUALIFY | The 2026-11-23 failure happened with no rule (DA:56), so obedience is untested. That is why V1's phrase-pinned test and the launch guard matter, and why a stray-Run check (V2's U-004) should be added to V1. The risk applies equally to both variants, and it is smaller for a one-line "never create a Run" than for a four-condition rule. |

## Per-point verdicts

| Point | Superior variant | Confidence | One-line evidence |
|---|---|---|---|
| S-001 | Neither (tie) | 50% | Same five sections (DA:13); no substantive difference. |
| S-002 | V1 | 65% | A hard rule with an owner-decision exception is easier to pin in a test than a four-condition allowance whose cap value is missing (V2:9). |
| C-001 | V1 | 75% | AR:32 says one Run works with all existing code unchanged; V2's second Run is unsafe until code outside this issue ships (V2:26-27). |
| C-002 | V1 | 80% | The failure is the bound-Run limit (AR:11, AR:34); V2's fix depends on two bindings, UNVERIFIED (V2:24). |
| C-003 | V1 | 58% | Replay blocking is real (`WORKER-CONTRACT.md:106-107`), but without a live wait per Run a split Run's inbox is unread, which is worse; V2's own cap collapses to one (V2:24). Close call. |
| C-004 | V1 | 85% | Closeout is Run-blind (`settle.sh:1126-1178`, AR:17, AR:24); V2 concedes it needs a code change first (V2:26). |
| C-005 | V1 | 58% | V2's per-objective ending needs a close or ledger-done mark that is not shown to exist (AR:28, V2:25); V1's rollover trigger is also vague (V1:24). Both weak. |
| C-006 | V1 | 85% | Cost multiplies per Run (AR:25); V2 concedes cost is "unmeasured" (V2:25) and caps it. |
| C-007 | V2 | 62% | Stray-Run reporting in the sweep (U-004) adds detection V1 lacks; V1 should adopt it with a list of one. Neither has a mechanical block (AR:23, V2:28). |
| X-001 | V1 | 75% | With one binding per terminal (AR:11) the failure cannot be prevented across several Runs; V2's yes is conditional on an UNVERIFIED second binding. |
| X-002 | V1 | 62% | Task and Dispatch ids already separate work inside one Run (`WORKER-CONTRACT.md:109`); V2's single-read post-mortem is a convenience, partly inference (V2:18). |
| X-003 | V1 | 55% | A slow handler is a coordinator defect (V1:22), but V2 is right that replay makes one stuck handler block the batch; the dispute turns on whether splitting helps without a wait per Run. Near tie. |
