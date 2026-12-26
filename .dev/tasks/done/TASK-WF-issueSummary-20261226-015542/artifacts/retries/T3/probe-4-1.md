9ec3fcf7f9ff4df4e45f9583c493128adc4e2a77
family: claim-incomplete
defect form: a pointer whose line range ends before the table or passage it points to
command: grep -n -e 'lines 461 to 470' -e 'lines 22 to 38' docs/designs/decide-call-sites.md .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t3-claims.md
before:
docs/designs/decide-call-sites.md:511: entry P-36 (the guide's table of launches runs to line 473) SITE
docs/designs/decide-call-sites.md:641: entry P-49 (the rules under the class table go on after line 38) SITE, a sibling found by this probe
.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t3-claims.md:20: the P-36 sentence in the claims file SITE
.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t3-claims.md:127: the P-49 sentence in the claims file SITE
coupled sites: the other pointers to a table or a run of lines in entries P-35 to P-72 were compared with their sources and end where the source ends: P-49 (class table, lines 14 to 20), P-64 (table rows, lines 40 to 43), P-69 (comment, lines 198 to 207), P-70 (function `check`, lines 123 to 159)
after (same command, run after the repair): no line matches. Entry P-36 now names lines 461 to 473, and entry P-49 says "from line 22 on"; the two sentences in the claims file were changed the same way.
