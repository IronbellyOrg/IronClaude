# Documentation Context Card (issue 1120)

## Release context
No changelog or release note covers the match= contract or the reopen guard (branch A). Prior task issue 1030 held branch-landed.sh unchanged, so it does not bind this fix. The plugin mirror of the scripts is byte-checked by `tests/commands/test_closeout_command.py::test_closeout_plugin_mirror_is_a_byte_copy_of_src`, so the mirror must change with src.

## Architectural docs consulted
- docs/designs/sc-closeout.md (unknown currency; line 3 status line is stale, content dated 2026-11-19, matches the shipped scripts on lines 150-198 and 376-392). Sections: 275-296 (file-name comparison), 332 (reopen guard). CAUTION: the design itself prescribes the union retry (279, 282) and "later than" (332), so the fix changes documented text and the doc must be updated with it.
- refs/settle.md, SKILL.md, PROVENANCE.md: restate the guard only; no K or tie wording.

## Restrictions / decisions that constrain the fix
- branch-landed.sh may call only git `diff` (three-dot, `--no-renames`), `diff-tree` (`--no-renames`), `fetch`, `remote`; no rev-list/log/merge-base/--is-ancestor/python3 text anywhere in the file, comments included; no em or en dash; no `/home/` or `/Users/`; every git call keeps `</dev/null` (tests/skills/test_closeout_protocol.py 753-780, 817-823).
- `match=differs` must keep the no-write `escalated why=merge_differs` exit before any gh call (settle.sh 20-24, 799-802, 876-880; 948, 1118, 1211 from grep only).
- Timeline timestamps must keep the fixed-width UTC regex so string order is time order (settle.sh 379, 384).
- Precedent for tie handling: docs/designs/issue-watcher-status-pipelines.md:177 compares with `>=`.
- U2 in the design: how GitHub reports the merge commit of a rebase merge is UNVERIFIED in the doc; the existing test models it as the last rebased commit.

## Re-frame signals
- Both defects are consistent with the docs as written (the docs prescribe the union retry and strict "after"): consistency_with_docs for the diagnosis is `aligned` with the documented behaviour, but the documented behaviour is itself the defect named by the issue. Per the derivation rule this is a code-and-docs fix, not "the symptom is the documented contract": the issue owner asks for the contract to change, so `behavior_is_documented` stays false and the fix bundle includes the design-doc edit.
- An equal timestamp is a tie the doc never decided; the safe direction is to escalate (write nothing).
