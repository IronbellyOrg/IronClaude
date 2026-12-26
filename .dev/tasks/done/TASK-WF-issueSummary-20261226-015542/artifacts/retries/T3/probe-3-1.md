9ec3fcf7f9ff4df4e45f9583c493128adc4e2a77
family: claim-overstated
defect form: an entry that states the rule for a launch in a folder named Coordinator without the conditions the launcher sets for it (a network origin address among them)
command: grep -n -e 'Coordinator' docs/designs/decide-call-sites.md
before:
511: entry P-36 ("A launch in a folder named `Coordinator` is not asked", with no condition) SITE
842: entry P-69, File and step (the guide's heading, quoted; no claim about the rule)
843: entry P-69, What is asked (the same rule, without the condition) SITE
coupled sites: none outside these two entries; the coverage row of the session tool's folder names ids only
family: claim-incomplete
defect form: an entry that describes what the command printed after the outstanding decisions lists, and leaves out part of the list
command: grep -n -e 'previous report' -e 'recorded send' docs/designs/decide-call-sites.md
before:
651: entry P-50 (names the answers sent since the previous report; leaves out the sent answers whose question is still open, however old) SITE
coupled sites: none; no other entry describes that command's output
after (both families, same commands, run after the repair):
claim-overstated: the same three lines match (511, 842, 843); lines 511 and 843 now state the condition of a network origin address with the guide lines 549 to 551, and line 842 is unchanged.
claim-incomplete: line 651 still matches; it now names every sent answer whose question is still open, the answers sent since the previous report, and the routed answers with no recorded send.
