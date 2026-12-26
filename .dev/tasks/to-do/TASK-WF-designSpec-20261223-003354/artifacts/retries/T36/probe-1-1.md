083fed9da87f5aac95025c594da2a5375d144769
family=missed-doc
defect form: a doc still calls the command temporary or v0
search: git grep -n -i -E 'temporary.*handoff|handoff.*temporary|handoff.*v0' -- docs
before:
docs/developer-guide/coordinator-standing-interface.md:155
coupled sites: none found
after: only unrelated matches in docs/designs/peer-coordinator-discovery-check.md:27-28

family=exit-code-meaning
defect form: the guide gives a narrower cause for a result than the program
search: git grep -n -E 'status=PARTIAL|^\| [0-9] \|' -- docs/user-guide/commands.md
before:
docs/user-guide/commands.md:283
coupled sites: none found
after: docs/user-guide/commands.md:283 (causes widened)

family=partial-meaning
defect form: the guide gives a narrower cause for a result than the program
search: git grep -n -F 'status=PARTIAL' -- docs/user-guide/commands.md
before:
docs/user-guide/commands.md:275
coupled sites: none found
after: docs/user-guide/commands.md:275 (reviewer failure added)
