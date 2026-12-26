6312313440d81af44c22254c74f6d3d20f3a5fcf
family: missed-asking-place
defect form: a command file whose own text names a flag or mode that exists to involve a person, while its coverage row says it never asks
command: git grep -n -e 'Person-mode flags' -- src/superclaude/commands
before:
src/superclaude/commands/adversarial.md:160 (--interactive: entry P-1)
src/superclaude/commands/auggie-review.md:141 (--remediation-offer: entry P-4; --post-pr: line 52 says "No confirmation prompt")
src/superclaude/commands/brainstorm.md:155 (--interactive: entry P-5)
src/superclaude/commands/business-panel.md:103 (--mode socratic: no entry, coverage row says never asks) SITE
src/superclaude/commands/cleanup.md:105 (--interactive: usage only; approval stop is entry P-7)
src/superclaude/commands/cli-eval.md:84 (none refused)
src/superclaude/commands/explain.md:104 (--format interactive: no entry, coverage row says never asks) SITE
src/superclaude/commands/implement.md:107 (none exists)
src/superclaude/commands/recommend.md:121 (--eval: refused because its runs are paid, not a question)
src/superclaude/commands/reflect.md:262 (none refused)
src/superclaude/commands/release-split.md:117 (--interactive: entry P-17)
src/superclaude/commands/research.md:124 (--strategy intent|unified: no entry, coverage row says never asks) SITE
src/superclaude/commands/spec-panel.md:460 (says its Socratic mode "does not wait for answers": ruling stands)
src/superclaude/commands/task.md:172 (none refused)
src/superclaude/commands/test.md:104 (--watch: refused because it never ends, not a question)
src/superclaude/commands/troubleshoot.md:175 (none refused)
coupled sites: src/superclaude/core/WORKER-CONTRACT.md line 14 also names `--monitor 1` (pr-submit), whose question "fix these? y/n" is named on src/superclaude/commands/pr-submit.md line 58 (ledger row ruled out, coverage row says never asks) SITE; the coverage rows of these four files; the ledger rows business-panel.md 129 and pr-submit.md 58
family: missing-field
defect form: an entry whose kind-of-answer field names none of the three kinds
command: grep -n -e 'Kind of answer: depends' docs/designs/decide-call-sites.md
before:
248:- Kind of answer: depends on the wait; the skill's entries say which.
coupled sites: none (every other entry names a kind)
family: wrong-source-summary
defect form: an entry that states its cited line or its command more widely than the source
command: grep -n -F -e 'graded by a script' -e 'typed go' docs/designs/decide-call-sites.md
before:
207:- What is asked: the coordinator shows the output of the merge check and waits "for the person's typed go".
325:- Command: `/sc:spec-panel-stoprule`, the variant of the panel review whose findings are graded by a script.
coupled sites: the heading of entry P-10 (line 203) and the coverage row of coordinator.md keep their meaning
after (all families, same commands, run after the fix):
missed-asking-place: the same 16 lines (source files are unchanged); the four SITE files now have entries P-31 to P-34 and their coverage rows name them
missing-field: no hit
wrong-source-summary:
203:### P-10: the typed go before a merge
207:- What is asked: the coordinator shows the output of the merge check and waits "for the person's typed go". The same line makes one exception: the owner's own pull requests "under standing order O
