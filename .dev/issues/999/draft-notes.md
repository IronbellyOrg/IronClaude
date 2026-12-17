# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- The claim-side blocked-by rule already exists as step 5 of `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (`gh api repos/<R>/issues/<N>/dependencies/blocked_by`, STOP `E-BLOCKED`); grep found no `blocked` handling anywhere in `src/superclaude/cli/issue_watch/`.
- Root cause in the watcher: `mark_pending` writes `launches=1` and `consumed_at` durably before the Orca launch call (`src/superclaude/cli/issue_watch/cycle.py:1184-1185`, `src/superclaude/cli/issue_watch/record.py:538-568`), and any non-zero Orca exit becomes an `unknown` outcome (`src/superclaude/cli/issue_watch/launch.py:380-403`) recorded as `launch_unknown` (`cycle.py:1200-1204`).
- Even the manual reset keeps the slot: `reset_entry` moves `consumed_at` into `consumed_log` so `day_cap_count` is unchanged (`src/superclaude/cli/issue_watch/record.py:699-720`).
- Live store read (read-only): `dispatch.json` entry 774 has `consumed_at` 2026-12-01T05:21:12Z, state `unknown`, `last_reason` `launch_unknown`, `operation_id` null; the audit lines of 2026-12-01T05:21:13Z carry the `launch_unknown` decision line for 774 and the cycle line `exit=7 reason=launch_unknown`; later cycles skip 774 as `already_dispatched`.
- `DAY_CAP = 6` and `_day_cap_reached` sit at `src/superclaude/cli/issue_watch/cycle.py:36` and `cycle.py:924-933`; tests live in `tests/issue_watch/` (test_cycle.py, test_record.py, test_github.py, test_cli.py).
- Related issues #848 (claim-side blocked stop), #819, #816, #820, #985 and #918 were taken from scout.md's possible-duplicates table with a one-line relation each; the description named #751, #772, #774, #816, #820, #819 only.
- The "issue about raising the cap to 50" could not be resolved to a number: scout.md's searches (launch_unknown, E-BLOCKED watcher, watcher blocked claim, day cap launch, watcher retries) found no such issue; it is listed by description in the body.
- Assumption: the watcher cannot read the claim session's internal STOP code (the Orca launch reply gives only an exit status), so the pre-launch blocked-by check is the reliable mechanism and the in-flight case is settled through the new reason on the next cycle rather than by parsing session output.
- Assumption: the fix's exact store transition for Step 3 (which state an already-launched blocked claim lands in) is left to the implementer; the body names the requirement (no cap slot, not `launch_unknown`, clear `blocked` reason), not the transition row.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None
