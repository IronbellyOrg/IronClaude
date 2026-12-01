eb7d022f236fe2aa04072a4fc1c6afb8a2234661
Family takes-line: defect form = a new run-time or discovery fact written on the one line of the page that contains "takes the aliases".
 command: grep -n -F -e "takes the aliases" docs/reference/model-aliases.md
 before: docs/reference/model-aliases.md:62 holds "(schema read on 2026-11-29, refused at run time on 2026-11-30; see below)"
 coupled sites: line 64 (the refusal sentence, which stays); the test test_alias_set_matches_doc reads only the backticked words of line 62.
after: takes-line
62:The exposed Agent-call `model` parameter takes the aliases `sonnet`, `opus`, `haiku` or `fable`.
