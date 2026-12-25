b497197735c723616128f5854fab256b590f66b6 tree=b3e46bf1d39415d3e63ec018f42e2c48091c59dd
F1.1 resolved
F2.1 resolved
T7.AC1 met docs/getting-started/installation.md:655
T7.AC2 met ./artifacts/t7-checks.log:2-5
T7.AC3 met docs/getting-started/installation.md:454-465
T7.AC4 met ./artifacts/t7-checks.log:20-22
F2.1 sev=blocking trigger=B2 ac=scope at=docs/getting-started/installation.md:474 anchor=src/superclaude/cli/install_user_setup.py:452 chk=n,y,n,n family=both-on-line-every-run fix=change "prints a line on every run while both are on" to "while both are on, prints a line on every run that finds the `claude` program" first=A1 origin=late: The note promises the reminder on every run, but the plugin step returns at `src/superclaude/cli/install_user_setup.py:451-452`, before the reminder is built at `:465-471`, when the `claude` program is not found. That run prints only "claude CLI not found; skipped". The effect is narrow, and the guide's wording is copied from the plan's Task 7 text.
