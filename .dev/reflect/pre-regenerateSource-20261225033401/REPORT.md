```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.77
citations_total: 51
citations_revalidated: 49
citations_dropped: 2
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the review of the second plan for issue 1368 (keep the Coordinator branch up to date with master in every workspace). The first plan failed its review and was rewritten once. Two independent reviewers read the rewritten plan against its specification, their reports were debated and merged, and every file-and-line reference was re-read.
What each answer does: No answer needed. The plan fails this review; its six blocking findings are repaired on a copy of the plan, and the repaired plan is reviewed again.
Risks: Nobody ran a command, so every statement about how git behaves (findings F5, F9, F11) is reasoned, not tested. The live schedule was read once, by the session running the review. The two reviewers' model identities could not be confirmed. The schedule line behind finding F1 belongs to a trial that the runbook plans until 2027-01-06.

> **Citation budget: sampled mode**
> - `citations_revalidated: 49` : every one of the 51 citations was re-read (the sample is the whole set); 49 hold, two of them a few lines off.
> - `citations_dropped: 2`
> - `citations_dropped_extrapolated: 2`
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## Verdict

**FAIL.** 13 merged findings: 6 blocking, 6 medium, 1 note. Plan reviewed: `.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md` (sha256 4731e87e36b4594dfc39d1c1ad49e289445f2a2788006821649c2eeae2c7bcb9). Spec: `source.md` in the same folder ("source line N" below).

Coverage: the three labelled requirements are named by the plan's `Covers:` lines (parsed coverage 1.00). With the 34 unlabelled requirement sentences the union coverage by the word rule is 0.62 and the labelling is sparse (`parsed-sparse`); read by meaning, only the row "updated automatically" (INF-001) is a real gap, and the plan states that gap itself (plan line 21).

## Findings

Grades follow the merged card `adversarial/merged-reflection-card.md`; ids are its ids. No finding was dropped by the re-read.

| Id | Grade | Finding | Plan lines |
|---|---|---|---|
| F1 | Blocking (Safety) | The update takes the engine lock named after the Coordinator checkout, but the scheduled engine job runs Coordinator code while locking the folder it scans (the main checkout). The two never exclude each other and the planned tests still pass. | 96, 107-109, 45 |
| F2 | Blocking (Decision) | The plan's git filter allows only six git commands as first argument, but the update call starts with `-c merge.autoStash=false`. Every update raises before git runs. | 62, 96, 111 |
| F3 | Blocking (Decision) | The check that superclaude still starts uses whatever Python runs the command, not one tied to the updated checkout, and importing the command line loads only one of the engine's three modules. Broken new code can be reported as starting. | 96, 110, 128 |
| F4 | Blocking (Safety) | The command's own time limit can kill the update part way, leaving mixed files and a leftover git lock, and the command then exits 3 and prints nothing. No test covers it. | 45, 62, 126 |
| F5 | Blocking (Decision) | The acceptance check "the word index appears in the test file" cannot prove that status leaves the git index alone, and no listed test fails when that protection is removed. | 66, 70 |
| F6 | Blocking (Decision) | The test that nothing calls the update searches only `src/superclaude/` minus the command's own folder, so a caller in `scripts/`, `.github/` or beside the command would pass. | 22, 128, 135 |
| F7 | Medium | The page and the user guide say this command group writes only its own small state files, and the user guide's exit-code list lacks code 6; the plan's edit of the user guide (line 145) does not correct either. | 36, 145 |
| F8 | Medium | The branch is checked before the locks are taken and not again once they are held. | 96 |
| F9 | Medium | A tracked file deleted locally and not staged has no test; git would likely restore it without refusing (not run). | 41, 100-111 |
| F10 | Medium | The ledger-lock sentence (copied from source line 70) is untrue of the scheduled `sweep ledger --add` job that runs Coordinator code, and the lock is held through the start check, so an `--add` call can time out. | 45, 96 |
| F11 | Medium | The page is told a fetch updates only the remote-tracking reference; it also writes `FETCH_HEAD` and downloaded objects. | 42 |
| F12 | Medium | A fetch that times out has two outcomes: `fetch-failed` on one line, exit 3 with nothing printed on another. | 64, 126 |
| F13 | Note | "Adds no absolute path" beside a required absolute install path. | 36, 38 |

## Corrections the plan needs (blocking findings only)

These are the debated remedies, with the evidence validator's adjustments applied. A repair that follows them answers the design inputs listed further down.

**F1.**
- `branch-update` takes a required option `--engine-root` (the folder the scheduled engine job scans; it must exist; no default) and `fast_forward` takes `engine_root`. The lock is `tick_lock(root_key(<resolved engine root>), state_home)` (`src/superclaude/cli/engine/schedule.py:30`, `src/superclaude/cli/engine/state.py:127-129`, `src/superclaude/cli/engine/worker.py:556-562`).
- The printed answer of `branch-update` gains the key `engine_root`.
- Tests: the engine-busy case holds the lock of an engine root that is a different folder from the checkout; one case shows that holding the lock keyed on the checkout path does not give `engine-busy`; the both-locks-held case uses the engine root's key.
- The page's Limits text says: the engine lock only stops an update from overlapping a tick that already holds the lock for that folder; a job loads its code before it asks for a lock, so a job that starts during an update can load a mix of old and new files; the state folder must be the scheduled job's own (the default, unless `--state-home` is given); a job started with `--workspace` takes one lock per project and is not covered. No sentence may say that the locks keep a job out.

**F2.**
- No `-c` setting in the update call. The call is `merge --ff-only --no-overwrite-ignore --no-autostash origin/<target>`, passed through the unchanged filter.
- The recording test asserts that every `merge` call carries all three options. The case with `merge.autoStash` set to true in the clone stays.

**F3.**
- `branch-update` takes the option `--python` (default `<worktree-path>/.venv/bin/python`) and `fast_forward` takes `python`.
- Before any lock is taken: that interpreter must exist and, run in a new process with the checkout as working folder, must report that the `superclaude` package it finds lies inside the resolved checkout path (found without importing the command line). Otherwise the result is `updated` false with the new reason `start-check-unavailable`, nothing changed and no lock taken.
- After the update the default check runs that interpreter in a new process with the checkout as working folder, imports `superclaude.cli.main` and calls `superclaude.cli.engine.registry.modules()` (which imports all three engine modules, `src/superclaude/cli/engine/registry.py:23-31`), with a time limit of 60 seconds. A non-zero exit or a timeout gives `starts` false.
- `start_check` stays a test-only argument of the function; when given it replaces both checks. The command has no option for it.
- Tests: no interpreter at the default path gives `start-check-unavailable` with the head commit unchanged and no lock file created; an interpreter whose `superclaude` lies outside the checkout gives `start-check-unavailable`; a clone holding a small stand-in `superclaude` package (with `cli/main.py` and `cli/engine/registry.py` whose `modules()` imports one module) is updated by a commit that makes that module raise on import, giving `updated` true with `starts` false; the same stand-in with a harmless commit gives `starts` true.
- The page lists the reason `start-check-unavailable` and the option `--python`.

**F4.**
- Every git call except the update call has a time limit of 10 seconds; the update call has its own limit of 300 seconds.
- When the update call times out, the function reads the head commit and returns an answer with the new reason `merge-interrupted`: `updated` is true only if the head commit differs from `from`, `to` is null if the head cannot be read, `starts` is null, and `detail` says files may be a mix of old and new and a git lock file may remain. The command prints the line and exits 6. Exit 6 then means: the checkout needs a person.
- The page gives eleven reasons (the nine, `start-check-unavailable`, `merge-interrupted`). It promises "nothing changed" for `git-refused` only when git itself refused. Limits text adds: an interrupted update can leave mixed files; a command killed from outside prints nothing and releases both locks while git may still be writing; while an update holds the locks, engine ticks for that folder are skipped and a `sweep ledger --add` call can time out. Handing the lock to the git process is not built.
- Tests: a patched filter that raises a timeout at the update call gives the reason `merge-interrupted` with `from` set; the command test prints that line and exits 6.

**F5.**
- One named test changes the modification time of an unchanged tracked file as its last setup step, reads the bytes of the index file (its path asked from git), calls `branch_state`, and asserts the bytes are identical. As a control the same test then runs a plain `git status` and asserts the bytes differ.
- The state tests keep their before-and-after comparison of the index bytes. The acceptance criterion names these tests instead of counting the word "index".

**F6.**
- The test names the places it reads (`src/`, `scripts/`, `plugins/`, `.github/`, `Makefile` and the tracked settings file under `.claude/`), asserts each exists and that files were read, and searches them for `branch-update` and `fast_forward(`.
- Inside `src/superclaude/cli/coord_standing/` it allows only the definition in `branch.py` and, in `commands.py`, the `branch-update` command with exactly one call of `fast_forward(`.

## Evidence validator result

51 citations re-read, 49 hold, 2 dropped, 0 findings dropped.

- Dropped: F3's use of `src/superclaude/cli/engine/registry.py:13-31` as proof of what the command line loads (those lines say nothing about that); F11's use of plan line 64 (that line says "writes nothing except what the fetch writes").
- Off by a few lines, content matches: F4 `src/superclaude/cli/sweep/probes.py:470-479` (the card said 474-479); F5 "every state test" is plan line 70, not 83.
- F3 narrowed: importing `superclaude.cli.main` does load one of the three engine modules (the question relay, through `src/superclaude/cli/asks/commands.py:19`); the other two are not loaded. `engine status` also loads them (`src/superclaude/cli/engine/cli.py:176`), not only a tick. The defect stands.
- F10 is not a departure from the source: the plan copied the sentence from source line 70, so the source is wrong for the `--add` case. "Recorded late, not lost" holds for the hook's fallback (`src/superclaude/hooks/scripts/run-ledger-record.sh:14-17`) and is unproven for the scheduled line.
- F7 qualified: plan line 145 edits the user guide's opening paragraph, but not that sentence.
- F1: the cited schedule arrangement is a trial setup (`docs/developer-guide/sweep-engine-runbook.md:38`).

## Orchestrator fact check (F10)

Both debaters ended agreeing that the ledger sentence was sound. The session running the review read the live schedule (2026-12-25 04:03 UTC, read-only) and `src/superclaude/cli/sweep/ledger.py:697-719`: the scheduled job that runs Coordinator code is `sweep ledger --add`, which holds the lock for its whole read and write. F10 therefore stays, as Medium.

## Design inputs from the fault check of the debate

Faults in the obvious repair, to be met by the corrections above. The eight HIGH ones block the debate's convergence (`BLOCKED_BY_INVARIANTS`).

| Id | Severity | Input | Answered by |
|---|---|---|---|
| INV-001 | HIGH | Jobs load their code before taking any lock. | F1 (documented limit) |
| INV-002 | HIGH | An interrupted update has no place in the printed answers. | F4 |
| INV-003 | HIGH | An update that hangs holds both locks and stops other work. | F4 |
| INV-004 | HIGH | A command killed from outside prints nothing and releases the locks. | F4 (documented limit) |
| INV-005 | HIGH | The start check does not load all of the engine's modules. | F3 |
| INV-006 | HIGH | The checkout may have no usable interpreter. | F3 |
| INV-007 | HIGH | A wrong folder or state folder locks an unused lock. | F1 |
| INV-008 | HIGH | A wider caller search can still miss callers or pass on a missing folder. | F6 |
| INV-009 | MEDIUM | The recording test cannot see a setting the filter adds. | F2 |
| INV-010 | MEDIUM | The index test needs a control and the index path from git. | F5 |
| INV-011 | MEDIUM | A fetch may not refresh `origin/<target>`; git environment variables inherited from the caller could point git at another folder. | F11 in part; the environment-variable part is open |

## How the review ran

- Tier 2, panel engine, anthropic-only: reviewer 1 (analyzer, pinned `claude-sonnet-5-6`), reviewer 2 (qa, pinned `claude-haiku-5-5`). Calibrator: opus, blind, card scores 0.82 and 0.77.
- Identity: reviewer 1 reported itself as `claude-gw-tier1b[1m]`, reviewer 2 as ChatGPT. `identity_mismatch_suspected: true`; no claim of verified independence is made.
- Merge: `sc-adversarial-protocol` Mode A, depth standard, two rounds plus the fault check; base variant 1 by the tiebreaker (scores 0.8492 and 0.8606, margin under 5%, correctness 4 against 3); scoring validator passed twice; adversarial status partial.
- Evidence validator: 51 citations, 2 dropped. Citation pre-check of the reviewer cards: 43 checked, 0 flagged.
- Input drift: none (both input files have the same sha256 at start and at report time; tree hash 688c286ef56b5c6fd1345f274ff3b2cddb3949d0cf417b025ad743fd7835a72c).
- Not done by this review: no command, test or git call was run against the plan's design.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 51` = 0.00

## Recommendations

### Recommendation R-001: Repair the six blocking findings on a copy of the plan

- **File:** `.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md` (repaired on a copy and placed as a new package, never edited in place)
- **Change:** Apply the corrections listed above for F1 to F6.
- **Verifier:** the plan gate on the repaired copy and a re-review with no blocking finding.
- **Linked deviation(s):** none (pre-execution review); findings F1 to F6
- **Priority:** P0

### Recommendation R-002: Repair the medium findings in the one medium pass

- **File:** the repaired plan
- **Change:** Correct the page and user-guide sentences and the exit-code list (F7), re-check the branch once the locks are held (F8), add a test for an unstaged local deletion (F9), make the ledger sentence true for the `--add` job and release that lock before the start check (F10), widen the fetch sentence (F11), give a fetch timeout one outcome (F12).
- **Verifier:** the final review.
- **Linked deviation(s):** none; findings F7 to F12
- **Priority:** P1
