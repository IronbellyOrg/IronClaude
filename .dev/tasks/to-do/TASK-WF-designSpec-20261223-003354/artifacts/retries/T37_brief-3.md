pick: advice-3-a.md; runner-up: none; reason: only passing answer
## Task 37: Draft the scanner follow-up issue text

Acceptance criteria:
- `./artifacts/scanner-followup-issue.md` exists, names each gap with its file and line, states that the handoff wrapper already covers them, and contains no secret literal.
- No file under `src/superclaude/cli/audit/` changed (`git diff --stat`).
- The task records the observed results of `make lint`, `make test` and `make verify-sync` in `./artifacts/t37-offline-suite.txt` (F17).

Ids in source order: T37.AC1 to T37.AC3 are the three bullets above, first to last.

Steps:
1. In `scanner-followup-issue.md`, replace these lines (numbers are the draft's current lines) with exactly this text.

Line 3:
```
Background: the shared secret scanner (`credential_scanner.py`) misses some secrets. The new `/sc:handoff` command already covers these gaps with its own extra checks. The closeout script, which checks text before it is posted, uses a copy of the scanner's patterns and does not know the missing formats.
```
Line 4:
```
What each answer does: `D1-a` fixes the shared scanner and leaves the handoff command's own list in place. `D1-b` fixes the scanner and moves the handoff command's extra patterns into it, so the Python code has one list. Both also update the closeout script's copy. `D1-c` leaves everything as it is.
```
Line 5:
```
Risks: wider patterns may flag harmless text, and the closeout script then refuses to post it. That script exists in two identical copies, and both must change.
```
Line 11:
```
**Priority.** High: the closeout script's check for secrets, which runs before text is posted to GitHub, lets known key formats through.
```
Line 17:
```
| D1 | How should the shared scanner's gaps be closed? | `D1-a`: fix all three gaps in the scanner and leave the handoff command's own list in place. `D1-b`: fix all three gaps in the scanner, move the handoff command's extra patterns into it and have the handoff code import them. `D1-c`: leave it as it is. | `D1-b`, because one Python list cannot drift apart (Inference) | OPEN. N/A: no dependency |
```
Line 29:
```
- G1: a secret in any of the formats below is found by the shared scanner, the handoff command and the closeout script's check.
```
Line 39:
```
| F4 | The handoff command already covers these gaps: `src/superclaude/cli/review/handoff/safety.py:41-69` adds the patterns, `safety.py:102-104` tests a placeholder against the hit's own value, and `safety.py:116` finds every hit. This file arrives with issue 1402 and may not be merged yet. | VERIFIED, volatile | `sed -n '41,69p;94,120p' src/superclaude/cli/review/handoff/safety.py` |
```
Line 40, replaced by three rows:
```
| F5 | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:205-215` holds its own copy of the scanner's patterns. `tests/commands/test_closeout_command.py:169-171` requires every file of that skill to be identical in `plugins/superclaude/skills/sc-closeout-protocol/`. | VERIFIED | `sed -n 205,215p src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh; sed -n 159,176p tests/commands/test_closeout_command.py` |
| F6 | No code under `src/` calls `scan_content`; only tests do. `safety.py:21-25` imports the scanner's pattern lists. | VERIFIED | `grep -rnE "credential_scanner|scan_content" src tests` |
| F7 | `src/superclaude/cli/review/handoff/policy.py:65-74` hashes the pattern names and the source of `safety.py`, not the source of the scanner. `src/superclaude/cli/review/handoff/eval/freeze.py:56-57` freezes both files for an eval study. | VERIFIED, volatile | `sed -n 65,74p src/superclaude/cli/review/handoff/policy.py; sed -n 56,57p src/superclaude/cli/review/handoff/eval/freeze.py` |
```
In F6, write the `|` inside the command as `\|`, so the Markdown table does not split.

Line 46:
```
- **Proposed.** Per `D1-b`: give the scanner the every-hit and per-hit placeholder rules, and move the extra patterns into it; size: the 11 files listed below. Drawback: the closeout script may refuse more harmless text. Rollback: revert the pull request. Effort: N/A: not known: no estimate was run.
```
Lines 48-50, replaced by four steps:
```
  - Step 1: change `credential_scanner.py` to report every hit and to test placeholders against the hit's own value, as `safety.py:94-104` does, not against the line. Make `to_dict` (`credential_scanner.py:77-87`) hide every real hit on the line: today it hides only its own hit and prints a placeholder's line in full.
  - Step 2: move `EXTRA_PATTERNS` from `safety.py` into `credential_scanner.py` as its own list, have `scan_content` read both lists, and have `safety.py` import it. Keep these patterns without a placeholder exemption, as `safety.py:39-41` does today. In `policy.py`, add the regex text of every pattern to the hash without reading another file, so that a changed pattern still stops the reuse of an old run. Correct the opening comments of `safety.py` and `policy.py`.
  - Step 3: add the new patterns to the list in the `src` copy of `settle.sh`, rewritten for `grep -E`, which has no look-behind, and name the new kinds in the `src` copy of `refs/settle.md`. Copy both files byte for byte to the plugin folder. Run `make sync-dev`; never stage `.claude/`.
  - Step 4: update the tests. `tests/audit/test_credential_scanner.py`: the new formats, two hits on one line, a secret beside a placeholder word, and `to_dict`. `tests/skills/test_closeout_protocol.py`: one sample per new pattern, a coverage check that reads both lists, and a new example in `test_the_gate_does_not_reuse_the_scanner_placeholder_exclusion` whose own value is a placeholder. `tests/review/test_review_handoff_safety.py`: the line that asserts the old scanner misses a token beside `os.getenv(` must change. `tests/review/test_review_handoff_policy.py`: a changed regex under the same name changes the hash.
```
Line 54:
```
- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files (`D1-a` and `D1-b`; `D1-c` changes none): `src/superclaude/cli/audit/credential_scanner.py`, `src/superclaude/cli/review/handoff/safety.py`, `src/superclaude/cli/review/handoff/policy.py`, `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`, `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md`, `tests/audit/test_credential_scanner.py`, `tests/skills/test_closeout_protocol.py`, `tests/review/test_review_handoff_safety.py`, `tests/review/test_review_handoff_policy.py`; keep the diff under 250 changed lines.
```
Line 61:
```
- [ ] Tests, lint and sync pass: `make sync-dev && make lint && make verify-sync` and the CI suite. Only the allowed files changed: `git diff --cached --name-only`.
```
Line 76:
```
- A `/sc:handoff` eval study is frozen and not finished: changing `credential_scanner.py` or `safety.py` makes its freeze check fail.
```
Line 79:
```
**Not verified (do not state as facts).** Whether any real secret has been missed in this repository; whether the wider patterns make the closeout script refuse harmless text in practice.
```

2. Run the re-check commands of F1 to F7, then set the time on line 25 to that run's UTC time.
3. Check that the allowed-files line names 11 paths, that every file named in Steps 1 to 4 is among them, and that the draft holds no complete secret and no em dash.
4. Leave every other line as it is, and stage the package folder.

differs-by: the allowed-files list and steps come from a repository-wide trace of every importer, copy, hash and pinned test, not from adding the one file named in the last finding.
