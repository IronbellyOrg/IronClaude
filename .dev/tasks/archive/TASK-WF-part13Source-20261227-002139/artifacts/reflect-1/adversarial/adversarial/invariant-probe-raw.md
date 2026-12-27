# Invariant probe, raw

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: The catalog file, the registered marketplace and the install records are enough for a by-hand switch-on to install the plugin, whatever earlier runs left behind.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: install_user_setup.py 461-477 re-reads all state each run; 509-531 writes the catalog, then adds or updates the marketplace, before 545-549 installs. A home with all three catalog plugins off has no catalog written until the switch-on run, which writes it (changed true). Plan line 55 keeps this order.

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: A marketplace update that failed or timed out on an earlier run is tried again before the hand-switched plugin is installed.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The update is queued only when _write_catalog reports a change or `stale` is non-empty (install_user_setup.py 529-531). The catalog is already on disk after the failed run, and a not-yet-installed plugin is never stale (478-485), so 'rerun superclaude install to retry' (591) never repeats the update. Matters only if claude caches a directory marketplace (not verified). Older behaviour; neither plan nor consensus mentions it.

ID: INV-003
CATEGORY: state_variables
ASSUMPTION: After the change the user's own true, false or missing value for the plugin key survives every run (consensus point 6).
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Settings writes touch enabledPlugins only at install_user_setup.py 271-277 (absent default ids) and 283-289 (Playwright only). A search of src/superclaude for enabledPlugins and plugin uninstall/disable found no other writer. install_plugins runs `plugin install` only for ids already true (460, plan line 55).

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: The `is True` test, a missing or non-object enabledPlugins block, a missing claude program, a catalog write error and a foreign marketplace named ironclaude all still behave correctly with the plugin only in the catalog.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: install_user_setup.py 450-452 (skip message), 458-459 (non-object becomes empty), 460 and plan line 55 (a string "true" is not installed, as today), 509-535 (both refusals drop every pinned id, this one included, and report it).

ID: INV-005
CATEGORY: guard_conditions
ASSUMPTION: The advice line the consensus wording tells a both-copies user to wait for is eventually printed: Claude Code records a gitCommitSha equal to the pin for this folder-of-a-repository (git-subdir) entry.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: install_user_setup.py 478-497: a record without that exact value is stale on every run, so `plugin update` repeats and the line never prints. Tests use a made-up record (test_install_user_setup.py 896). .dev/issues/1766/pr-body-1801.md 93 asked the real-install check to record the value; source.md 17 drops that check. Plan line 89 keeps the advice as 'true'.

ID: INV-006
CATEGORY: count_divergence
ASSUMPTION: The plan's counts and line numbers match the files.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Recounted: defaults 35-43 hold 9 plugin ids (8 after line 41); catalog 59-91 holds 3 entries; plan line 46 lists 7 starting values; guide total 28 = 10+3+5+9+1, so 27 and 8 are right; 6 tests after Step A and 3 after Step B trace as named; lines 41, 53, 460, 490 (installer), 690, 666, 695 (guide), 80-90, 341, 778, 784, 793-802, CHANGELOG 42-48 all match.

ID: INV-007
CATEGORY: count_divergence
ASSUMPTION: The counting recipe in the guide task reproduces the target of 27.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Plan line 119 says 'top-level keys without the catalog': the defaults file has 15 top-level keys, 14 without the catalog, giving 14+3+5+8+1 = 31. Plan line 113 requires 27, which needs the 4 groups left out too (10). The consensus already records this as a note.

ID: INV-008
CATEGORY: collection_boundaries
ASSUMPTION: The new work list is right for an empty list, an empty catalog, a user with no enabledPlugins block, ids present in both sources, and an id present only in the catalog.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Empty catalog gives empty `pinned` and never reads catalog['name'] (install_user_setup.py 473-477). No block gives an empty list and 'already installed' (458, 554-555). Plan line 55 skips ids already listed; `pinned` is a dict, so no repeats. Catalog-only id: market 'ironclaude' has no extraKnownMarketplaces source, so 536-544 adds no second marketplace.

ID: INV-009
CATEGORY: collection_boundaries
ASSUMPTION: The new 'leaves entries as the user has them' test cannot pass its no-command check on an empty command list.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The test being replaced asserts `calls` is non-empty before 'no command names the new id' (test_install_user_setup.py 383-384). Plan line 46 does not carry that assertion over, so a skipped plugin step (install_user_setup.py 451-452) or an empty list would still pass. Plan line 46 also has no both-true start value (noted by the consensus).

ID: INV-010
CATEGORY: interaction_effects
ASSUMPTION: Removing the rename entry (Task 2) after deleting the default (Task 1) changes no result for a user who opted out under the old id.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The map is read at install_user_setup.py 274 only for ids in the defaults, which no longer hold the new id; its other reader, line 490, becomes the plain string (plan line 83). Test readers are line 168 and the new assertion (plan line 78).

ID: INV-011
CATEGORY: interaction_effects
ASSUMPTION: Moving this plugin to the end of the work list has no effect beyond order.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: All installs share one deadline, also spent by the Orca step (install_user_setup.py 708, 713-714). The last entry is the first cut at 559-562, so the plan line 110 promise 'run superclaude install; the plugin is then installed' can need a second run. The cut is reported by name (588-591). The consensus examined the order change.

ID: INV-012
CATEGORY: interaction_effects
ASSUMPTION: The module's own description still tells the truth once the installer also installs catalog plugins that are not defaults.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: install_user_setup.py 15-16 says 'Plugins listed in the defaults are installed with the `claude` CLI'. Plan line 55 updates the function description and plan line 84 only lines 17-20. Wording only, since the catalog also sits in the defaults file.

ID: INV-013
CATEGORY: interaction_effects
ASSUMPTION: The new tests work with the existing helpers, and the existing helper homes keep their command lists under the new work list.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: _plugin_home (test file 744-748) writes only enabledPlugins and _recording_run (1061-1069) records argv; _pinned_home (968-986) switches on only ponytail. The exact command lists (856-859, 891-894, 1005-1008, 1042-1045, 1085-1093, 1160-1163, 1222) come from homes with no extra catalog id switched on, except 891, which is the gap being closed.

ID: INV-014
CATEGORY: sufficiency_challenge
ASSUMPTION: Step C alone means a user's true value ends as the plugin installed at the pinned commit. Falsified if the real Claude Code ignores `sha` on a git-subdir entry.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The installer only names the plugin (install_user_setup.py 545-549); Claude Code picks the commit. pr-body-1801.md 91 says this 'rests on its documentation' until a real install check, which source.md 17 lapses; plan line 110 still states it as fact for the guide, and line 24 marks only another claim unverified. Gates before it: 450-452, 457-460, 509-524, 559-564, 581-587. The consensus does not raise it.

ID: INV-015
CATEGORY: sufficiency_challenge
ASSUMPTION: After Step A exactly the six named tests fail and after Step B exactly the three named ones. Falsified by any failure already present before the first edit.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: By reading, the claim holds: A goes through defaults line 41, then install_user_setup.py 262-277 or 460, 509-513 and 545-549, to the asserts; B goes through 460, then 478-485 and 492-497, to test lines 891 and 944 (and the new true case). Lines 924-927 pass with no commands. Plan lines 39-64 save no run of the untouched test file, so a seventh failure cannot be told apart.

Not checked: no test, linter, formatter, installer or git command was run; what the real claude program records, caches or does for uninstall; guide lines outside 430-709; CHANGELOG below line 60.
