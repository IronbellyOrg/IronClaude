card_for: reviewer-1
mode: pre
persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5
model_observed: claude-gw-tier1b[1m] (the reviewer's own self-report; the sonnet alias of this workspace)
source: panel/cards/reviewer-1.md
card: "## Gaps (all paths relative to the repo root; plan = .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md)\n\
  \n1. BLOCKING. Task 5 lists tests that read jobs data as preservation cases (pass before and after the fix), but the old\
  \ script cannot pass them.\n- The cases are the missing-job FAIL, the new PASS text, and the two moved cases (latest merge\
  \ by merged_at, cut-from cut-off).\n- The unchanged ci_checks reads only commits/<sha>/check-runs (scripts/staging_parity.py:576-581,\
  \ 611, 636). It never reads actions/runs/<id>/jobs, so job data in a test does nothing before the fix.\n- In the before-run\
  \ the missing-job case gets PASS instead of FAIL, the moved cut-from case's second half (tests/identity/test_staging_parity.py:589-590,\
  \ expects FAIL) gets PASS, and the PASS-text check fails.\n- Plan lines 116, 118 and 123 plus Constraint 26 (plan line 26)\
  \ require the before-run to show them passing. That cannot happen as written.\n- Fix: drive both the check-runs answer and\
  \ the jobs answer in each case, or list them as defect cases.\n\n2. BLOCKING. Task 9 tells the Will Not line (SKILL.md:376)\
  \ to add \"(`gh pr create --head` pushes nothing)\" (plan line 187).\n- WRITE_VERB_RE (tests/skills/test_worker_contract.py:3137-3140)\
  \ matches `gh pr`.\n- _check_all_classified (same file, :3194-3201) fails on any hit line missing from WRITE_VERB_CLASSIFICATION.\
  \ SKILL.md:376 has no entry today.\n- Task 9's acceptance \"test_worker_contract.py passes\" (plan line 191) therefore fails\
  \ as written, and the plan never mentions a registry row.\n- The audit also covers src/superclaude/commands, so Task 10\
  \ has the same risk if it copies the phrase.\n- Fix: drop the parenthetical, or plan the registry row (that file is a shared\
  \ file under Constraint 22).\n\n3. MAJOR, not blocking. Task 13 names the wrong rows in pr-submit.md (plan line 264).\n\
  - The plan says \"the Options row for --resume and the Activation line for --frozen-head\".\n- The retype text is in the\
  \ --frozen-head Options row (src/superclaude/commands/pr-submit.md:58). The --resume row (:62) and the Activation line (:117)\
  \ hold none. The --worktree line (:118) must stay.\n- In docs/user-guide/commands.md the retype is in the \"**Frozen head:**\"\
  \ paragraph (:635), not a row.\n- The plan's own acceptance (plan line 270) would catch the miss, but the instruction misdirects\
  \ the executor.\n\n4. MAJOR, not blocking. CR-10's design half is marked owner-only on the premise that the design lives\
  \ on another branch (plan Tasks 16 and 18, plan line 307).\n- A tracked copy is in this checkout: docs/designs/sc-release-testing.md:540\
  \ holds D19.2 \"waits for CI\" and \"No rebase clamp is needed\". The line number matches the review's cite.\n- An OWNER-GATED\
  \ status needs a reason code cannot do the work, and that fails for a tracked file. The handoff's \"real old text\" is checked\
  \ only against `git show` of the other branch.\n- It is not blocking because source.md:202 and :231 defer the edit \"when\
  \ the design is next edited\".\n- Fix: patch the tracked copy, or state why it is left.\n\n5. MAJOR, not blocking. Task\
  \ 5 rewrites only the P2 sentence (plan line 120).\n- P2's \"How it is read\" cell (docs/developer-guide/branch-protection.md:136)\
  \ still prints all check-runs, and P3 says \"the same read\" (:137).\n- The proof head also carries the path-filtered Boundary\
  \ Guards and Contract checks, so that command compares more names than the script's equality over Tests jobs.\n- The acceptance\
  \ (plan line 126) checks only the sentence and the PASS text, so it can pass while the command contradicts it.\n\n6. MAJOR,\
  \ not blocking. Task 18 depends only on Task 17 (plan lines 329-331).\n- Through Tasks 13, 16 and 15, that chain never reaches\
  \ Tasks 1-7 or Task 14.\n- The ledger acceptance (plan line 340) needs every FIXED row to name a file and a test in the\
  \ diff, and CR-07's issue number comes from Task 14.\n- This breaks any scheduler that follows the \"Depends on\" lines.\n\
  \n7. MINOR. test_tn50_core_pure_no_gh_git_tokens (tests/pr_submit/test_static_grep.py:37-51, 136-147) covers loop-guard.md,\
  \ auggie-fallback.md, state-machine.md, fsm.py and ci.py. Task 13 names only state-machine.md, and Tasks 9 and 12 edit two\
  \ of the others. The state-machine rewrite must also keep \"adds no new state\" (test_static_grep.py:958).\n\n## Findings\
  \ block\n\n```findings-v2\n{\"id\":\"F1\",\"severity\":\"CRITICAL\",\"blocking\":true,\"category\":\"unpassable-check\"\
  ,\"lens\":\"reflect-pre\",\"claim\":\"Task 5 lists job-data cases (extra-name, missing-name FAIL, PASS text, moved cut-from\
  \ case) as preservation cases that pass before the fix, but the old ci_checks reads only check-runs and ignores jobs, so\
  \ they fail in the before-run.\",\"refs\":[\"B4\",\"CR-05\"],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md\"\
  ,\"line_start\":116,\"line_end\":123},{\"role\":\"plan\",\"path\":\"scripts/staging_parity.py\",\"line_start\":576,\"line_end\"\
  :581}]}\n{\"id\":\"F2\",\"severity\":\"CRITICAL\",\"blocking\":true,\"category\":\"unpassable-check\",\"lens\":\"reflect-pre\"\
  ,\"claim\":\"Task 9 tells the Will Not line to add (`gh pr create --head` pushes nothing); the write-verb audit matches\
  \ gh pr and needs a registry row, so the acceptance 'test_worker_contract.py passes' fails as written and no registry edit\
  \ is planned.\",\"refs\":[\"CR-11\"],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md\"\
  ,\"line_start\":187,\"line_end\":191},{\"role\":\"plan\",\"path\":\"tests/skills/test_worker_contract.py\",\"line_start\"\
  :3137,\"line_end\":3201}]}\n{\"id\":\"F3\",\"severity\":\"MAJOR\",\"blocking\":false,\"category\":\"other\",\"lens\":\"\
  reflect-pre\",\"claim\":\"Task 13 sends the retype removal to the --resume Options row and the --frozen-head Activation\
  \ line of pr-submit.md; neither holds it. It is in the --frozen-head Options row (line 58). commands.md has it in a paragraph,\
  \ not a row.\",\"refs\":[\"CR-02\"],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md\"\
  ,\"line_start\":264,\"line_end\":264},{\"role\":\"plan\",\"path\":\"src/superclaude/commands/pr-submit.md\",\"line_start\"\
  :58,\"line_end\":62}]}\n{\"id\":\"F4\",\"severity\":\"MAJOR\",\"blocking\":false,\"category\":\"other\",\"lens\":\"reflect-pre\"\
  ,\"claim\":\"Plan treats the release-testing design as living only on another branch and marks CR-10's design half OWNER-GATED,\
  \ but a tracked copy with D19.2 'waits for CI' is at docs/designs/sc-release-testing.md:540; hand-off text is checked only\
  \ against the other branch.\",\"refs\":[\"CR-10\"],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md\"\
  ,\"line_start\":307,\"line_end\":307},{\"role\":\"plan\",\"path\":\"docs/designs/sc-release-testing.md\",\"line_start\"\
  :540,\"line_end\":540},{\"role\":\"spec\",\"path\":\".dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/source.md\",\"\
  line_start\":202,\"line_end\":202}]}\n{\"id\":\"F5\",\"severity\":\"MAJOR\",\"blocking\":false,\"category\":\"missing-requirement\"\
  ,\"lens\":\"reflect-pre\",\"claim\":\"Task 5 rewrites only the P2 sentence; P2's read command still prints all check-runs\
  \ (incl. path-filtered workflows), which contradicts the new Tests-jobs equality, and the acceptance check compares only\
  \ sentence and PASS text.\",\"refs\":[\"CR-05\"],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md\"\
  ,\"line_start\":120,\"line_end\":126},{\"role\":\"plan\",\"path\":\"docs/developer-guide/branch-protection.md\",\"line_start\"\
  :136,\"line_end\":137}]}\n{\"id\":\"F6\",\"severity\":\"MAJOR\",\"blocking\":false,\"category\":\"contradiction\",\"lens\"\
  :\"reflect-pre\",\"claim\":\"Task 18 depends only on Task 17, which does not reach Tasks 1-7 or Task 14, yet its acceptance\
  \ needs every FIXED row to name a file and test in the diff and the CR-07 issue number from Task 14.\",\"refs\":[\"CR-07\"\
  ],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md\"\
  ,\"line_start\":329,\"line_end\":342}]}\n{\"id\":\"F7\",\"severity\":\"MINOR\",\"blocking\":false,\"category\":\"other\"\
  ,\"lens\":\"reflect-pre\",\"claim\":\"The no-gh/git-token test also covers loop-guard.md, auggie-fallback.md and fsm.py,\
  \ not only state-machine.md as Task 13 says; the state-machine rewrite must also keep the phrase 'adds no new state' that\
  \ a test pins.\",\"refs\":[\"CR-02\",\"CR-03\"],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md\"\
  ,\"line_start\":262,\"line_end\":263},{\"role\":\"plan\",\"path\":\"tests/pr_submit/test_static_grep.py\",\"line_start\"\
  :37,\"line_end\":51}]}\n```\n\nreviewer_model_self_report: claude-gw-tier1b[1m]\n\n## Verdict\nFAIL on two blocking gaps\
  \ (1 and 2). Each is a task that cannot meet its own acceptance check as written. Gaps 3 to 6 are real defects that nothing\
  \ named rests on. Gap 7 is a note. The first plan's four blocking defects (B1 to B4) and the medium defects M5 to M9 are\
  \ repaired in the tasks that carry them, with one exception: B4's before-run rule breaks for Task 5 (gap 1).\n\n## What\
  \ I checked (compact)\n- B1: the exact key-set pin in tests/pr_submit/test_run_log.py (:350-356, :441-443), and the docstring\
  \ at src/superclaude/pr_submit/run_log.py:214-217. RunLog.append only validates the event type and redacts (:115-138). I\
  \ searched for other key-set pins on rebuild_state and found none; test_merge_guard.py:476 pins fold_draft_guard, not rebuild_state.\n\
  - B2 and B3: Error Handling row E12 untouched; command pins sit in Task 10. The tests/pr_submit/test_static_grep.py pins\
  \ at :728, :900-927, :930-958 and :272-290 are compatible with the plan's edits.\n- M5: RunConfig and _effective_ordinal\
  \ (src/superclaude/pr_submit/fsm.py:975-1032) have only two reads of config.frozen_head. _run_fallback ends PROPOSED at\
  \ ordinal 1 (:1109-1113). DEFAULT_MONITOR is 3.\n- All 23 gh_read callers in scripts/staging_parity.py match the plan's\
  \ list. The _PATH pattern allows the jobs path. _check_names has one caller.\n- tests/identity/conftest.py fake_world order\
  \ and override rules; the installed_hooks messages at scripts/staging_parity.py:417-433; --hooks-dir and ~/.claude/hooks\
  \ at :9 and :688.\n- Task 7: L2_RE_BR (source hook :32, plugin copy :32) equals branch_roles.py:12.\n- The runbook headings\
  \ and the R3, :129 and P2 texts. The other tests that read the guide (tests/docs/test_branch_protection_rulesets.py, tests/org_rulesets/test_page.py)\
  \ hold no pin that collides with the planned edits.\n- Wave 6b: the three level mentions are SKILL.md:315, :338 and :328;\
  \ tests only slice on \"\\n- **Wave 6b\". There is no plugin mirror of the pr-submit skill or command.\n- test_worker_contract.py\
  \ write-verb registry against the SKILL.md lines that Tasks 9 and 13 edit.\n- `--no-remediation-offer` is declared at src/superclaude/commands/auggie-review.md:8,\
  \ :53, :54. The pr_conflicting skip rule is at refs/ci-poll.md:34 and src/superclaude/pr_submit/ci.py:79. The /sc:issue\
  \ --create flags are valid. progress.md has the \"Answered by the builder\" heading.\n- The card's R1 to R6 hold. R7 is\
  \ contested by gap 4.\n\n## Not checked\n- Live state of issues 1268 and 1379.\n- The identity design on origin/clayphi/release-identity-file\
  \ (not in this checkout), so Task 14 and 16's quoted old text.\n- The 50 rebuild_state callers.\n- Where the proof command\
  \ is meant to run from at level 1 and above (the head binding wants the local checkout equal to the proof head; the wording\
  \ is pre-existing).\n- Running any test or any `gh` call.\n\n```yaml\ncalibration:\n  per_finding:\n    F1: 0.80\n    F2:\
  \ 0.60\n    F3: 0.90\n    F4: 0.75\n    F5: 0.70\n    F6: 0.85\n    F7: 0.80\n```\n"
