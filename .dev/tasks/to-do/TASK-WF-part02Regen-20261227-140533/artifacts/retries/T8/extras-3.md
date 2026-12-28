argv: uv run --with pytest-xdist pytest tests/unit tests/cli tests/swarm tests/evidence tests/sweep tests/release_prep tests/pr_submit tests/estimate tests/review tests/test_precommit_evidence_exclusions.py tests/skills/test_issue_estimate_filter.py -q -p no:cacheprovider -n 16 --deselect tests/cli/test_verify_sync_hooks.py --ignore=tests/cli/test_verify_sync_hooks.py
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=289 truncated=no
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/extras-3-20261228T115129Z-f2ee692d.log sha256=f2ee692d87217cbd338afdd09b31a19ada14055bd045a6f0c51de978a7096c7a bytes=23626 lines=289 redactions=0
@@ raw 289-289 sha256=6036ba56bc6d6bbf4b2535aeab2c1bfe8441be44629848d3ab030919764852eb
18556 passed, 31 skipped, 7 xfailed, 22 warnings in 230.64s (0:03:50)
