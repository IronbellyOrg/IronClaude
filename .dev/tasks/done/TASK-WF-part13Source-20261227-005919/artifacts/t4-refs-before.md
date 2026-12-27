argv: git grep -n -i -F understand-anything -- CHANGELOG.md
exit code: 0
result: pass
complete: yes
summary: kind=command kept=4 of=4 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/t4-refs-before-20261227T012106Z-73f9ecdd.log sha256=73f9ecdd7bcfd717679c431f11f09d8de580f25e6d9034187b7799027d1fab16 bytes=1060 lines=4 redactions=0
@@ raw 1-4 sha256=73f9ecdd7bcfd717679c431f11f09d8de580f25e6d9034187b7799027d1fab16
CHANGELOG.md:42:### Changed: Understand-Anything and the browser download are pinned, and odd Orca output is no longer a crash (issue 1766, part 03)
CHANGELOG.md:44:- The default Understand-Anything plugin is now `understand-anything@ironclaude`, installed at tag v2.10.6 (commit `526d0b2a29bb4d63855e4f11e1bb2d9f6d219370`) through the pinned `ironclaude` marketplace. The settings defaults no longer add the `understand-anything` marketplace.
CHANGELOG.md:45:- If you switched the old id `understand-anything@understand-anything` off, you stay switched off: the new key is added as `false`.
CHANGELOG.md:46:- If the old, unpinned copy is on, the pinned one is added beside it, and while both are on and the pinned copy is installed at its pinned commit, every run that finds the `claude` program prints a line that names `claude plugin marketplace remove understand-anything` and says that the command also uninstalls the unpinned copy and, where it can, deletes the options and data Claude Code saved for it. The installer never removes the old copy itself.
