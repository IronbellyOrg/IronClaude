# Pull request notes for issue 1786

Retire the hand-kept plugin copy `plugins/superclaude/` (149 files), its build script, `VERSION`, the two Makefile targets, the packaging lines and the installer fallback.

Refs IronbellyOrg/IronClaude#1786

## Who decided

The owner did not answer the retire question. A /sc:decide run picked it (run 20261227T091114Z-1671-1667-1786, question d3), relayed by the coordinator, who quoted the owner's chat words of 2026-12-27: "for my approvals coming up, run /sc:decide and decide for yourself". The plan was approved by a coordinator message carrying the plan hash. Nothing is merged until the coordinator has told the owner.

## Tests

No local full test run: the coordinator ruled it out and made the hosted checks the full gate (decision run 20261227T080304Z-hosted-gate-1789-1854). Run locally: the changed test files, `tests/core`, `tests/docs`, `tests/commands`, `tests/cli/test_verify_sync_hooks.py`, lint and `make verify-sync`. The pull request is opened only through `/sc:pr-submit --monitor 3`, against IronbellyOrg/IronClaude, base branch integration.

## Files changed outside the issue's allowed list

- `README.md`, `CLAUDE.md`, `PROJECT_INDEX.md`, developer, reference and user documents, the README files under `src/superclaude/`: they described the copy.
- `.secrets.baseline`: held an entry for a deleted file.
- `docs/testing/release/README.md` and the release-test catalogue: named the deleted baseline or the plugin folder.
- A diff over the 400-line cap comes with the retire answer.

## Reference searches

Recorded before each removal in `artifacts/t5-refs.md`, `t6-refs.md` and `t7-refs.md` of the task package. Package listing after the build: `artifacts/t6-wheel.md` (no `_plugins` folder).

## Remaining `git grep -n 'plugins/superclaude'` hits

- `CLAUDE.md` line 84: inside a checksum-pinned rule that needs the owner's yes to edit.
- `agents/sc-README.md`, `commands/sc-README.md`: root copies, out of scope here.
- `docs/designs/`, `docs/architecture/`, `docs/generated/`, `docs/memory/`, `docs/testing/master-51f0c9a1/`, `docs/reference/pm-agent-autonomous-reflection.md`: dated design and history records.
- `docs/developer-guide/agent-dispositions.md`: audit snapshot; the page says the copy was removed.
- `tests/cli/test_how_we_work_install.py`: guard that a retired file stays absent.
- Other files under `tests/`: made-up paths in fixtures and test data.

## Known notes (not fixed, no follow-up issue)

- `.claude-plugin/plugin.json` at the root is unchanged.
- The root `agents/` and `commands/` README files still say their files are copies from the plugin folder.
- `src/superclaude/scripts/clean_command_names.py` stays; the audit suggested retiring both copies together.
- `scripts/release_prep.py` line 113 still lists `plugins/`.
- `docs/developer-guide/sweep-engine.md` line 129, a past work-plan row, mentions the plugin copy.
- Open pull request 1978 edits `src/superclaude/cli/install_commands.py`; expect a conflict.
- The plan review ran with read-only reviewers only, without the calibration and debate steps.

## Findings of the issue: one outcome each

- C-0011: fixed by removal of the plugin copy, its build or VERSION.
- C-0015: fixed by removal of the plugin copy, its build or VERSION.
- C-0016: fixed by removal of the plugin copy, its build or VERSION.
- C-0017: fixed by removal of the plugin copy, its build or VERSION.
- C-0018: fixed by removal of the plugin copy, its build or VERSION.
- C-0019: fixed by removal of the plugin copy, its build or VERSION.
- C-0020: fixed by removal of the plugin copy, its build or VERSION.
- C-0021: fixed by removal of the plugin copy, its build or VERSION.
- C-0022: fixed by removal of the plugin copy, its build or VERSION.
- C-0023: fixed by removal of the plugin copy, its build or VERSION.
- C-0024: fixed by removal of the plugin copy, its build or VERSION.
- C-0025: fixed by removal of the plugin copy, its build or VERSION.
- C-0026: fixed by removal of the plugin copy, its build or VERSION.
- C-0027: fixed by removal of the plugin copy, its build or VERSION.
- C-0028: fixed by removal of the plugin copy, its build or VERSION.
- C-0029: fixed by removal of the plugin copy, its build or VERSION.
- C-0030: fixed by removal of the plugin copy, its build or VERSION.
- C-0031: fixed by removal of the plugin copy, its build or VERSION.
- C-0032: fixed by removal of the plugin copy, its build or VERSION.
- C-0033: fixed by removal of the plugin copy, its build or VERSION.
- C-0034: fixed by removal of the plugin copy, its build or VERSION.
- C-0035: fixed by removal of the plugin copy, its build or VERSION.
- C-0036: fixed by removal of the plugin copy, its build or VERSION.
- C-0037: fixed by removal of the plugin copy, its build or VERSION.
- C-0038: fixed by removal of the plugin copy, its build or VERSION.
- C-0039: fixed by removal of the plugin copy, its build or VERSION.
- C-0040: fixed by removal of the plugin copy, its build or VERSION.
- C-0041: fixed by removal of the plugin copy, its build or VERSION.
- C-0042: fixed by removal of the plugin copy, its build or VERSION.
- C-0043: fixed by removal of the plugin copy, its build or VERSION.
- C-0044: fixed by removal of the plugin copy, its build or VERSION.
- C-0045: fixed by removal of the plugin copy, its build or VERSION.
- C-0046: fixed by removal of the plugin copy, its build or VERSION.
- C-0047: fixed by removal of the plugin copy, its build or VERSION.
- C-0048: fixed by removal of the plugin copy, its build or VERSION.
- C-0049: fixed by removal of the plugin copy, its build or VERSION.
- C-0050: fixed by removal of the plugin copy, its build or VERSION.
- C-0051: fixed by removal of the plugin copy, its build or VERSION.
- C-0052: fixed by removal of the plugin copy, its build or VERSION.
- C-0053: fixed by removal of the plugin copy, its build or VERSION.
- C-0054: fixed by removal of the plugin copy, its build or VERSION.
- C-0055: fixed by removal of the plugin copy, its build or VERSION.
- C-0056: fixed by removal of the plugin copy, its build or VERSION.
- C-0057: fixed by removal of the plugin copy, its build or VERSION.
- C-0058: fixed by removal of the plugin copy, its build or VERSION.
- C-0059: fixed by removal of the plugin copy, its build or VERSION.
- C-0060: fixed by removal of the plugin copy, its build or VERSION.
- C-0061: fixed by removal of the plugin copy, its build or VERSION.
- C-0062: fixed by removal of the plugin copy, its build or VERSION.
- C-0063: fixed by removal of the plugin copy, its build or VERSION.
- C-0064: fixed by removal of the plugin copy, its build or VERSION.
- C-0065: fixed by removal of the plugin copy, its build or VERSION.
- C-0066: fixed by removal of the plugin copy, its build or VERSION.
- C-0067: fixed by removal of the plugin copy, its build or VERSION.
- C-0068: fixed by removal of the plugin copy, its build or VERSION.
- C-0069: fixed by removal of the plugin copy, its build or VERSION.
- C-0070: fixed by removal of the plugin copy, its build or VERSION.
- C-0071: fixed by removal of the plugin copy, its build or VERSION.
- C-0072: fixed by removal of the plugin copy, its build or VERSION.
- C-0073: fixed by removal of the plugin copy, its build or VERSION.
- C-0074: fixed by removal of the plugin copy, its build or VERSION.
- C-0075: fixed by removal of the plugin copy, its build or VERSION.
- C-0076: fixed by removal of the plugin copy, its build or VERSION.
- C-0077: fixed by removal of the plugin copy, its build or VERSION.
- C-0078: fixed by removal of the plugin copy, its build or VERSION.
- C-0079: fixed by removal of the plugin copy, its build or VERSION.
- C-0080: fixed by removal of the plugin copy, its build or VERSION.
- C-0081: fixed by removal of the plugin copy, its build or VERSION.
- C-0082: fixed by removal of the plugin copy, its build or VERSION.
- C-0083: fixed by removal of the plugin copy, its build or VERSION.
- C-0084: fixed by removal of the plugin copy, its build or VERSION.
- C-0085: fixed by removal of the plugin copy, its build or VERSION.
- C-0086: fixed by removal of the plugin copy, its build or VERSION.
- C-0087: fixed by removal of the plugin copy, its build or VERSION.
- C-0088: fixed by removal of the plugin copy, its build or VERSION.
- C-0089: fixed by removal of the plugin copy, its build or VERSION.
- C-0090: fixed by removal of the plugin copy, its build or VERSION.
- C-0091: fixed by removal of the plugin copy, its build or VERSION.
- C-0092: fixed by removal of the plugin copy, its build or VERSION.
- C-0093: fixed by removal of the plugin copy, its build or VERSION.
- C-0094: fixed by removal of the plugin copy, its build or VERSION.
- C-0095: fixed by removal of the plugin copy, its build or VERSION.
- C-0096: fixed by removal of the plugin copy, its build or VERSION.
- C-0097: fixed by removal of the plugin copy, its build or VERSION.
- C-0098: fixed by removal of the plugin copy, its build or VERSION.
- C-0099: fixed by removal of the plugin copy, its build or VERSION.
- C-0100: fixed by removal of the plugin copy, its build or VERSION.
- C-0101: fixed by removal of the plugin copy, its build or VERSION.
- C-0102: fixed by removal of the plugin copy, its build or VERSION.
- C-0179: fixed by removal of the plugin copy, its build or VERSION.
- C-0180: fixed by removal of the plugin copy, its build or VERSION.
- C-0181: fixed by removal of the plugin copy, its build or VERSION.
- C-0182: fixed by removal of the plugin copy, its build or VERSION.
- C-0183: fixed by removal of the plugin copy, its build or VERSION.
- C-0184: fixed by removal of the plugin copy, its build or VERSION.
- C-0185: fixed by removal of the plugin copy, its build or VERSION.
- C-0186: fixed by removal of the plugin copy, its build or VERSION.
- C-0187: fixed by removal of the plugin copy, its build or VERSION.
- C-0188: fixed by removal of the plugin copy, its build or VERSION.
- C-0189: fixed by removal of the plugin copy, its build or VERSION.
- C-0190: fixed by removal of the plugin copy, its build or VERSION.
- C-0191: fixed by removal of the plugin copy, its build or VERSION.
- C-0192: fixed by removal of the plugin copy, its build or VERSION.
- C-0193: fixed by removal of the plugin copy, its build or VERSION.
- C-0194: fixed by removal of the plugin copy, its build or VERSION.
- C-0195: fixed by removal of the plugin copy, its build or VERSION.
- C-1018: known note: `VERSION` is gone; the other version numbers still differ.
- C-1023: fixed by removal of the plugin copy, its build or VERSION.
- C-1034: known note: the plugin leftovers are gone; other upstream leftovers were not reviewed.
- C-1113: fixed by removal of the plugin copy, its build or VERSION.
- C-1114: fixed by removal of the plugin copy, its build or VERSION.
- C-1115: fixed by removal of the plugin copy, its build or VERSION.
- C-1116: fixed by removal of the plugin copy, its build or VERSION.
- C-1117: fixed by removal of the plugin copy, its build or VERSION.
- C-1118: fixed by removal of the plugin copy, its build or VERSION.
- C-1119: fixed by removal of the plugin copy, its build or VERSION.
- C-1120: known note: the plugin copy of the script is removed; the source copy keeps the fault.
- C-1121: known note: the plugin copy of the script is removed; the source copy keeps the fault.
- C-1122: fixed by removal of the plugin copy, its build or VERSION.
- C-1132: fixed by removal of the plugin copy, its build or VERSION.
- C-1145: fixed by removal of the plugin copy, its build or VERSION.
- C-1161: fixed by removal of the plugin copy, its build or VERSION.
- C-1360: known note: the plugin copy of the script is removed; the source copy keeps the fault.
- C-1361: fixed by removal of the plugin copy, its build or VERSION.
- C-1362: fixed by removal of the plugin copy, its build or VERSION.
- C-1363: fixed by removal of the plugin copy, its build or VERSION.
- C-1364: fixed by removal of the plugin copy, its build or VERSION.
- C-1365: fixed by removal of the plugin copy, its build or VERSION.
- C-1366: fixed by removal of the plugin copy, its build or VERSION.
- C-1367: fixed by removal of the plugin copy, its build or VERSION.
- C-1368: fixed by removal of the plugin copy, its build or VERSION.
- C-1369: fixed by removal of the plugin copy, its build or VERSION.
- C-1370: fixed by removal of the plugin copy, its build or VERSION.
- C-1371: fixed by removal of the plugin copy, its build or VERSION.
- C-1372: fixed by removal of the plugin copy, its build or VERSION.
- C-1373: fixed by removal of the plugin copy, its build or VERSION.
- C-1374: fixed by removal of the plugin copy, its build or VERSION.
- C-1377: fixed by removal of the plugin copy, its build or VERSION.
- C-1378: fixed by removal of the plugin copy, its build or VERSION.
- C-1379: fixed by removal of the plugin copy, its build or VERSION.
- C-1380: fixed by removal of the plugin copy, its build or VERSION.
- C-1381: fixed by removal of the plugin copy, its build or VERSION.
- C-1382: fixed by removal of the plugin copy, its build or VERSION.
- C-1384: fixed by removal of the plugin copy, its build or VERSION.
- C-1385: fixed by removal of the plugin copy, its build or VERSION.
- C-1387: fixed by removal of the plugin copy, its build or VERSION.
- C-1388: fixed by removal of the plugin copy, its build or VERSION.
- C-1389: fixed by removal of the plugin copy, its build or VERSION.
- C-1390: fixed by removal of the plugin copy, its build or VERSION.
- C-1391: fixed by removal of the plugin copy, its build or VERSION.
- C-1392: fixed by removal of the plugin copy, its build or VERSION.
- C-1393: fixed by removal of the plugin copy, its build or VERSION.
- C-1396: fixed by removal of the plugin copy, its build or VERSION.
- C-1397: fixed by removal of the plugin copy, its build or VERSION.
- C-1398: fixed by removal of the plugin copy, its build or VERSION.
- C-1399: fixed by removal of the plugin copy, its build or VERSION.
- C-1400: fixed by removal of the plugin copy, its build or VERSION.
- C-1401: fixed by removal of the plugin copy, its build or VERSION.
