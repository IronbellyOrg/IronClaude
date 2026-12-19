Review r1-1 of Task 13 (first review). Earlier blocking findings: none. Acceptance criteria T13.AC1 to T13.AC3 met; five findings, all confirmed by the probe:
F1.1 (constraint) the command-table row of /sc:release-prep in docs/user-guide/commands.md was named by the task for editing and was left unchanged ("edits five files, commits on the current branch, and opens a pull request").
F1.2 (false) the scope-leg sentence of the release-prep section still said it fails on any path outside the five prep paths; the script now passes docs paths under --docs and the paths of a docs commit after the merge.
F1.3 (false) the changelog entry said scripts/release_prep.py gains the stop codes E-SYNC, E-PROTECT and E-DOCS-COMMIT; they live in the prep skill and command, not the script.
F1.4 (constraint) the Related line of the /sc:release section lost /sc:post-release; the design keeps that line.
F1.5 (constraint) the "From 6.4.1" sentence was dropped; the design keeps it as history ("before this change").
