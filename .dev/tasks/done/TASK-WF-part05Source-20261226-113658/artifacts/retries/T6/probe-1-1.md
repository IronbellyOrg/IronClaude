5f6155e02617087491bc5e3f16ffd9b7248389a1
family: wrong-stated-reason
defect form: a record of this package says the launch guard refuses the folder form of a test command, while the guard refuses the name of one test file and the plan is what holds the folder form back
command: grep -n -i 'guard' ./artifacts/t4-earlier-parts.md ./artifacts/t4-notes.md ./artifacts/t5-*.md ./artifacts/t6-*.md
before:
./artifacts/t4-earlier-parts.md:13:`tests/cli/test_install_hooks.py` is run by the coordinator, because the launch guard of the executor's session refuses any command that names that file.
./artifacts/t6-acceptance.md:5:The coordinator's log of this run has not arrived. The worker's launch guard refuses the
coupled sites: ./artifacts/t6-acceptance.md:5-7 (edited). ./artifacts/t4-earlier-parts.md:13 says the guard refuses any command that names the file, which is what the plan says; not edited.
after:
after: ./artifacts/t4-earlier-parts.md:13:`tests/cli/test_install_hooks.py` is run by the coordinator, because the launch guard of the executor's session refuses any command that names that file.
after: ./artifacts/t6-acceptance.md:5:The coordinator's log of this run has not arrived. The worker's launch guard refuses any
