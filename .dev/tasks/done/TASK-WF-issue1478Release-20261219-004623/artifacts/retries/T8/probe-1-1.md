b06213c2a02c145b155fbc268ec0bc53321c6216
family=overclaim
defect form: a cause or a sufficiency is stated as proven where the artifacts say not proven or not tested
command: grep -n -i -E "self-update|hasCompletedOnboarding|outlives|restart of this machine|DISABLE_AUTOUPDATER" docs/designs/sc-release-testing.md
coupled sites: the one-time setup paragraph and the keeping-the-pairing paragraph
before:
305:*One-time setup on the new workspace.* First, Claude Code's first-run screens stop a s
309:*Keeping the pairing up.* A restart of the workspace keeps the pairing (the saved entr
446:| Waiver with a reason, bound to a head (D6.7) | A silent waiver; a waiver that outliv
family=a5-result-exactness
defect form: the A5 results mix runs or hide a difference in setup between runs
command: grep -n -i -E "A5 Part|tree unchanged|as-written|AUTOINIT" docs/designs/sc-release-testing.md
coupled sites: the results paragraph
before:
315:*Entering a typed line.* Use the terminal surface only. The chat surface (`--surface c
323:*Results on this workspace.* G06 Tier C: eight entries typed and read back, and every 
family=surface-proof
defect form: a surface is adopted or rejected without the evidence line for its being interactive and through ccsession-orca
command: grep -n -i -E "terminal surface|chat surface|entrypoint" docs/designs/sc-release-testing.md
coupled sites: the entering-a-typed-line paragraph
before:
315:*Entering a typed line.* Use the terminal surface only. The chat surface (`--surface c
after: probe re-run: hits at 303 305 309 446
