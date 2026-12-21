# HC1 Runtime-Entrypoint Card (status FAIL)

| Field | Value |
|---|---|
| producer | The agent session following `SKILL.md` Wave 6 (and the CI push, the crash re-drive and the sync push) at monitor level 3 |
| transformers | `gh pr view` JSON fields; the `ls-remote` output text; the proposed pure helper `pr_open_ok`; the `terminal_halted` run-log append |
| consumer_or_evaluator | The push command at the origin remote (`SKILL.md:338`; `refs/conflict-mechanical.md:197`) |
| boundary_crossed | CLI/subprocess (`gh`, `git`) to GitHub and to the origin repository |
| replay_command | NOT RUN. No fix exists to replay, and this worker takes no outward action (no live pull request, no push). |
| production_boundary_reach_proof | NONE. The replays that were run stop short of the boundary: `repro/test_repro_unchecked_state.py` runs the scenario driver, which is a model of the prose (`tests/pr_submit/test_merge_guard_scenarios.py:290-298`); `repro/test_repro_ls_remote_tail.py` runs real `ls-remote` against a local bare repository but not through the protocol. |
| forbidden_interpretation | (1) A merged or closed pull request treated as pushable because its head fields are still returned (behaviour row 1). (2) An exit status of 0 from `ls-remote --exit-code` treated as proof that the exact branch exists (measured false, behaviour row 4). |
| negative_witness_command / result | Accepted-substitute class "captured pre-fix replay": (1) `uv run pytest .../repro/test_repro_unchecked_state.py -q -p no:cacheprovider -o pythonpath=.` gave `3 passed`: with the guard off, the driver returns True for a MERGED pull request and appends no halt (model only). (2) `.../repro/test_repro_ls_remote_tail.py` gave `1 passed`: the exit-code form returns 0 with only a decoy ref present (`repro/ls-remote-measure.txt`, real git 2.47.3, local bare repository). |
| positive_witness_command / result | NONE. No fix is applied. |
| accepted_substitute_rationale | The pre-fix replay (1) is a model of the prose, so it is a weak substitute; the replay (2) is a real tool run but does not cross the protocol. Both are recorded as the best available negative evidence, not as satisfying HC1. |

**Status: FAIL.** FR-3: the proof stops at a model and at a tool run; the defect can appear only at the subprocess and gate boundary. FR-4: no positive witness and no negative witness at the production entrypoint.
