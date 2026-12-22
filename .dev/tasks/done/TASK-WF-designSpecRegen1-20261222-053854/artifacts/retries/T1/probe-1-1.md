d3166e8faaf4175fd641ee305a3e3a31f5864035
Family base-copy-method (from review r1-1)
- defect form: a clean-copy recipe that copies the working tree instead of the content of HEAD.
- search command: grep -n -F -e "ls-files" -e "git archive" -e "tar " .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/base-copy.md
- before-output: base-copy.md:3 (claims the guard refused git archive), base-copy.md:11 (`git ls-files -z | tar --null -T - -cf - | tar -x -C "$COPY"`), base-copy.md:5 (run-once note).
- coupled sites: artifacts/base-copy.md only; no other file in this task names the recipe (the plan's Tasks 4, 5, 8 and 9 refer to `./artifacts/base-copy.md` by name).
- after: base-copy.md now builds the copy with `git ls-tree -r -z HEAD` and `git cat-file --batch` (script `./artifacts/mkbase_head.py`), records the guard refusal, and the copy holds `.copy-of-head` with the head sha; `ls-files` no longer appears.
