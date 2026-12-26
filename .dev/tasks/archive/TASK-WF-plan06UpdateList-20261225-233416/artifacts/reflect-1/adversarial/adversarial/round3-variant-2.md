model_observed: claude-gw-tier1b[1m]

# Round 3: advocate for variant 2 (reviewer-2-card)

"Plan" is TASK-WF-plan06UpdateList-20261225-233416.md. Read from code and plan only. No test was run.

## Position summary

All six items hold at least in part. INV-001 and INV-002 are real and belong to blocking repairs already agreed. The fault-finder's fix for INV-001 is not enough alone: installing a skill before the first call only moves the hole to the no-skill path. The test needs one call for each of the three return paths. A second unreadable entry settles INV-003 and INV-005 without changing plan line 99.

## Per-item positions

### INV-001: ACCEPT, part of C-002 (blocking)

- Code: `doctor.py:369-374` returns passed True whenever any skill is installed, and `:376-380` does the same with none. Neither Round 2 call installs a skill, so `:369` never runs.
- A wrong build passes: it looks at unreadable files only after the `if skills:` return. Both calls fail as expected, yet a real install stays green.
- The proposed fix alone fails the other way: with a skill in every call, a build that checks unreadable files only inside `if skills:` passes.
- Wording: "The test calls the check once with no skill installed, once after installing an unrelated skill, and once after adding a readable command that needs a missing skill."
- After the line 48 wording below, neither build passes.

### INV-002: ACCEPT, part of C-003 (blocking)

- Code: `main.py:540-548` prints `warnings` always and `details` only with `--verbose`. The missing-skill return at `doctor.py:362-367` is separate from the other two.
- A wrong build passes: it sets `warnings` on the unreadable-only paths and only appends to `details` on the missing-skill path. Round 2 asserts `warnings` in the first call only, and plan line 48 asserts `details` only for the second.
- Wording: "Every call has the unreadable line in both `details` and `warnings`."
- After that wording, this build no longer passes.

### INV-003: QUALIFY, part of C-002

- Code: `doctor.py:353` loops over an unsorted `glob`, so a build that stops at the first unreadable file can pass when the readable file is visited first. Plan line 99 requires that the loop go on.
- Rejected part: adding `sorted()` to line 99 does not help the test. It cannot prove the build sorts its loop, so a build that does neither still passes on some file systems.
- Better: a second unreadable entry, with both paths required. A build that stops at the first can list only one, in any visiting order.
- Wording: "In both cases the commands folder also holds a folder named `worse.md`, a second entry that cannot be read, and the line names both paths."
- After that wording, no stop-at-first build passes. Line 99 stays as it is.

### INV-004: ACCEPT, Medium

- Code: on the raising path `main.py:24` puts the mark in the message. Returned failures such as `install_skill.py:33` carry none, so `main.py:510` is their only mark. I saw no test that asserts it (searched `tests/cli/test_install_skill_safety.py` for the mark and the output).
- A wrong build passes: it removes the mark at `:510`. Plan line 42 stays green and every returned failure prints unmarked.
- Wording for line 42, added at its end: "Before the replacement, a first call that installs `no-such-skill` into the same folder gives exit code 1 and its failure line holds the mark `❌` once (this passes today and is a guard)."
- `install_skill.py:31-33` returns for an unknown name before writing anything. After that wording I found no realistic wrong build.

### INV-005: ACCEPT, Medium

- Plan line 99 says "paths, sorted and joined with `, `", and every case on line 48 has one unreadable path. A build that keeps only one path passes.
- Wording: the same `worse.md` sentence as INV-003, with the exact two-path line. It costs no extra test or case.
- After that wording a one-path build fails. A build that does not sort can still pass where the file system lists in name order. Nothing depends on the order (Note).

### INV-010: ACCEPT, Note

- Plan lines 27 and 29 speak of one commit. `source.md:81-82` requires a merge before each commit and the changelog entry as its last commit, so there are at least two.
- Wording for line 27: replace "The full test run happens once, before the commit," with "The full test run happens once, before the first commit,".
- Wording for line 29: "For whoever commits this work: take in `origin/integration` before each commit and never while a task is open; the Task 6 changelog entry is committed on its own, as the last commit, after taking in the newest `origin/integration`, and code taken in at that point is not retested locally."
- This item is about plan text, not a build. If the optional E-2 sentence on line 22 is used, it should also say "before the first commit".

## Final wording for plan line 48

Replace the whole bullet. It assumes the Round 2 addition of the `warnings` key on line 99.

> - `test_skill_check_names_an_unreadable_command_file`, parametrized over two cases: a file `bad.md` in the commands folder whose bytes are not UTF-8 (`b"\xff\xfe\x00"`), and a file `bad.md` that is a symbolic link to a path that does not exist. In both cases the commands folder also holds a folder named `worse.md`, a second entry that cannot be read. The test calls `_check_skills_installed(skills_dir=..., commands_dir=...)` three times: first with no skill installed and no other command file; then after installing the skill `sc-other` with `_write_skill` (`:26-32`); then after adding, with `_write_command` (`:18-24`), a readable command `recommend` that needs `sc-recommend`, which is not installed. Every call returns without raising, has `passed` `False`, and has in both `details` and `warnings` the exact line `Could not read command file(s): ` followed by the path of `bad.md`, then `, `, then the path of `worse.md`. The details of the third call also hold `Missing command-required skill(s): sc-recommend`, which shows that the other files are still checked.

Today's code still fails this test first: `install_skills.py:38` reads without catching anything.

Can a build that does not meet line 99 still pass? Yes, three narrow ones:

- It catches only some kinds of `OSError` (missing file and folder, not "no permission"). Plan line 30 already says that case has no test of its own.
- It does not sort the paths, on a file system that happens to list them in order (Note).
- It adds an empty `warnings` list to readable results on the skills-installed or missing-skill path. Only `test_cli_doctor.py:66-70` compares a whole result. Nothing extra is printed (Note).

I found no build that can stay green with an unreadable file, hide its name from a plain `doctor` run, or stop at the first unreadable file.

One trade-off: the folder entry also requires that a folder named `*.md` be reported. Today's loop already reads such an entry and crashes, so this fits line 99. A second file of the same kind would also work, but then a build catching only "file not found" would pass.

## Effect on the Round 2 consensus

The findings and their count stay (three blocking), but the joint repair of C-002 and C-003 is replaced by the line 48 text above, C-005 gains the line 42 sentence (still Medium), and the changelog repair (E-3) gains the line 27 change.
