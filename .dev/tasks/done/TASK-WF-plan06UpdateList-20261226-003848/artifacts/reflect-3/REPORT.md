review: final, outside the 4-review cap

## Evidence block

Changed lines, with the changed sentence quoted exactly. Line 6 (the package id) is the other difference.

| Line | BEFORE | AFTER |
|---|---|---|
| 22 | "The executor's full run before the commit is not changed by this." | "The executor's full run before the first commit is not changed by this." |
| 27 | "The full test run happens once, before the commit" | "The full test run happens once, before the first commit" |
| 29 | "take in `origin/integration` before the commit and never while a task is open. The Task 6 changelog entry is written last." | "take in `origin/integration` before each commit and never while a task is open. The Task 6 changelog entry is committed on its own, as the last commit, after taking in the newest `origin/integration`; code taken in at that point is not retested by this plan." |
| 41 | "is replaced by a function that records its call and raises `PermissionError`" | "is replaced by a function named `install_core_files` that records its call and raises `PermissionError`" |
| 42 | ends at "holds the mark `❌` once, not twice." | adds "Before the replacement, a first call that installs `no-such-skill` with the same `--target` gives exit code 1 and its output holds `❌` exactly once (this call passes today and is a guard)." |
| 43 | "the installers are stubbed with `_stub_installers` and the listings are not stubbed." | "the installers are stubbed with `_stub_installers` the listings are not stubbed, and `PATH` is set to an empty folder under `tmp_path` [...] so that no real `codegraph` runs." |
| 66 | "the failure line prints the mark once." | "the failure line prints the mark once: it adds `❌` only when the message does not already start with it, so the failures `install_skill_command` returns itself keep the mark." |

## Findings

**F1. Medium, origin=changed. The merge before a commit can abort on the unsaved changelog entry.**
- Plan line 29 asks for a merge of the development branch before each commit, and for the changelog entry to be committed last on its own.
- Task 6 (plan lines 130-145) writes that entry while the work is being built. So `CHANGELOG.md` has uncommitted edits at both merges.
- Git refuses a merge that would change a file with uncommitted edits. `source.md:96` says every part of issue 1766 edits `CHANGELOG.md`, so this is likely if the development branch has moved.
- Consequence: the merge aborts. Nothing is lost, but the committer has to set the entry aside by hand, and the plan does not say how.
- Possible fix: save the entry outside the working tree, restore the file, merge, then add the entry again before its own commit.
- The older text had the same snag at its single merge. The new wording repeats it at the changelog commit.

**F2. Note, origin=changed. Punctuation.**
- Plan line 43 lost the "and" between "`_stub_installers`" and "the listings are not stubbed".
- Plan line 66 has two colons in one sentence.
- The meaning is still clear in both places.

## Follow-up candidates

- F1 (Medium): say how the changelog entry is held back while the development branch is merged in.
- F2 (Note): restore the missing "and" on line 43 and split the sentence on line 66.

## Coverage

Checked against the code and the source:
- **Function name (line 41):** the step wrapper builds its failure message from the function's name (`src/superclaude/cli/main.py:24`). `update` imports the installer inside the command (`main.py:383`), so the replacement takes effect. The test can pass on a correct build.
- **One failure mark (lines 42 and 66):** none of the failure messages `install_skill_command` returns itself starts with `❌` (`src/superclaude/cli/install_skill.py:33-103`). An unknown skill name returns before anything is written (`install_skill.py:30-33`, `:126-127`). A build that always adds the mark fails the raising case, and one that never adds it fails the unknown-name case. No existing test I found depends on the old failure line.
- **List test (line 43):** `tests/cli/test_update_command.py:494-496` does empty `PATH` as cited. `codegraph` is looked up on `PATH` and under the home folder (`src/superclaude/cli/install_codegraph.py:67-68`, `:104-107`), and the test home is temporary. The list still fails on today's code, because it reads the home folder (`src/superclaude/cli/install_commands.py:190`).
- **Commit order (lines 22, 27, 29):** this matches `source.md:81-82`. I found no contradiction with the other plan lines.

Not verified:
- I ran no test, command or git operation, so I did not check whether the development branch has changed `CHANGELOG.md`.
- A limited text search of the installed `/sc:implement` files found no step that runs the full test suite. Line 27's statement that the full run belongs to the executor is older text, and I did not review it further.
- The self-check passed: searches found the quoted new text in the candidate and the quoted old text in the baseline.
- I tried to message this report's summary to the team lead, and the launch-level guard blocked it. I did not retry.

verdict: PASS

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "The Task 6 changelog entry is committed on its own, as the last commit", "refs": [], "claim": "The merge of the development branch before a commit aborts if that branch changed CHANGELOG.md, because Task 6 leaves the entry uncommitted and the plan does not say how to set it aside."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the installers are stubbed with `_stub_installers` the listings are not stubbed", "refs": [], "claim": "A missing \"and\" on line 43 and a double colon on line 66 make two sentences harder to read without changing their meaning."}
```
