5cd90cc6f6652102a22ea188407533dacad6a0c9
family: canary-batch-misstated
defect form: the note says the review hides 8 test claims per batch and that the probe sent that same batch; a real batch holds 2 canaries among up to 6 real claims (stoprule.py build_batches)
command: grep -n -F -e "8 test claims" -e "same canary batch" -e "canary batch" .dev/eval-workspaces/exp-autonomy-suite/probe-grader/RESULT.md
before:
5:Background: the plan review inside the headless issue job suite uses a second model, the grader, to judge the reviewer's claims. The review script hides 8 tes
coupled sites: .dev/eval-workspaces/exp-autonomy-suite/probe-grader/RESULT.md line 79 (the batch held only the 8 canary claims and no real claim): already true, no edit
family: part02-start-condition
defect form: the note says approving the proposal lets part 02 start; the coordinator's order ties part 02 to the merge of part 01 and its own word
command: grep -n -F -e "part 02" .dev/eval-workspaces/exp-autonomy-suite/probe-grader/RESULT.md
before:
7:What each answer does: Approve the proposal: the grader seat stays `claude-haiku-5-5`, no line of the suite changes, and part 02 can start. Choose another can
coupled sites: none other; both mentions are on that one line
after (canary-batch-misstated):
5:Background: the plan review inside the headless issue job suite uses a second model, the grader, to judge the reviewer's claims. The review script keeps 8 tes
after (part02-start-condition):
(no hit means the flagged words are gone)
