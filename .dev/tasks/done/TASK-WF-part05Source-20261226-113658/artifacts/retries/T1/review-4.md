b08226fb8750ebcb7cd5ad15f20531e9d8264920 tree=7e234f4f76e9a0cf3df0389b5671d49d3bb7ea6f
F1.1 resolved
F1.2 resolved
F2.1 resolved
F3.1 resolved
F4.1 resolved
F3.1 is closed by the second route its fix named: a new approved run whose script is in `./artifacts/` (`./artifacts/t1-proof.md:7`, `./artifacts/t1-proof-run.sh:6-11`). The earlier run's two scripts are still in `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/issues/1766/worker-spec/`, and the record says so (`./artifacts/t1-proof.md:58`).
**T1.AC1 unmet (F4.5).** Every item the criterion lists is present and matches the log (`T1.AC1@./artifacts/t1-proof.md:1`, `:11`, `:23`, `:27-32`; `./artifacts/t1-proof-run.log:32`, `:82`, `:105`). The only fault is F4.5.
**T1.AC2 unmet (F4.4).** The criterion's three requirements hold for the recorded run (`T1.AC2@./artifacts/t1-proof-run.log:201-208`; `./artifacts/t1-proof-run.sh:11`, `:53`, `:114`). The only fault is F4.4.
**T1.AC3 met.** The first line is `proof: succeeded`, so this criterion does not apply (`T1.AC3@./artifacts/t1-proof.md:1`).
F4.4 sev=blocking trigger=B2 ac=T1.AC2 at=./artifacts/t1-proof.md:60 anchor=/tmp/sc-part05-prompt-T1-4-1.md:2 chk=n,y,n,n family=file-count fix=In line 60, replace "three such files exist, and the review of this record adds one" with "one for each review round". first=A4 origin=late: The record says three review prompt files exist and this review adds one. Before this review there were already four (rounds T1-1-1, T1-2-1, T1-3-1 and T1-4-1), and this review's file (T1-4-2) makes five. No proof result depends on the number.
F4.5 sev=note trigger=none ac=T1.AC1 at=./artifacts/t1-proof.md:5 anchor=./artifacts/t1-proof.md:60 chk=n,y,n,n family=result-source fix=In line 5, delete the whole sentence that starts "Statements that do not come from that log say where they come from", and keep "Every result of the proof below is taken from that log." first=A4 origin=fix-induced: Line 5 says statements not taken from the log name their source, and lists four places. Some are not from the log and not in that list, such as line 60 (the review tooling) and the temporary-folder setting `TMPDIR` in line 13, which is in the script (`./artifacts/t1-proof-run.sh:9`) but not in the log. No proof result is affected.
