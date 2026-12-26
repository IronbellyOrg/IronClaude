bb22bdfec862ad06cc0ab607275970a28a9ba25f tree=327857ef8fccd4712afbcbb02cdbb69a5cf5f074 review=r2-1
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
- **T5.AC1: met.** `docs/designs/decide-call-sites.md:97`. The table runs to line 227, with 131 entry headings and 131 rows, no duplicate on either side and no id on only one side.
- **T5.AC2: met.** `docs/designs/decide-call-sites.md:231`. Lines 231-235 hold five reasons, each with its entry id and file.
- **T5.AC3: met.** `docs/designs/decide-call-sites.md:58`. The rule (lines 56-58) comes before the table and says nothing is approved or decided.
- **T5.AC4: met.** `T5.AC4@/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md:122`. This is not from my own run, because the same guard blocked my status command that named `.claude`. It rests on your statement for `src/superclaude` and `plugins`, and on the session-start status snapshot, which lists nothing under `.claude`.
F2.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:235 anchor=src/superclaude/skills/sc-crash-recovery/refs/report-template.md:98 chk=n,y,n,n family=topfive-reason fix=take P-65 out of the five (P-7, approving removal of code that may still be used, rank 6, is the natural replacement) and renumber, or keep it, say the report already sorts the commands, and name what a call would add beyond that; in both cases correct the gain line of the P-65 entry at :1022 first=A2 origin=fix-induced: The fifth place rests on a recommended order being new help. The reason says "A recommended order would be advice only", and the entry says "Gain: high. A recommended order with reasons could save the person time". The crash-recovery skill already does this. Its report template, which `SKILL.md:91` tells it to follow, ends the command list with "(commands sorted by recommended order: diagnose-then-act, lowest-risk-first)", and lines 5 and 21 already sort the work most urgent first. Neither the reason nor the entry says so, so an owner picking "Top five" would open an issue to add an order that already exists.
F2.2 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:172 anchor=docs/designs/decide-call-sites.md:524 chk=n,y,n,n family=group-placement fix=move P-23 up among the high-gain places of group 5, in the order P-21, P-23, P-27, P-111, and renumber first=A2 origin=fix-induced: Line 58 says "places whose entry calls the gain high come first, then the others by entry id". The P-23 entry says "Gain: as for P-21", and P-21 says "Gain: high" (line 504). P-23 is still at rank 76, behind places such as P-1, P-3 and P-5 that are not rated high.
F2.3 sev=minor trigger=none ac=scope at=docs/designs/decide-call-sites.md:231 anchor=src/superclaude/skills/sc-issue-protocol/refs/create.md:129 chk=n,n,n,n family=topfive-reason fix=add half a sentence saying the overlap question already states a recommendation first=A2 origin=fix-induced: The reason for P-11 leaves out that for overlaps "the question first states the recommendation", so part of the claimed gain already exists. That line states no such recommendation for contradictions or duplicates, so the place still stands.
F2.4 sev=minor trigger=none ac=scope at=docs/designs/decide-call-sites.md:232 anchor=src/superclaude/commands/pr-submit.md:25 chk=n,n,n,n family=topfive-reason fix=say in the P-33 reason that monitor level 3 is the default, so the question comes up only when a person types level 1, or rank it lower first=A2 origin=fix-induced: The ranking rule counts how often a place interrupts a person. P-33 is second although its question never appears at the default level. The entry at line 625 admits the gain is limited, but the reason does not. No sentence is false.
F2.5 sev=minor trigger=none ac=scope at=docs/designs/decide-call-sites.md:91 anchor="every issue number or internal name is explained where it first appears" chk=n,n,n,n family=plain-english fix=write "validates how tasks are sorted into checking levels against test specifications" first=A2 origin=fix-induced: "tier classification" is not explained where it first appears. I read this as a wording weakness rather than a breach, because "tier" is an ordinary word.
review r3-1 tree=7056e276491e9686d9046f0a11a7029a9e0562e8 (attempt 3, after brief 3): all four criteria met, no blocking finding
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F2.1 resolved
F2.2 resolved
