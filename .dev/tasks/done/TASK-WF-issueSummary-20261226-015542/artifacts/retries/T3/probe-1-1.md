9ec3fcf7f9ff4df4e45f9583c493128adc4e2a77
family: ruled-out-against-definition
defect form: a ledger row ruled out because nothing is asked or nothing waits, although the cited line shows a person two or more options, decisions or findings to choose among (plan line 23 says waiting does not matter)
command: grep -n -e 'nothing waits' -e 'no answer is waited for' -e 'nothing is asked and nothing' -e 'asks nothing' .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
before:
64: commands/spec-panel-stoprule.md 215 (the search term matched inside other words; no options shown: ruling stands)
68: commands/spec-panel.md 206 (the same: ruling stands)
143: sc-brainstorm-protocol/SKILL.md 329 (prints two next commands to choose between) SITE
144: sc-brainstorm-protocol/SKILL.md 402 (says the user must choose `design` or `none`) SITE
148: sc-brainstorm-protocol/refs/handoff-routing.md 155 (the same two next commands) SITE
319: sc-crash-recovery/SKILL.md 19 (the report lists every piece of work and "The user picks where to focus") SITE
323: sc-crash-recovery/SKILL.md 91 (numbered next commands) SITE
324: sc-crash-recovery/SKILL.md 95 ("the user decides what to fire") SITE
326: sc-crash-recovery/SKILL.md 132 (one piece of advice, no set of options: ruling stands, reason reworded)
329: sc-crash-recovery/refs/report-template.md 71 (the heading of the next commands) SITE
335: sc-git-protocol/refs/branch.md 36 (a table of four lines, "The person chooses") SITE
393: sc-issue-protocol/templates/flags-decision.md 9 (a record of flags already decided; posts go up without approval: ruling stands, reason reworded)
395: sc-issue-protocol/templates/issue-summary.md 17 (one line per decision the summary leaves open) SITE
coupled sites: the coverage rows of sc-brainstorm-protocol, sc-crash-recovery, sc-git-protocol and sc-issue-protocol; sc-issue-protocol/templates/issue-feature-complex.md 57 (ruled out for another reason, reworded so it does not lean on waiting)
family: claim-overstated
defect form: an entry that states what its cited step does more widely than the source
command: grep -n -e 'the others stay with the person' -e 'prepared and not yet sent' -e 'before the clean-up deletes anything' docs/designs/decide-call-sites.md
before:
501: entry P-35 (leaves out the flag `--yes` and the case without a terminal)
641: entry P-49 (leaves out that a question of fact is looked up and answered without a Decide run)
651: entry P-50 (names only the answers not yet sent; the command mainly lists answers already sent)
coupled sites: entry P-36 says when the name question is asked; the guide line it cites adds that someone must be able to answer at a terminal (added)
after (both families, same commands, run after the fix):
ruled-out-against-definition: two hits remain, ledger lines 64 and 68 (command files, a search term matched inside other words; no options shown). The eight SITE rows now carry entry ids: branch.md 36 is P-64; crash recovery SKILL.md 19, 91, 95 and report-template.md 71 are P-65; brainstorm SKILL.md 329 and handoff-routing.md 155 are P-66; brainstorm SKILL.md 402 is P-67; issue-summary.md 17 is P-68. The four coverage rows name the new ids. Crash recovery SKILL.md 132, flags-decision.md 9 and issue-feature-complex.md 57 stay ruled out with reasons that do not lean on waiting.
claim-overstated: one hit remains, line 501, where entry P-35 now adds the flag `--yes` and the case without a terminal; entries P-49 and P-50 were reworded and no longer match; entry P-36 names the terminal condition.
