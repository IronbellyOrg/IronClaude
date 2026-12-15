card_for: reviewer-2
mode: pre
persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: claude-gw-tier2[1m] (the reviewer's own self-report; the haiku alias of this workspace)
source: panel/cards/reviewer-2.md
card: "Verdict: FAIL. Every original finding has a task, but the job-comparison task has an acceptance check that cannot pass\
  \ before its fix. Its runbook command change is insufficiently specified. The coverage matrix omits the revision requirements.\n\
  \n## What I checked\n- Compared all 16 graded findings, the owner-run staging work and all 11 recommended changes with the\
  \ 18 tasks.\n- Checked every Revision 1 repair, shared-file ordering, defect versus preservation tests, new-size-limit prohibition\
  \ and the ban on GitHub creations for the owner-run staging work.\n- Read the relevant current script, tests, fixtures,\
  \ command, skill, guides and staging runbook.\n\nNot checked: No commands, tests, live GitHub operations or implementation\
  \ changes were run.\n\n## Gaps\n\n1. Blocking (Decision): the preservation baseline requires new output. Task 5 labels the\
  \ equal-set case preservation while requiring its PASS message to describe equal Tests-workflow job names. The current message\
  \ only says checks have the same names. That assertion fails before the fix, violating Task 5's before-run acceptance and\
  \ the revision's preservation rule. Split the new-message assertion into a defect case. Keep old-endpoint answers compatible\
  \ during the before-run when moving existing test cases to job answers.\nEvidence: .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md:114-123;\
  \ scripts/staging_parity.py:650-654; .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/source.md:285.\n\n2. Blocking (Decision):\
  \ the proof evidence command is not required to match the corrected comparison. Task 5 requires a new P2 sentence and sentence\
  \ pin, but does not explicitly require replacing its command. The current command collects all commit checks, while the\
  \ repaired script compares only Tests-workflow jobs. Require matching reads for the named P2 proof check; preserve the separate\
  \ P3 evidence because its current instruction is the same read.\nEvidence: .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md:118-126;\
  \ docs/developer-guide/branch-protection.md:136-137; .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/source.md:197.\n\
  \n3. MAJOR, non-blocking: the matrix excludes the revision requirements. Its 28 rows cover original findings and recommended\
  \ changes, but none covers the four blocking repairs, three medium repairs, two notes, constraints clarification or two\
  \ retained decisions. Searching revision labels and source spans returned no matches. Most requirements have substantive\
  \ task coverage, but the matrix does not measure the full spec.\nEvidence: .dev/reflect/pre-TASK-WF-reviewRev1-20261215-065846-20261215070253/artifacts/coverage-matrix.yaml:1-17;\
  \ .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/source.md:282-302.\n\n## Findings block\n\n```findings-v2\n{\"id\"\
  :\"F1\",\"severity\":\"CRITICAL\",\"blocking\":true,\"category\":\"unpassable-check\",\"lens\":\"reflect-pre\",\"claim\"\
  :\"Task 5 calls the new Tests-specific PASS message a preservation assertion, but the current message lacks that wording.\
  \ Its required passing before-run cannot pass. Separate the new message assertion from preservation checks.\",\"refs\":[\"\
  B4\",\"CR-05\"],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md\"\
  ,\"line_start\":114,\"line_end\":123},{\"role\":\"spec\",\"path\":\".dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/source.md\"\
  ,\"line_start\":285,\"line_end\":285}]}\n{\"id\":\"F2\",\"severity\":\"MAJOR\",\"blocking\":true,\"category\":\"missing-requirement\"\
  ,\"lens\":\"reflect-pre\",\"claim\":\"Task 5 requires a new P2 sentence but not a Tests-only evidence command. The current\
  \ command reads all commit checks, unlike the repaired script. Require matching reads and preserve P3's separate workflow\
  \ evidence.\",\"refs\":[\"CR-05\"],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md\"\
  ,\"line_start\":118,\"line_end\":126},{\"role\":\"spec\",\"path\":\".dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/source.md\"\
  ,\"line_start\":197,\"line_end\":197}]}\n{\"id\":\"F3\",\"severity\":\"MAJOR\",\"blocking\":false,\"category\":\"other\"\
  ,\"lens\":\"reflect-pre\",\"claim\":\"The 28-row coverage matrix omits every Revision 1 requirement: B1-B4, M5-M9, the constraints\
  \ clarification and retained decisions. Its coverage figure measures only the original review, not the full spec.\",\"refs\"\
  :[\"B1\",\"B2\",\"B3\",\"B4\",\"M5\",\"M6\",\"M7\"],\"citations\":[{\"role\":\"spec\",\"path\":\".dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/source.md\"\
  ,\"line_start\":278,\"line_end\":302}]}\n```\n\nreviewer_model_self_report: claude-gw-tier2[1m] (session-provided model\
  \ identifier).\n\n```yaml\ncalibration:\n  per_finding:\n    F1: 0.88\n    F2: 0.45\n    F3: 0.85\n```\n"
