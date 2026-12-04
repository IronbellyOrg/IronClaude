5efb34b361f8f8e96bbdbb114ca9460a59c9a82b
family: doc-sentence-now-false
defect form: a doc sentence says the sweep adds only the report file or that the report is the one dated file, which is false now that the sweep also swaps `latest.json` in the default folder and removes its own old reports.
command: grep -n -E "one file it adds|is one dated file|one dated report|only file|adds one" src/superclaude/commands/sweep.md docs/user-guide/commands.md docs/user-guide/cli-groups.md docs/user-guide/orchestrator-mode.md src/superclaude/core/HOW-WE-WORK.md
before:
src/superclaude/commands/sweep.md:14 (the sentence "and the report is the one file it adds")
docs/user-guide/commands.md:611 ("The one file it adds is the report.")
docs/user-guide/cli-groups.md:30 ("The report is one dated file under `.dev/sweeps/`.")
docs/user-guide/orchestrator-mode.md:57 ("The one file it adds is the report.")
src/superclaude/core/HOW-WE-WORK.md:304 (already corrected in the first pass)
coupled sites: the same files' sentences "It changes nothing in Orca, in git or in any worktree" (true, kept); docs/user-guide/orchestrator-mode.md:14 (already corrected); the plugin copy of HOW-WE-WORK.md (byte copy, already refreshed).
after: grep -n -E "one file it adds|is one dated file|one dated report|only file|adds one" now matches only the already-correct HOW-WE-WORK.md line; the four sentences read "adds the dated report and its JSON pair ... also swaps ... latest.json ... deletes its own reports older than one hour".
after (correction): the grep also still matches docs/user-guide/cli-groups.md:30 ("is one dated file"), which now continues "with a JSON pair; in the default folder the same JSON is also swapped onto latest.json ..." and is true.
