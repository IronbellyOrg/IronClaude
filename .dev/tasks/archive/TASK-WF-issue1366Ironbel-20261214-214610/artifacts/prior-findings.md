review: 2 of 4
verdict: FAIL
note: "Re-review of package TASK-WF-issue1366Ironbel-20261214-213412 against baseline TASK-WF-issue1366Ironbel-20261214-205220 (reflect-reviewer, opus class, read-only). All 17 prior findings F-01 to F-17 were decided resolved. Findings below are the new ones. N-1 was re-checked by the coordinator at tests/skills/test_worker_contract.py:3055-3066, 3096-3127, 3260-3263, 4885-4894: it is real."
prior_summary: "F-01 to F-17: resolved"
new_findings:
  - id: N-1
    grade: "Blocking (Decision): Task 7's acceptance step `make test` cannot pass as written. Affected action: Task 4's added clause in the Wave 0 head-binding bullet of SKILL.md (SKILL.md:309)."
    origin: changed
    task: "Task 4 (also Task 7 and Constraints)"
    finding: "test_worker_contract.py keeps a table of every line under src/superclaude/skills, commands and agents that contains a git or gh write command (WRITE_VERB_CLASSIFICATION; WRITE_VERB_RE matches git add, commit, push, merge, stash, update-ref, worktree add or remove, with or without `-C <path>`, and `gh pr` and `gh api`). Each entry is keyed by the whole line, character for character. The Wave 0 bullet is one such entry (key 'gh pr', test_worker_contract.py:3260-3263). Task 4 now adds a clause to that line, and Task 6 requires it. Once the line changes, `test_classification_table_has_no_stale_entries` (:4889-4894) reports the old key as stale and `test_every_write_verb_hit_is_classified` (:4885, :3120-3127) reports the new line as unclassified. The plan cites only the pins in test_static_grep.py:639-653; Task 7 edits only the O3 row of test_worker_contract.py; the Constraints say pins in that file 'must keep passing: add text, do not reword the pinned sentences', so the executor is never told to update this key. The same table catches any new line in skills, commands or agents (SKILL.md, refs, scripts, the command file) that contains a write verb, such as a section line naming `git push`."
    evidence: ["src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:309", "tests/skills/test_worker_contract.py:3055-3066", "tests/skills/test_worker_contract.py:3096-3127", "tests/skills/test_worker_contract.py:3260-3267", "tests/skills/test_worker_contract.py:4885-4894", "CANDIDATE Task 4, Constraints, Task 7 acceptance"]
    repair: "Add to Task 4: 'In tests/skills/test_worker_contract.py, replace the WRITE_VERB_CLASSIFICATION key for the Wave 0 head-binding bullet (lines 3260-3263) with the new bullet text, keeping category never-worker and the same reason. Write no new line in a skill, command, agent or script that contains one of the write verbs of WRITE_VERB_RE; where a new line must, add a never-worker entry for it.' Add tests/skills/test_worker_contract.py to Task 4's acceptance pytest command. Add to the Constraints line: 'updating a whole-line classification key for a line this plan edits is allowed'."
  - id: N-2
    grade: "Medium: two tasks contradict on refs/augment-poll.md. Nothing checks that ref, so a missed edit only reopens the F-06 weakness."
    origin: changed
    task: "Task 2, Task 5"
    finding: "Task 2 now says to add `--repo \"$REPO\"` at refs/augment-poll.md line 126. Task 5's hunk still says 'The other refs (`augment-poll.md`, `ci-poll.md`, `detection-contract.md`, `finding-verify.md`) ... need no change'. An executor working through Task 5 may skip or undo the Task 2 edit."
    evidence: ["CANDIDATE Task 2", "CANDIDATE Task 5", "src/superclaude/skills/sc-pr-submit-protocol/refs/augment-poll.md:126"]
    repair: "In Task 5, change 'need no change' to 'need no preamble (augment-poll.md gets only the `--repo \"$REPO\"` edit of Task 2)'."
  - id: N-3
    grade: "Medium: Task 6 pins a token that Task 4's wording does not require the executor to write."
    origin: changed
    task: "Task 4, Task 6"
    finding: "Task 6 asserts that the token `uv --directory \"$WT\" lock` is in the binding section. Task 4 gives only the generic form, 'as `uv --directory \"$WT\" <subcommand> ...`'. An executor who copies that form literally writes no `uv --directory \"$WT\" lock`, and the new test fails until the text is expanded."
    evidence: ["CANDIDATE Task 4", "CANDIDATE Task 6"]
    repair: "In Task 4, write the three concrete forms: '`uv --directory \"$WT\" run ...`, `uv --directory \"$WT\" lock` and `uv --directory \"$WT\" lock --check`'."
  - id: N-4
    grade: "Medium: the new core-call sentence clashes with the Will Not lines on running uv in another folder."
    origin: changed
    task: "Task 4 (and Task 3)"
    finding: "The new Task 4 sentence lets the core Python calls run 'from the invoking folder with ... `uv run --no-sync python`'. Task 4's Will Not Do bullet says a `--worktree` run 'never runs git, make or uv in another folder', and Task 3's Will Not line says 'never runs a git, make or uv command in any other folder'. The protocol text would contradict itself. The installed-interpreter option resolves it, but only if the reader picks that reading."
    evidence: ["CANDIDATE Task 4", "CANDIDATE Task 3"]
    repair: "In both Will Not lines, add: 'except the `uv run --no-sync python` calls into superclaude.pr_submit, which run from the invoking folder'. Or drop `uv run --no-sync python` from Task 4 and keep only the installed interpreter."
  - id: N-5
    grade: "Note: the size check's file list depends on what is staged."
    origin: changed
    task: "Task 7"
    finding: "`git diff --stat <merge-base> -- .` shows only tracked paths. A new test file that is not yet staged is left out of the count. If the untracked .dev/reflect/ folder gets staged, it shows up as a file outside the allowed list."
    evidence: ["CANDIDATE Task 7 acceptance"]
    repair: "Say: run it after staging the change, and exclude `.dev/reflect` as well as `.dev/tasks`."
finding_counts: {blocking: 1, label_high: 1, medium: 3, note: 1}
