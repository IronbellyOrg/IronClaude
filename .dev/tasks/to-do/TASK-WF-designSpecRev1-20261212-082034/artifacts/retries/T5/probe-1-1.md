2d8416ade98b19518134959a81e8806f1fa50094
family runner-files-absent (F1.1)
defect form: the decision section holds no entry because the runner files that feed it are absent
search command: grep -n -F -e scaffolding .dev/issues/1272/eval-report.md
before-output:
  3:Status: SCAFFOLDING. The decision rule below is fixed before any run. No result exists yet; every result sec
  69:| brainstorm | scaffolding | scaffolding | scaffolding |
  70:| design | scaffolding | scaffolding | scaffolding |
  71:| workflow gate | scaffolding | scaffolding | scaffolding |
  72:| pull-request table | scaffolding | scaffolding | scaffolding |
  78:- E1 to E5 results (E3 scored): scaffolding
  79:- Arm results per case, with the parent sha, the input hashes and the sha256 of every staged primitive per 
  80:- Canary-cell result per arm: scaffolding
  81:- A/A flips: scaffolding
  82:- One-line alternative result per gate: scaffolding
  83:- Pasted real-host read-only output (verbatim from the runner's `host-reads.md`): scaffolding
coupled sites: eval-report.md section 4 (decision table) and section 5 (results); the plan Constraints line that forbids any task to write under eval/runner/ (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/TASK-WF-designSpecRev1-20261212-082034.md line 22); none of these can be changed by this task
family missing-test-evidence (F1.2)
defect form: an AC that asks for a test log in every branch has no log in the artifacts folder
search command: grep -n -F -e t5-tests.log .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/TASK-WF-designSpecRev1-20261212-082034.md
before-output:
  112:- In every branch the text "**Invoke**: `Skill sc-adversarial-protocol`" is still present, and these tests
coupled sites: ./artifacts/t5-tests.log (absent before the fix)
after: family runner-files-absent: unchanged (the output above is identical; no runner file may be written by this task)
after: family missing-test-evidence: ./artifacts/t5-tests.log now exists (273 passed, exit=0)
