4c7b5261843f21454ceb52ec0962386c8ae8a7c9 tree=none
T15.AC1 met (error table and error-codes.json agree, 38 rows)
T15.AC2 met (Backlog exception, --status not read-only, status --run output, default run root)
T15.AC3 met with F3.1
T15.AC4 unmet in part: F1.1, F4.1
T15.AC5 met
F1.1 sev=blocking trigger=B1 ac=T15.AC4 at=tests/skills/test_iteration_plan_protocol.py:1097 anchor="Each added condition has a phrase and a paired negative that fails when it is dropped" chk=y,n,n,y family=wave-cell-unpinned fix=add a SKILL_PHRASES entry for each changed wave cell first=start origin=new: the changed wave cells of seven rows have no phrase, so putting a wave back passes every test
F2.1 sev=blocking trigger=B4 ac=scope at=docs/designs/sc-iteration-plan.md:778-784 anchor="where a design sentence states what a corrected ref or error row says, patch the design files in place with the same edit" chk=n,y,n,y family=design-copy-not-patched fix=patch the by-wave list in both design files first=start origin=new: the by-wave list still states waves that contradict SKILL.md
F3.1 sev=minor trigger=none ac=T15.AC3 at=drift-sweep-i2d.md:424 anchor=ledger line 424 chk=n,y,n,n family=ledger-dangling-ref fix=add the fixes line first=start origin=new: the ledger sentence pointed at a line that did not exist
F4.1 sev=minor trigger=none ac=T15.AC2 at=tests/commands/test_iteration_plan_command.py:704 anchor="name the default run root in the user guide Output line" chk=y,n,n,n family=wave-cell-unpinned fix=pin the Output line first=start origin=new: the guide Output line had no phrase
F1.1 resolved
F2.1 open
F3.1 sev=blocking trigger=B2 ac=scope at=docs/designs/sc-iteration-plan.md:781 anchor=src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md:65 chk=n,y,n,n family=design-copy-not-patched fix=remove "; also 7" from the E-ITER-CYCLE entry in both design copies first=start origin=new: both design copies said E-ITER-CYCLE is also raised at wave 7, but a wave 7 cycle is a failure with no code
F3.2 sev=note trigger=none ac=scope at=docs/designs/sc-iteration-plan.md:781 anchor=SKILL.md:146 chk=n,n,n,n family=design-copy-not-patched fix=add the take-over cause first=start origin=new: omission (fixed)
F3.3 sev=note trigger=none ac=T15.AC2 at=src/superclaude/commands/iteration-plan.md:35 anchor=workers.py:611 chk=n,n,n,n family=take-over-condition fix=add the wave backup condition first=start origin=new: omission (fixed)
F3.4 sev=note trigger=none ac=scope at=SKILL.md:72 anchor=iterplan.py:2448 chk=n,n,n,n family=read-only-wording fix=say reads GitHub only first=start origin=new: ready-check writes ready-check.md (fixed)
