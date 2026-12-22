145fa7b3f7f3d7fccf28f98700f8ebbef2e3b726
family gate-exit: the saved gate evidence ends with make test exit=2, so the AC4 claim "make test exits 0" is unmet.
command: grep -n -F -e "make test exit=" .dev/issues/1080/gate-test.log .dev/issues/1080/gate2-test.log .dev/issues/1080/gate3-test.log .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/t5-full-gate.md
before: gate-test.log: make test exit=2; gate2-test.log (written after the fix pass started): make test exit=2
coupled sites: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/t5-full-gate.md (the evidence file the AC4 brief names), .dev/issues/1080/gate-summary.md (the old gate summary, not an AC evidence file)
after: gate3-test.log: make test exit=0
