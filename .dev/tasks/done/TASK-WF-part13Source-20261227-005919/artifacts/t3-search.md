argv: git grep -n -i -F understand-anything -- docs/getting-started/installation.md
exit code: 0
result: pass
complete: yes
summary: kind=command kept=17 of=17 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/t3-search-20261227T011913Z-1c52115a.log sha256=1c52115aa1e3ed8fcab19e6baccb18bcd1d2cd14b3a0c62b5cc4697566af7e53 bytes=2350 lines=17 redactions=0
@@ raw 1-17 sha256=1c52115aa1e3ed8fcab19e6baccb18bcd1d2cd14b3a0c62b5cc4697566af7e53
docs/getting-started/installation.md:451:**Understand-Anything is no longer installed by default.** IronClaude no longer
docs/getting-started/installation.md:453:`understand-anything@ironclaude` (Understand-Anything v2.10.6 from
docs/getting-started/installation.md:454:`Lum1104/Understand-Anything` at commit
docs/getting-started/installation.md:457:hand: set `"understand-anything@ironclaude": true` under `enabledPlugins` in
docs/getting-started/installation.md:462:`.understand-anything/config.json` (or `.ua/config.json`) has `autoUpdate` set to
docs/getting-started/installation.md:466:`~/.understand-anything/update-check.json`, and does nothing when
docs/getting-started/installation.md:471:**Removing a copy of Understand-Anything.** Versions of IronClaude before this
docs/getting-started/installation.md:472:one installed the unpinned `understand-anything@understand-anything` from the
docs/getting-started/installation.md:473:`Lum1104/Understand-Anything` marketplace. The installer leaves that copy as it
docs/getting-started/installation.md:475:pinned `understand-anything@ironclaude` beside it. While both copies are on and
docs/getting-started/installation.md:481:claude plugin marketplace remove understand-anything
docs/getting-started/installation.md:484:This removes the `understand-anything` marketplace, uninstalls
docs/getting-started/installation.md:485:`understand-anything@understand-anything`, removes its `enabledPlugins` entry and
docs/getting-started/installation.md:488:`~/.understand-anything/update-check.json`, and any `.understand-anything` folder
docs/getting-started/installation.md:497:claude plugin uninstall understand-anything@ironclaude
docs/getting-started/installation.md:500:Then set `"understand-anything@ironclaude"` under `enabledPlugins` in
docs/getting-started/installation.md:706:Two things work differently. The `ironclaude` marketplace (the pins for Ponytail and TypeSafe, and the pin for Understand-Anything, which is not switched on by default) is not copied into your settings: the installer writes it to `~/.claude/ironclaude-marketplace/` and registers it with `claude plugin marketplace add`. And on a machine whose settings already had the Playwright plugin turned on, the installer turns it off once and records that in `~/.claude/.superclaude-playwright-off`; it does not touch it again.
