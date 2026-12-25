model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path
outcome: ready

The finding is correct, so I do not dispute it. `tests/commands/test_closeout_command.py:170-171` compares every file of the closeout skill with its plugin copy, byte for byte. Adding the one missing path would still leave the list incomplete. `src/superclaude/skills/sc-closeout-protocol/refs/settle.md:130` describes the scanner's formats in words, so it (and its plugin copy) goes out of date when formats are added. Neither the draft nor the reviewer's fix names it.

The template lets the draft state less:
- Allowed files may be "N/A: no file changes" (`/home/coder/.claude/ISSUE-STANDARD.md:47`).
- A step may name "files or components" (`/home/coder/.claude/ISSUE-STANDARD.md:43`).
- The pick-up note already bans any file change before the owner answers (attempt-2.diff:72).

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T37.AC1 | It was met (review-2.md:3). The attempt failed on scope (review-2.md:6): attempt-2.diff:60 fixes an exact file list before the owner has chosen between answers that touch different files (attempt-2.diff:23). | Remove the fixed list and point to a search command. Correct the other statements that live source does not support. Leave F1 to F4 as they are. |
| T37.AC2 | It was met (review-2.md:4, extras-2.log:5). | Edit only the draft and the results file. Check the scanner folder's diff again. |
| T37.AC3 | It was met (review-2.md:5, extras-2.log:2-6). | Run the same checks after the edit and record what they print. Keep the line saying the full suite runs in CI. |

differs-by: The draft no longer lists the files to change. It allows none before the owner answers D1, and the later written plan must derive the exact paths from a search command given in the draft.

steps:

1. Edit only `/home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/scanner-followup-issue.md`. A draft line number is the attempt-2.diff line number minus 6. Keep every line not named below.

2. Replace draft lines 3, 4 and 5 (attempt-2.diff:9-11) with:
```
Background: the shared secret scanner (`credential_scanner.py`) misses some secrets. The new `/sc:handoff` command already covers these gaps with its own extra checks. No other Python code under `src/` imports the scanner today, but the closeout script (`settle.sh`) carries a copy of its pattern list, with the same missing formats.
What each answer does: `D1-a` fixes the shared scanner with newly written patterns. `D1-b` makes the same fix by moving the handoff command's extra patterns into the shared scanner, so those two share one list. `D1-c` leaves it as it is.
Risks: a wider pattern list may flag harmless text, and the closeout script, which refuses a note that holds a token-shaped string, may then refuse a harmless note. The copies of the pattern list must change with the scanner.
```
   - Only importer: `src/superclaude/cli/review/handoff/safety.py:21-25`.
   - Copy with the same gaps: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:206-214`.
   - Refusal: `settle.sh:198-200`.
   - Copies must follow the scanner: `tests/skills/test_closeout_protocol.py:2299-2304`.

3. Replace draft line 11 (attempt-2.diff:17). The High trigger is a failing command or gate, or blocked work (`/home/coder/.claude/ISSUE-STANDARD.md:9`), and the draft shows neither. The Medium trigger fits (`/home/coder/.claude/ISSUE-STANDARD.md:10`).
```
**Priority.** Medium: degraded behaviour with a workaround: the scanner misses known key formats, and the handoff command already has its own checks for them.
```

4. Replace draft line 17 (attempt-2.diff:23). The old `D1-b` left out the loop fix that Step 1 makes (attempt-2.diff:54).
```
| D1 | How should the shared scanner's gaps be closed? | `D1-a`: fix the scanner in place (every hit, placeholder test per hit, newly written patterns). `D1-b`: the same fix, but the new patterns are the handoff command's own, moved into the scanner, and the handoff code imports them. `D1-c`: leave it as it is. | `D1-b`, because the scanner and the handoff command would then share one list (Inference) | OPEN. N/A: no dependency |
```

5. On draft line 25 (attempt-2.diff:31), replace the time with the UTC time of your own re-check. Replace draft line 30 (attempt-2.diff:36) with the text below. Sources: `src/superclaude/cli/review/handoff/safety.py:39`, `:69` and `:117`.
```
- N1: do not loosen any current check of the scanner or of the handoff command (its extra patterns have no placeholder exemption), and do not print a matched value anywhere.
```

6. Replace draft line 40 (attempt-2.diff:46) with three rows:
```
| F5 | The closeout script carries its own copy of the pattern list, without the formats in F3, at lines 205-215 of `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` and of `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`. | VERIFIED | `git grep -n -A9 "done <<'TOKEN_PATTERNS'" -- src plugins` |
| F6 | `tests/commands/test_closeout_command.py:159-176` fails when any file of the closeout skill differs from its plugin copy. | VERIFIED | `sed -n 159,176p tests/commands/test_closeout_command.py` |
| F7 | Under `src/`, only `src/superclaude/cli/review/handoff/safety.py:21-25` imports the scanner, and it does not import `scan_content`. The command in this row also lists the other files that name the scanner: a starting point for the plan's file list, not a complete list. | VERIFIED, volatile | `git grep -niE 'credential[_ ]scanner' -- src tests plugins` |
```
   - F5: both `settle.sh` files, lines 205-215.
   - F7: the pattern allows a space because `settle.md:130` writes the name as two words.

7. Replace draft line 46 (attempt-2.diff:52). "About one file" was wrong, because Step 2 also edits `safety.py` (attempt-2.diff:55).
```
- **Proposed.** Per `D1-b`: move the extra patterns and the every-hit, per-hit placeholder logic into the scanner. Size: the scanner, the handoff wrapper, the copies of the pattern list and the tests on them. Drawback: more harmless text may be flagged. Rollback: revert the pull request. Effort: N/A: not known: no estimate was run.
```

8. Replace draft line 50 (attempt-2.diff:56). This keeps the fix for the first finding, F37.1 (`tests/review/test_review_handoff_safety.py:87-90`), and covers F37.6 (`tests/commands/test_closeout_command.py:170-171`).
```
  - Step 3: run the command in F7, then update the copies of the pattern list, any text that describes it and every test the change breaks. Known today: both copies of `settle.sh` must stay byte for byte the same (F6), and in `tests/review/test_review_handoff_safety.py` the line that asserts the old scanner misses a token beside `os.getenv(` must change, because Step 1 makes the scanner report it.
```

9. Replace draft line 54 (attempt-2.diff:60). The wording starts with the template's own permitted value.
```
- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: N/A: no file changes before the owner answers D1, because each answer touches different files. After the answer, the allowed files are the exact paths listed in the written plan, which is built from the steps above and the command in F7; keep the diff under 250 changed lines.
```

10. Replace draft line 59 (attempt-2.diff:65), because `D1-c` could never meet it:
```
- [ ] For `D1-a` or `D1-b` (`D1-c` closes this issue with no change): every format in F3 is reported, and two secrets on one line give two hits: `uv run pytest tests/audit/test_credential_scanner.py -v`.
```

11. Replace draft line 79 (attempt-2.diff:85). The old text spoke of "current audits", but no code under `src/` calls the scan function; it is only defined, at `src/superclaude/cli/audit/credential_scanner.py:124`.
```
**Not verified (do not state as facts).** Whether any real secret has been missed in this repository; whether the wider patterns raise false alarms; whether the command in F7 finds every file the change touches.
```

12. Leave draft lines 36 to 39 and 70 unchanged. I checked them against live source:
   - F1: `src/superclaude/cli/audit/credential_scanner.py:136-152`
   - F2: `credential_scanner.py:116-121`
   - F3: `credential_scanner.py:18-49`
   - F4: `src/superclaude/cli/review/handoff/safety.py:41-69` and `:116`
   - Re-check command: its one hit is `credential_scanner.py:138`

13. Run every command in the fact table and compare each output with its row. Run the handoff redactor on the draft again and expect no hits.

14. Run `make lint`, `make verify-sync`, the scanner tests and the `git diff --stat` for `src/superclaude/cli/audit/` against the task start. Record the observed results in `/home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/t37-offline-suite.txt`, in the form of extras-2.log:1-6.

Not checked: I had no shell, so I ran none of these commands and did not confirm by git that the cited source files are unchanged since the task start.

Left out of the draft: `src/superclaude/cli/review/handoff/eval/freeze.py:57` includes the scanner in the files a handoff eval study freezes. Merging this follow-up during a frozen study would make that study's check fail, so the coordinator should time the merge around it.
