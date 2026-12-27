review: final, outside the 4-review cap

## In plain words

Background: this is the last review of the small probe plan, which sends built-in test claims to four candidate grader models, after its two repairs.
What each answer does: No answer needed. The verdict is FAIL: the line that promises the model calls run with no tools does not do that.
Risks: built as written, up to 20 live model calls run with permission checks off, from the folder the script is started in. I ran nothing.

| Status | Result |
|---|---|
| DONE | Checked the three changed places against the real code: 1 blocking finding, 2 Medium, 1 Note. |
| NEXT | The coordinator gets the call setting in Task 1 corrected. |

## Findings

**L1. Blocking (Decision), origin=changed: the calls are not tool-free.**
- **Affected action:** Task 1's call construction and the 20 live calls of Task 2 (plan line 40).
- **What breaks:** the plan passes `--tools ""` as an extra argument to `ClaudeProcess` (the class that starts a headless `claude` call) and never sets `reviewer_profile=True`, which defaults to off (`src/superclaude/cli/pipeline/process.py:102`).
- **Resulting command:** it holds `--dangerously-skip-permissions` and `--tools default` (`process.py:150-154`), then `--tools ""` appended after them (`process.py:165`).
- **Consequence:** permission checks are off. "No tools" depends on how `claude` treats two `--tools` options, which I did not verify. If it combines them, every default tool is on, including shell and file writing.
- **Why the cited pattern differs:** the evaluation code that passes the empty value also sets `reviewer_profile=True` (`src/superclaude/cli/review/decide/eval/runner_supervisor.py:608-618`), which removes both of those arguments. It also runs in an empty scratch folder. The job runner sets the same switch (`.dev/eval-workspaces/exp-autonomy-suite/run.py:152-153`).
- **Not caught by the plan:** Task 1's test replaces the call function, and no acceptance check looks at the command line.
- **Fix:** require `reviewer_profile=True`, and have the test check that the command has exactly one `--tools`, with an empty value, and no `--dangerously-skip-permissions`.

**L2. Medium, origin=changed: no acceptance check covers the new two-try sentence.**
Plan line 60 requires `RESULT.md` to say that the review re-sends a rejected batch once. The list of required contents at plan line 66 leaves that sentence out, so a result note without it passes.

**L3. Note, origin=changed: two review labels leaked into the plan.**
"(no tools, F3)" on line 40 and "(F2)" on line 60 are defined nowhere in the plan. The second sits inside the description of a sentence for `RESULT.md`, so it may be copied into the result note.

## Unresolved, outside the changed text (not blocking)

**L4. Medium, origin=unchanged: the clean-tree check cannot pass as worded.**
Plan line 47 expects `git status --short` to list only the two new files and this package. The status at the start of this session already listed other untracked folders, including the archived earlier package and several under `.dev/reflect/`. The check should be limited to what this task changes.

## What held

- **Two-try sentence:** it is true to the code. A first reject asks for one re-run and a second leaves the claims unconfirmed (`stoprule.py:882-890` and `:691`, `SKILL.md:25`).
- **"Stricter than the review":** also true for one batch. A review batch carries 2 test claims and gets two tries (`stoprule.py:671-673`), while the probe requires all 8 right in one try.
- **Plan name:** the changed name in the plan header matches its folder.

Not checked: nothing was run, and I did not verify how the installed `claude` program resolves a repeated `--tools`. L1 stands either way because permission checks stay off.

verdict: FAIL

## Findings block

```findings-v1
{"id": "L1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "`--tools` followed by an empty value (no tools, F3) and an environment from `build_call_env`", "refs": [], "claim": "Without reviewer_profile=True the 20 calls run with permission checks off and `--tools default` still on the command line, so the required no-tools behaviour is not secured."}
{"id": "L2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`RESULT.md` holds the per-reply table, the per-candidate summary, the same-class statement, the known limit", "refs": [], "claim": "A result note that omits the newly required two-try sentence passes every acceptance criterion."}
{"id": "L3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "so 5 of 5 accepted is stricter than the review itself (F2)", "refs": [], "claim": "The undefined review labels F2 and F3 are in the plan text and F2 may be copied into the result note."}
{"id": "L4", "severity": "MINOR", "blocking": false, "category": "unpassable-check", "anchor": "`git status --short` lists no changed file other than the two new files and this package.", "refs": [], "claim": "Untracked folders that already exist in the worktree appear in the status output, so the check fails as worded."}
```
