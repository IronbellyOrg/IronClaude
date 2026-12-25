083fed9da87f5aac95025c594da2a5375d144769
family=who-starts-agents
defect form: the guide says the helper program does what the session does, or the reverse
search: git grep -n -E 'helper program|your session' -- docs/user-guide/commands.md
before:
docs/user-guide/commands.md:269
coupled sites: none found

family=exit-code-meaning
defect form: the guide gives a narrower cause for a result than the program
search: git grep -n -E 'status=PARTIAL|^\| [0-9] \|' -- docs/user-guide/commands.md
before:
docs/user-guide/commands.md:275 and the code rows
coupled sites: none found
after: docs/user-guide/commands.md:269 (program decides, session starts agents)
after: docs/user-guide/commands.md code rows 0, 2, 4, 5, 6, 7 widened from the program reason list
