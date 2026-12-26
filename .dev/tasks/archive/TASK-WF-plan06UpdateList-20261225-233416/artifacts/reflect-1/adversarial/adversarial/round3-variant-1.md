model_observed: claude-gw-tier1b[1m]

# Round 3: advocate for variant 1

## Position summary

All six items point at real gaps. None adds a new blocking finding. Three widen the repairs already agreed for the unreadable-file test (C-002) and the hidden doctor line (C-003). Two of the fault-finder's proposed fixes are not good enough (INV-001, INV-003), and I give better ones. Read from code and plan only; nothing was run.

"Plan" is the plan under review. A "build" is a finished version of the code.

## Per-item positions

### INV-001: skills present plus an unreadable file. QUALIFY. Part of C-002 (blocking)

- The gap is real. `doctor.py:362-380` has three returns: missing skill, skills present, no skills. The Round 2 test reaches only the first and third. A build that returns passed at `doctor.py:369-374` before looking at unreadable files passes.
- The proposed fix (install a skill before the first call) only moves the gap. The no-skills return is then never tested, so a build that checks unreadable files only when skills exist passes.
- Wording: "Call the check three times, adding to the same folders: with only the bad files and no skill, then after installing a skill, then after adding a readable command whose skill is missing."

### INV-002: `warnings` on the missing-skill result. ACCEPT. Part of C-003 (blocking)

- `main.py:541-548` prints a detail without `--verbose` only when it is in `warnings`. The Round 2 text asserts `warnings` in the first call only. A build that sets it only on the unreadable-only return passes, and hides the file name whenever a skill is also missing.
- `run_doctor` passes the check's result through unchanged (`doctor.py:38-39`), so asserting on the function result is enough.
- Wording: "Every call asserts that `result["warnings"]` equals a list holding only the unreadable line."

### INV-003: the loop stops at the first unreadable file. ACCEPT the gap, REJECT the fix. Part of C-002 (blocking)

- `doctor.py:353` loops over an unsorted `glob`. If the readable file comes first, a build that stops at `bad.md` passes. So line 48's claim that the missing skill "shows that the other files are still checked" is not reliably true.
- A file name that sorts after `bad.md` does nothing unless the code sorts, and the test cannot reliably force the code to sort.
- Two unreadable files and an exact-line assertion work in any order: a build that stops at the first one names only one. Line 99 needs no change.
- Wording: "Each case holds two unreadable files, `bad.md` and `worse.md`, and the asserted line names both."

### INV-004: returned install-skill failures lose the mark. ACCEPT. Medium, inside C-005

- The new test takes the raising path, where `main.py:24` supplies the mark. A build that deletes the mark at `main.py:510` passes, and returned failures (such as "not found", `install_skill.py:126-127`) then print none.
- The one existing command-line test, `tests/cli/test_install_skill_safety.py:113-122`, checks exit code and files only.
- Add to plan line 42: "Before the replacement, a first call of `install-skill no-such-skill` with the same `--target` gives exit code 1 and its output holds `❌` exactly once (this call passes today and is a guard)."

### INV-005: only one path reported. ACCEPT. Medium

- Every case holds one unreadable file, so a build that keeps only one path passes, against line 99's "paths, sorted and joined with `, `".
- Wording: the INV-003 sentence. One change closes both.

### INV-010: two commits, but lines 27 and 29 speak of one. ACCEPT. Note

- `source.md:81-82` asks for a take-in before each commit and the changelog as the last commit. I drop my Round 2 wording for line 29 and take the second advocate's.
- Plan line 29: "take in `origin/integration` before each commit and never while a task is open. The Task 6 changelog entry is committed on its own, as the last commit, after taking in the newest `origin/integration`."
- Plan line 27: "The full test run happens once, before the first commit, and belongs to the executor's regression gate, not to a task; code taken in after that run is not retested by this plan."

## Final wording for plan line 48

Replace the whole bullet with:

> - `test_skill_check_names_an_unreadable_command_file`, parametrized over two cases: two files `bad.md` and `worse.md` in the commands folder whose bytes are not UTF-8 (`b"\xff\xfe\x00"`), and two files of the same names that are symbolic links to a path that does not exist. Each case calls `_check_skills_installed(skills_dir=..., commands_dir=...)` three times, adding to the same folders: first with only the two bad files and no skill; then after installing the skill `sc-other` with `_write_skill` (`:26-32`); then after adding the command `_write_command(commands_dir, "recommend", "sc-recommend")` (`:18-24`), whose skill is not installed. Every call returns without raising, has `passed` `False`, has in `details` the line `Could not read command file(s): ` followed by both full paths, sorted and joined with `, `, and has `result["warnings"]` equal to a list holding only that line; the third call also has `Missing command-required skill(s): sc-recommend` in `details`, which shows that the other files are still checked.

The test count stays six. Both cases still fail on today's code, because the first call crashes at `install_skills.py:38` (bytes that are not UTF-8, or a missing link target).

### Can a build that does not meet line 99 still pass?

Yes, three narrow ones. All are Notes and I propose no change.

- It catches only `UnicodeDecodeError` and `FileNotFoundError`, so a "no permission" file still crashes. Plan line 31 already says that case has no test of its own.
- It does not sort, and the file system happens to list `bad.md` before `worse.md`.
- With every file readable, it adds `warnings` to the missing-skill or skills-present result. Only the no-skills result is compared in full (`tests/unit/test_cli_doctor.py:66-70`).

I found no other build that stays green, or hides the file name, for the two tested kinds of unreadable file.

## Effect on the Round 2 consensus

The three blocking findings stand (C-002 and C-003 with wider repairs), the Medium findings go from four to five (INV-005 is new, INV-004 sits inside C-005), and the optional changelog wording is settled on the second advocate's text.
