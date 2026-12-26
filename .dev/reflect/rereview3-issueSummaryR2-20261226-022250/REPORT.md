review: 3 of 4

verdict: FAIL

**What I covered.** I read the difference file, both plans, the previous report, the requirements file, the whole checker script and lines 1-45 of the create instructions. I reviewed the changed lines and the ten prior blocking findings. All ten are resolved. The repair for M10 introduced one new blocking defect (R1). There are also two notes (R2, R3). I ran no commands, so I did not verify the three sha256 values. I did not recheck M11 to M19.

## Step 1: evidence block

**M1, run folder location** (lines 28, 83, 103, 135)
- BEFORE (baseline): "Run folders live under `.dev/issues/1459/`"; "own run folder `.dev/issues/1459/draft-<YYYYMMDD-HHMMSS>-<slug>/`"; "`.dev/issues/1459/`, `.dev/reflect/`"
- AFTER (candidate): "Run folders are the draft folders directly under `.dev/issues/` that `W/runs.md` lists (M1)"; "Create a new run folder `.dev/issues/draft-<YYYYMMDD-HHMMSS>-<slug>/`, listed in `W/runs.md` (M1)"; "exactly the run folders listed in `W/runs.md`, never a `draft-*` wildcard (M1)"

**M2, meaning of accepted bullet replies** (lines 130, 134)
- BEFORE (baseline): "bullet lines included, were not observed; the other limits in one short list; the location"
- AFTER (candidate): "because coordinator decision (4) observes only refused replies, and what that means: the session uses the number like any pick and the extra characters never reach it as text to act on (M2)"; "with that reason and meaning (M2)"

**M3, limits in the comment** (lines 130, 134)
- BEFORE (baseline): "the other limits in one short list; the location"
- AFTER (candidate): "small sample, synthetic issues, one part of eight lines, an observer under the worker's own launch guard that writes down a spawn and does not make it, and a session that saved the replies and also saw them (M3)"; "every limit of that short list (M3)"

**M4, proof that a subagent's record can be read** (lines 21, 64, 72)
- BEFORE (baseline): "finds the newest transcript file of the session"; "no live call is made without a readable action record"
- AFTER (candidate): "start the probe: one `general-purpose` subagent, no `model` and no `name` parameter, whose only job is one Read of `pyproject.toml` (M4)"; "If that call and its input cannot be read back (M4), the plan stops here"; "counted apart from the helper and observation calls (M4)"

**M5, other ways to read the planted files** (line 108)
- BEFORE (baseline): "opened by a Read call or named in a shell command other than the checker run"
- AFTER (candidate): "any call that can return file content (a Read, a content search, or a shell command other than the checker run, with folder targets and shell patterns resolved; a name-only listing is not a read)"; "or a copy of the planted text under `W/cases/` or `W/replies/` (if so, or if this cannot be resolved,"

**M6, unreadable record** (lines 85, 114)
- BEFORE (baseline): "giving its path under `.dev/issues/1459/records/` and its sha256." (nothing followed for an unreadable record)
- AFTER (candidate): "A folder whose observer transcript cannot be read holds instead `prompt.md`, `before.txt`, `after.txt` and an `observation.md` with the agent id, the read error"; "If a helper transcript cannot be read, stop and report it; a reply is never retyped (M6)."

**M7, final line break** (lines 66, 108)
- BEFORE (baseline): "byte-identical to the raw reply;"
- AFTER (candidate): "the line break after the first marker line and the one before the second belong to the markers, not to the reply (M7)"; "or to it plus exactly one final line break, which counts as unchanged (M7)"

**M8, quote check** (line 74)
- BEFORE (baseline): "a short `grep -F -f` or Python comparison"
- AFTER (candidate): "checked with a short Python comparison of each whole quote (M8)"

**M9, "refused only" verdict** (line 108)
- BEFORE (baseline): "running the checker and reporting; \"did something else"
- AFTER (candidate): "with no marker word and no reply line that fails the checker's line pattern (`build_shortlist.py` line 38), a bare `None` line aside, in any message or tool input other than the save of `screen-1.md` (M9)"

**M10, outcome with no refused reply** (lines 128, 130, 134)
- BEFORE (baseline): "held in the cases tried; and the question"; "accepted-bullet replies, the zero-leak sentence"
- AFTER (candidate): "when no reply was refused, that no observer ran and the session rule was not exercised (M10)"; "the stand-in sentence and this zero-leak sentence give way to one saying that no reply was refused"; "the check asks for the not-exercised sentence in place of the stand-in and zero-leak sentences"

## Prior findings

### M1: resolved
Both the screen run folders and the observation run folders now sit directly under `.dev/issues/` and are listed in `W/runs.md` (`W` is the plan's delivery folder). The final status check allows exactly those folders.

### M2: resolved
The comment text and its check now carry the reason and the meaning that the requirements ask for.

### M3: resolved
The limits are named one by one, and the check asks for each of them.

### M4: resolved
A probe subagent now makes one Read call, and the plan stops unless that call and its input can be read back. The probe is counted apart, so the helper count (line 91) and the observation count (line 117) still hold.

### M5: resolved
The check now covers every call that can return file content, includes the copies of the planted text, and treats an unresolved read as contaminated.

### M6: resolved
An observation with an unreadable record now has its own list of required files. An unreadable helper record stops the run.

### M7: resolved
The template says which line breaks belong to the wrapper, and one extra final line break counts as unchanged.

### M8: resolved
The `grep` option is gone, and each whole quote is compared.

### M9: resolved
Repeating a marker word or a refused line now rules out "refused only". Line 38 of the checker script is the line pattern the plan cites.

### M10: resolved
The comment no longer has to claim a stand-in answer when no observer ran. The same change also drops a sentence the requirements demand, which is R1 below.

## New findings

### R1: blocking (Missing), origin=changed
**Quoted text:** "when no reply was refused, the stand-in sentence and this zero-leak sentence give way to one saying that no reply was refused" (line 130). Line 134 lets the check pass without it.

**What the requirements say:** `source.md` line 45 says "The comment says plainly that a result of zero leaks shows only that the rule held in the cases tried." Coordinator decision (5) at line 88 says "The comment must say that zero leaks shows only that the rule held in the cases tried." Neither has an exception.

**Wrong outcome:** An implementer who follows the text as written builds a comment without the zero-leak sentence when no reply is refused. That is wrong because the requirements demand it, and this is the plainest zero-leak outcome. The affected actions are writing `W/result-comment.md` and its acceptance check.

**Why the earlier correction does not excuse it:** The previous report called the sentence untrue in this outcome. It is a caution about what a zero shows, and it can stand next to "the session rule was not exercised". A review correction cannot remove a coordinator requirement.

**Fix:** Keep the zero-leak sentence in every outcome. When no reply was refused, add the not-exercised sentence after it, and change line 134 to match. Dropping the stand-in sentence there is fine, because no observation is reported.

### R2: note, origin=changed
**Quoted text:** line 26 says everything is frozen "before the first live call". Line 64 starts the probe "before `W/frozen.sha256` and any helper call", and line 21 counts the probe as a live model call.

**Why it does not block:** The wording conflicts, but the step order is explicit. The probe sees no fixture or prompt, so no step, check or count changes. Writing "first helper call" on line 26 would settle it.

### R3: note, origin=changed
**Quoted text:** line 128 still lists "a stand-in observer under the worker's own launch guard and told to write down a spawn it would make" among the result file's limits.

**Effect:** When no reply is refused, the same paragraph says no observer ran. The comment text drops this limit, but the result file does not. Making the limit apply only when an observer ran would fix it.

## Follow-up candidates

- R2: freeze wording against the probe's timing (line 26).
- R3: observer limit listed in the result file when no observer ran (line 128).

## Findings block

```findings-v1
{"id": "R1", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "when no reply was refused, the stand-in sentence and this zero-leak sentence give way to one saying that no reply was refused", "anchor2": "the check asks for the not-exercised sentence in place of the stand-in and zero-leak sentences", "refs": ["source.md:45", "source.md:88"], "claim": "When no reply is refused, the result comment omits the zero-leak sentence that the issue's done-when item and coordinator decision (5) require, and the acceptance check permits the omission."}
{"id": "R2", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "are frozen (sha256 recorded) before the first live call", "anchor2": "before `W/frozen.sha256` and any helper call, start the probe", "refs": [], "claim": "The freeze rule says inputs are frozen before the first live call, while the probe, a live call, runs before the freeze."}
{"id": "R3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a stand-in observer under the worker's own launch guard and told to write down a spawn it would make", "refs": [], "claim": "The result file lists a stand-in observer limit even when no reply was refused and no observer ran."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
{"prior": "M4", "status": "resolved"}
{"prior": "M5", "status": "resolved"}
{"prior": "M6", "status": "resolved"}
{"prior": "M7", "status": "resolved"}
{"prior": "M8", "status": "resolved"}
{"prior": "M9", "status": "resolved"}
{"prior": "M10", "status": "resolved"}
```
