1681d4c44719a33dfbe3b808625204ea606c4bbe

## Family exact-text-drift

defect form: a line of SKILL.md that the design gives as exact text reads with reworded or dropped words (reflect_status replaced by "advisory review status", the project-copy clause reordered, "could not be read" changed to "could not be understood").

command:

    grep -nE 'reflect_status|advisory review status|advisory review was|could not be understood|could not be read|when the installed one is missing' src/superclaude/skills/sc-skill-creator-protocol/SKILL.md

before (real output, lines 144, 159, 202, 241, 244 are the three places plus the coupled sites):

    144:| 4 | newest `<run>/workflow*/return-contract.yaml` and the package contract it names | outer `worker_status: succeeded`; the id from `report_path` resolves to one package containing its plan; package `status: success`; no `review_verdict: FAIL`; `reflect_status: success` | the same, except `reflect_status` is `partial`, `failed` or `skipped`: `W-SKC-REVIEW-SKIPPED` | outer `worker_status` other than `succeeded` (a `partial` cannot occur with `--handoff none`, and is FAILED if seen), package `status` `partial` or `failed`, `review_verdict: FAIL` (the binding review), a STOP code, missing or ambiguous saved package, missing plan | retry a genuinely failed planning call in the next free folder, keeping the earlier package. On unresolved saved identity stop without replanning; an archived success proceeds to the ledger |
    159:| the plan gate of the workflow skill | 6 | run by `scripts/creator.sh gate --run <run>` as `uv run --no-project ~/.claude/skills/sc-workflow-protocol/scripts/remediate.py gate --root . --base origin/<development-branch>` (the project copy `.claude/skills/sc-workflow-protocol/scripts/remediate.py` when the installed one is missing) | exit 1 or JSON `status: refused`: stop `E-SKC-PLAN-GATE` before the push, naming each refused package id and its code |
    202:  review: <the package contract's advisory review status>
    241:| `E-SKC-PR-LOOKUP` | Wave 7, `pr-lookup`, before any create or attach: the read-only pull request lookup failed or could not be understood, found more than one pull request for the branch, found one whose head, base, repository or fork flag differ from this run's, or found one that is closed or merged | Stop; no pull request is created or attached; name the pull requests found, or the read error; say what the person checks before the rerun |
    244:| `W-SKC-REVIEW-SKIPPED` | Wave 4: workflow's advisory review was `partial`, `failed` or `skipped` | Warning with the review report path; continue only with required coverage (table "From need to working result" under `## Waves`) |

coupled sites: line 144 (wave 4 row of the Resume table, already carries reflect_status, must stay); line 157 (Nesting workflow row, keeps its reworded advisory-review wording); the check_codes, check_waves and test_no_typed_names checks that read these lines.

after (real output):

after: 144:| 4 | newest `<run>/workflow*/return-contract.yaml` and the package contract it names | outer `worker_status: succeeded`; the id from `report_path` resolves to one package containing its plan; package `status: success`; no `review_verdict: FAIL`; `reflect_status: success` | the same, except `reflect_status` is `partial`, `failed` or `skipped`: `W-SKC-REVIEW-SKIPPED` | outer `worker_status` other than `succeeded` (a `partial` cannot occur with `--handoff none`, and is FAILED if seen), package `status` `partial` or `failed`, `review_verdict: FAIL` (the binding review), a STOP code, missing or ambiguous saved package, missing plan | retry a genuinely failed planning call in the next free folder, keeping the earlier package. On unresolved saved identity stop without replanning; an archived success proceeds to the ledger |
after: 159:| the plan gate of the workflow skill | 6 | run by `scripts/creator.sh gate --run <run>` as `uv run --no-project ~/.claude/skills/sc-workflow-protocol/scripts/remediate.py gate --root . --base origin/<development-branch>` (the project `.claude/skills/sc-workflow-protocol/scripts/remediate.py` copy when the installed one is missing) | exit 1 or JSON `status: refused`: stop `E-SKC-PLAN-GATE` before the push, naming each refused package id and its code |
after: 202:  review: <the package contract's reflect_status>
after: 241:| `E-SKC-PR-LOOKUP` | Wave 7, `pr-lookup`, before any create or attach: the read-only pull request lookup failed or could not be read, found more than one pull request for the branch, found one whose head, base, repository or fork flag differ from this run's, or found one that is closed or merged | Stop; no pull request is created or attached; name the pull requests found, or the read error; say what the person checks before the rerun |
after: 244:| `W-SKC-REVIEW-SKIPPED` | Wave 4: workflow's advisory review (`reflect_status`) was `partial`, `failed` or `skipped` | Warning with the review report path; continue only with required coverage (table "From need to working result" under `## Waves`) |
