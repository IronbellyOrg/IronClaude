review: final, outside the 4-review cap

## In plain words

Background: this is the last review of the plan for the program that runs one unattended job, after one repair to its note about what the two paid proof runs can show.
What each answer does: Correct the two lines and the plan states what you are really accepting. Approve as it stands and you should expect that a second required fact may stay unrecorded.
Risks: after both paid runs, the source's fourth acceptance check may be short two facts when you agreed to one.

## Evidence: changed lines compared

I checked both baseline lines against the baseline file and both new lines against the placed plan.

BEFORE (baseline)

```
< slug: TASK-WF-plan01RunnerRege-20261226-145928
< - The Source's acceptance checks that need a real model run (one real J1 run, the forced repair run, and the four facts read from them, except the Bash time limit variable, which these runs do not settle, M5) are completed by the coordinator's two runs and written into the table of `PROOF.md` after this plan; this plan delivers everything those runs need and proves it with the fake `claude`.
```

AFTER (candidate)

```
> slug: TASK-WF-plan01RunnerRege-20261226-151043
> - The Source's acceptance checks that need a real model run (one real J1 run, the forced repair run, and the facts read from them) are completed by the coordinator's two runs and written into the table of `PROOF.md` after this plan; this plan delivers everything those runs need and proves it with the fake `claude`. One check is narrower than the Source (R1:F1): acceptance check 4 asks for four facts from the real run, these runs can settle only three, and which environment variable sets the Bash tool time limit stays open (M5); the coordinator accepts or refuses this when approving the plan.
```

The first change is only the package's new name.

## Findings

**F1. Blocking (Decision):** the narrowed check promises one fact more than the runs are sure to deliver. `origin=changed`.

- **Affected action:** your acceptance or refusal of the narrowed fourth acceptance check when you approve the plan.
- **What is wrong:** `source.md:27` requires four facts "from the real run", including "which record marks a service error". A service error means the model service fails, for example on a rate limit or a sign-in error.
- **Why the count is unsupported:** neither the normal J1 run nor the forced repair run causes such an error, and no task in the plan does. Plan line 198 lists the record among things to read in the run folder, with no wording for the case where no error happened.
- **Same reasoning the plan already uses:** line 198 leaves the Bash time limit variable open because "neither run exercises that limit". That is just as true of service errors.
- **What goes wrong:** you accept one open fact. Unless an error happens by chance, the runs end with two, and the second was never accepted.
- **The judgement behind the grade:** "can settle" is literally true if it means "might". I graded on what you are asked to accept, which names only one fact as open.
- **History:** the old wording implied the same thing, and the new sentence states it as a count. The second review raised the matching problem for the Bash variable, and its repair was to say the fact stays open.
- **Fix:**
  - Line 22: say two facts are sure (whether a cost is reported, whether the proxy log names the served model). The service-error record is settled only if an error happens to occur, and the Bash variable stays open.
  - Line 198: the service-error table row reads `no service error occurred in these runs` when none did.
  - No new way of forcing an error is needed.

## Still unresolved from the earlier review (reported, not re-graded)

- **Medium, its finding F2:** plan line 23 still files the test evidence under an older package name (`...-141143`), while the package is now `...-151043`. This was not part of the repair.

## What I covered

- The two changed lines, the whole placed plan, the source, the previous review report and the "Findings block" and "Never" rules.
- The parts the changed sentence depends on: the proof note task (line 198 and the sections after it), the source's acceptance checks, and the "not verified here" list in the design (`design-spec.md:238`), which leaves the service-error record to this part's real run.
- The second review's repair instruction for the Bash variable.
- Not done: nothing was run, the file hashes were not checked, and the earlier Medium and Note findings were not rechecked.
- Delivery: a session guard blocked sending this to the team lead as a message, so it exists only as this reply.

Paths:

- `/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-151043/TASK-WF-plan01RunnerRege-20261226-151043.md`
- `/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-151043/source.md`
- `/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/reflect/rereview-plan01RunnerRege-20261226151500/REPORT.md`

verdict: FAIL

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "acceptance check 4 asks for four facts from the real run, these runs can settle only three", "anchor2": "which record marks a service error; which environment variable", "refs": ["source.md Acceptance checks 4"], "claim": "The coordinator accepts one open fact, but neither paid run causes a service error, so the service-error record is likely to stay unrecorded as a second, unaccepted gap."}
```
