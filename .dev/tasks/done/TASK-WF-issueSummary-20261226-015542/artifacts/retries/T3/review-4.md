9ec3fcf7f9ff4df4e45f9583c493128adc4e2a77 tree=7847dae7d88889462730b7eb229c3cd699b8a763 review=r4-1
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F2.1 resolved
F2.2 resolved
F2.3 resolved
F3.1 resolved
F3.2 resolved
F4.1 resolved
F4.2 resolved
- **T3.AC1: met.** `T3.AC1@plan:89`, `artifacts/read-check.py:84`. I re-ran the range check on the files on disk in the 19 folders: 183 files, none with an incomplete read record.
- **T3.AC2: met.** `artifacts/places-ledger.md:101`, `:107`, `:316`. All 264 places the helpers listed have a ledger row, and no row in the 19 folders lacks a disposition.
- **T3.AC3: met.** `docs/designs/decide-call-sites.md:459-479`. There are 19 rows, and each row's entry ids match the ledger.
- **T3.AC4: met.** `docs/designs/decide-call-sites.md:497-875`. I read the source behind the skill entries, and each cited step shows the question or set of decisions described.
- **T3.AC5: met.** `docs/designs/decide-call-sites.md:497`. There are 72 entries, none with a missing field or a repeated id.
- **T3.AC6: met.** `T3.AC6@plan:94`. `git status` printed nothing for `src/superclaude` and `plugins`. I could not run it for `.claude`; the status snapshot from the start of this session shows nothing there.
F5.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:511 anchor=src/superclaude/skills/ccsession-tag/README.md:471 chk=n,y,n,n family=claim-incomplete fix=Change "lines 461 to 470" to "lines 461 to 473" first=A4 origin=new: The entry about naming a new session (P-36) says the guide's table of what each kind of launch does is at lines 461 to 470. The table runs to line 473. The range leaves out three kinds of launch where no question is asked: print mode, tagging switched off, and version, help or subcommand launches. The entry sends the reader to this table instead of repeating the conditions.
re-review r4-2 tree=2857cd8b56009421a1ef17cdfa2dc1c2808b6185 (after repair-4-1.md): all six criteria met, no blocking finding
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F2.1 resolved
F2.2 resolved
F2.3 resolved
F3.1 resolved
F3.2 resolved
F4.1 resolved
F4.2 resolved
F5.1 resolved
