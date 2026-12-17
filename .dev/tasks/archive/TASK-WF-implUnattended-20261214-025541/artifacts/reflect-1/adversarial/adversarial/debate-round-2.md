## Round 2: Rebuttals

### Variant A Rebuttal

**Response to criticisms.** Variant A remains right about its four execution blockers, but its card was incomplete and two classifications need correcting.

1. The missing explanation input (R2-F2) is a real omission in A. The helper must preserve the executor's proposed acceptance, reason and cost if wrong; the plan requires that content (plan:66, :88; source.md:83-89) but defines no input for it. Accepting descriptive text does not mean trusting it to authorize continuation or choose the status. Keep it as a separate Blocking finding.
2. The missing plan input stays Blocking, not Medium. The plan requires the total task count to come from the ledger (plan:66) while preflight forbids creating a ledger and still requires the plan hash and total count (plan:95-100). Following both is impossible; repair changes the stated source of those facts and defines the no-ledger path.
3. The mirror problem is an ordering defect, not an owner decision (test_implement_commit_option.py:136-138; plan:136, :225-233). A's Blocking grade stands; its "Decision" label does not.
4. A's four Blocking grades do not justify making every merged finding Blocking. B found smaller coverage and interface gaps that deserve Medium or Note. A also missed the line-budget risk; B's claim that overflow is inevitable needs qualification.

**Updated assessment** (merged retains the evidence under one finding, not counted twice):

| Finding | Keep | Grade | Merge note |
|---|---|---|---|
| R1-1 missing plan input and no-ledger handling | Yes | Blocking | Merge with R2-F3; cover early refusals, preflight and incomplete ledgers |
| R1-2 nested-command test updates | Yes | Blocking | Merge with R2-F1; both expected-nesting definitions |
| R1-3 mirror refresh after tests that need it | Yes | Blocking | Separate ordering defect; replace "Decision" with an execution-order classification |
| R1-4 resume command versus the guard | Yes | Blocking | Separate plan fix; preserve the existing confirmation-recording checks; do not weaken the guard |
| R2-F1 | Yes, merged | Blocking | Duplicate of R1-2 |
| R2-F2 no input for the stop explanation | Yes | Blocking | Separate; define the descriptive-text input; test fix-or-resume wording when acceptance is ineligible |
| R2-F3 | Yes, merged | Blocking | Duplicate of R1-1; raised from Medium |
| R2-F4 index.lock input | Yes | Medium | Define how the caller supplies the outcome and lock path without a new STOP code; keep the wait-and-recheck rule (WORKER-CONTRACT.md:46) |
| R2-F5 grammar-example test | Yes | Medium | Required by source.md:256; plan:69 compares only shared patterns |
| R2-F6 model-run behaviour proved by text pins | Yes | Note | Verification limit, not a demand for a live run in this plan |
| R2-F7 banned `=` prefix forms in parse | Yes | Note | Wave 0 still rejects them afterwards |

**Open disagreements.** The grade dispute over the missing plan input is resolved (both support Blocking). Two conclusions need agreement: (a) whether the resume repair needs the owner; A: no new owner decision, because the existing contract already separates recording the person's confirmation from executing the command (WORKER-CONTRACT.md:349-351); (b) whether line growth is a demonstrated blocker; A: the cap and remaining space are verified (cap 230 = 215 + 15, test_implement_commit_option.py:18-19, :129-131; SKILL.md has 221 lines, leaving 9) but "ten statements necessarily mean ten added physical lines" is not accepted; keep an explicit line-budget concern as a Medium finding, do not claim an observed failure, and do not silently raise the cap.

**New evidence.** A normally formatted Task 7 adds a heading, ten statement lines and a STOP row (12 lines, reaching 233 before Task 8's clauses). A mechanically compressed layout can fit at 230 (one heading, one long paragraph, one STOP row, six single-line clauses, no blank lines): physically possible, not readable or tested. The resume conflict needs a plan fix: (1) the guard runs first and refuses a converted command without the flag; a worker cannot repair its brief after refusal (WORKER-CONTRACT.md:16-22); (2) confirmation recording is already a separate preparation step: after the guard passes, the designated worker checks and records the person's relayed confirmation before running its command line (WORKER-CONTRACT.md:349-351); (3) the unattended command can consume the existing record without writing it (source.md:89). Therefore repair the plan's requirement to keep the resume command flag-free: keep the authorized preparation step outside the unattended invocation, then run the command with its required unattended arguments, preserving every eligibility check, refusal outcome and same-worktree requirement (WORKER-CONTRACT.md:355-365). An owner decision would be needed to weaken those protections, not to reconcile the plan with this separation.

**Final concessions.** A missed the explanation-input blocker and B's smaller gaps. A's "Decision" labels overstated the need for an owner ruling. Both original cards missed the line budget; B correctly raised the risk but overstated the proof of unavoidable overflow. B's coverage audit should survive the merge without turning already-covered matrix omissions into duplicate findings. No files were changed and no tests were run.

