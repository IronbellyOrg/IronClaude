review: final, outside the 4-review cap

## Evidence block
- Line 114 matches the code: `install_user_setup.py:509-513` rewrites the catalog only when Ponytail or TypeSafe is switched on, and lines 450-452 stop early without `claude`.
- Line 141: `version_pinned` adds one test in that file (`test_install_user_setup.py:1418`). It fakes the outside programs.
- Line 90: the helper `_pinned_home` (tests 968-986) gives that setup. At the shipped Ponytail pin no command is due, so "no command" and "bytes unchanged" can be met.
- Line 96: `_read_json` (code 409-414) returns empty for bad JSON or a list, so the shipped catalog is written.
- Line 37: every hit in `tests/` for the named constant and tests sits in code that Task 1 replaces or removes.
- Lines 21, 22 and 43 agree with the code and the requirements.

## Findings
none in the changed text.

## Follow-up candidates
- Note (F1, origin=unchanged): `docs/getting-started/installation.md:510-511` says every install and update writes the catalog, and plan line 21 also says "on every run". The new sentence, which matches the code, says this happens only under a condition. The guide would say both.
- Note (F2, origin=unchanged): plan line 24 says changed tests must fail before the product edit. The `legacy-tool` test (line 43) already passes then, because today's code leaves that id alone. Line 51 requires only the other two tests to fail, so no check is unpassable.

## What I covered
I read the plan, `source.md`, `install_user_setup.py`, the named test parts and `installation.md` 445-523, and searched the tests. Not checked: no tests or commands run, file hashes not verified, earlier plan not re-read (I relied on your diff for the old text), Claude Code's own plugin loading. A launch-level guard hook blocked sending this as a message, so this reply is the report.

verdict: PASS

## Findings block
```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "it is rewritten only when Ponytail or TypeSafe is switched on", "refs": [], "claim": "Note: the guide's older sentence that every install writes the catalog will sit beside this conditional one."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Changed tests are written first and must fail before the product edit of the same task", "refs": [], "claim": "Note: the legacy-tool test already passes before the defaults edit, against this general line."}
```
