cfaf3533085bfd3aac9fea448d5fa1e988038dc0
family=runbook-enables-none
defect form: a sentence in a document that cites the runbook says that the runbook enables no cron entry or that nothing is enabled per the runbook, while the rewritten runbook sections 0 and 0.1 describe the automatic path (the template installs the run-all cron entry at every boot, and the first-run check sets enabled to true).
search command: grep -n -E "enables none|none enabled per the runbook" docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
before-output:
515: ... (path B: a scheduler the owner chooses [UNVERIFIED; none enabled per the runbook, off by default] -> issue-watch once ...
1743: ... Whether any scheduler runs the watcher is [UNVERIFIED]; the runbook enables none (`issue-watcher-setup.md` sections 0, 7 and 8.7) |
coupled sites (other lines in the AC-named files that state or depend on the rule being fixed): line 1077 of the same file (the "Off by default" paragraph, already reworded in this task, cites sections 0, 0.1, 7 and 8.7 and says the runbook leaves a hand setup's scheduler to the owner); line 1055 ("off by default") restates only the code default of `enabled` and is not touched.
after (2nd search, same command): no hit for "enables none" or "none enabled per the runbook"; lines 515 and 1743 now state the hand path and the automatic path separately.
