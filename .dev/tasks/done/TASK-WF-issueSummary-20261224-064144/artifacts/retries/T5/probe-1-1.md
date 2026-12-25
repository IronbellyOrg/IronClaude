f72ca707dfa1c9b5734125d27cb6158d2858d398
family=coordinator-prefix-universal
defect form: a sentence says every typed line carries the prefix without naming the slash-command exception
search: grep -n -E 'type[sd]? into a worker' src/superclaude/core/WORKER-CONTRACT.md src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
coupled sites: the Continuation of Implement bullet of the contract (unchanged: another test refers to its wording) and the pinned sentence in tests/skills/test_coordinator_decide_step.py
before: WORKER-CONTRACT.md:206 ; watch.md:31

family=screen-overrule-route
defect form: a rule for overruling a sent answer covers screen answers, which have no reply route
search: grep -n -E 'overrul' src/superclaude/core/WORKER-CONTRACT.md src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
coupled sites: the Decide paragraph of the contract (already says the person answers a screen question)
before: watch.md:35 ; WORKER-CONTRACT.md:166
after: (family 1) each sentence now names the slash-command exception; (family 2) watch.md limits --kind owner to Dispatch questions
