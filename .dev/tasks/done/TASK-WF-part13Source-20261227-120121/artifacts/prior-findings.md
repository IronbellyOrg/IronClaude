review: external (coordinator), of TASK-WF-part13Source-20261227-114912

Source of the findings: the coordinator's message msg_75675636000c of 2026-12-27, answering msg_70919754009d. The coordinator's verdict: not approved, one blocking fault. The three items the coordinator called minor are graded here as blocking by consequence, because the coordinator asked for them in the new plan and each can let the guard allow more than it should or leave a stated test impossible.

## Findings

**F17, Blocking (Safety): the second copy can exit 0 without checking anything, and the plan reads 0 as allowed.** Before the launch record is read (line 373) the exit handler (lines 163 to 168) turns any failure into exit 0, so a failed fork at line 179 or 195, or a dead `cat` (jq succeeds on empty input and line 398 exits 0), lets the command run; so does a script file that is empty or half rewritten during a reinstall.
Fix: the second copy says "allowed" with its own status, 10, and only from the final allow point (line 1007); it knows it is the second copy from its `--child` argument; the exit handler passes status 10 only in the second copy. The first copy allows on 10, refuses on 2 and treats every other status, 0 included, as "could not check" (class `BIG`). Add a test with a fake `timeout` in the tool folder that exits 0 without running anything: the command must be refused.

**F18, Blocking (Safety): the old and new quote scan comparison leaves out the separators the function looks for.** Without `&`, `|`, `(`, `)` and a new line in the compared characters, a rewrite that loses one of them passes and the guard refuses less.
Fix: add them to the compared characters (all of them for strings of length 1 to 4; the five characters of the plan stay for length 1 to 5).

**F19, Blocking (Decision): the piece size is not stated to be set outside the function, so the test cannot change it.**
Fix: set `LL_PIECE=512` as a variable outside `ll_quoted_sep`; the test sets it before it runs the cut-out function.

**F20, Blocking (Safety): a 4 second limit leaves the first copy 1 second, which a loaded machine may use up, and then the hook is killed and the command runs.**
Fix: the limit is 3 seconds (`LL_LIMIT_S=3`), which leaves 2 seconds; the deadline cases still assert under 5 seconds.

## Findings block

```findings-v1
{"id":"F17","severity":"CRITICAL","blocking":true,"category":"safety","anchor":"0 exits 0; 2 is passed through","refs":[],"claim":"The second copy can exit 0 without checking and the plan treats 0 as allowed."}
{"id":"F18","severity":"MAJOR","blocking":true,"category":"safety","anchor":"is run by `bash` on every string of length 1 to 5","refs":[],"claim":"Separators are not among the compared characters."}
{"id":"F19","severity":"MAJOR","blocking":true,"category":"unpassable-check","anchor":"with the piece size set to 1, 2 and 512","refs":[],"claim":"The piece size is not stated to be settable from outside the function."}
{"id":"F20","severity":"MAJOR","blocking":true,"category":"safety","anchor":"LL_LIMIT_S=4","refs":[],"claim":"One second may be too little for the first copy on a loaded machine."}
```
