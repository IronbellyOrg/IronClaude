argv: git grep -n -i -F understand-anything -- docs/getting-started/installation.md
exit code: 0
result: pass
complete: yes
summary: kind=command kept=15 of=15 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/t3-refs-before-20261227T011840Z-f49d2fa4.log sha256=f49d2fa4cd95b4cd146b20fcef6be0e69eb85606fc49162ee91bf994bb6ff5bf bytes=2166 lines=15 redactions=0
@@ raw 1-15 sha256=f49d2fa4cd95b4cd146b20fcef6be0e69eb85606fc49162ee91bf994bb6ff5bf
docs/getting-started/installation.md:451:**Understand-Anything.** `understand-anything@ironclaude` is Understand-Anything
docs/getting-started/installation.md:452:v2.10.6 from `Lum1104/Understand-Anything`, pinned to commit
docs/getting-started/installation.md:456:`.understand-anything/config.json` (or `.ua/config.json`) has `autoUpdate` set to
docs/getting-started/installation.md:460:`~/.understand-anything/update-check.json`, and does nothing when
docs/getting-started/installation.md:464:out, set `"understand-anything@ironclaude": false` under `enabledPlugins` in
docs/getting-started/installation.md:467:**Moving from the unpinned `understand-anything@understand-anything`.** Earlier
docs/getting-started/installation.md:469:`understand-anything@understand-anything` from the `Lum1104/Understand-Anything`
docs/getting-started/installation.md:471:`superclaude update` adds the pinned `understand-anything@ironclaude` beside it,
docs/getting-started/installation.md:479:claude plugin marketplace remove understand-anything
docs/getting-started/installation.md:482:This removes the `understand-anything` marketplace, uninstalls
docs/getting-started/installation.md:483:`understand-anything@understand-anything`, removes its `enabledPlugins` entry and
docs/getting-started/installation.md:486:`~/.understand-anything/update-check.json`, which the pinned copy goes on using,
docs/getting-started/installation.md:487:and any `.understand-anything` folder in your projects. Later installs do not add
docs/getting-started/installation.md:690:| `enabledPlugins.understand-anything@ironclaude` | `true` | Pinned; see the Understand-Anything paragraph above |
docs/getting-started/installation.md:695:Two things work differently. The `ironclaude` marketplace (the pins for Ponytail, TypeSafe and Understand-Anything) is not copied into your settings: the installer writes it to `~/.claude/ironclaude-marketplace/` and registers it with `claude plugin marketplace add`. And on a machine whose settings already had the Playwright plugin turned on, the installer turns it off once and records that in `~/.claude/.superclaude-playwright-off`; it does not touch it again.
