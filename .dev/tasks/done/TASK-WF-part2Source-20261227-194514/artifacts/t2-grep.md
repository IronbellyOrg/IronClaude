argv: git grep -n -E 'load_fixture\("(review-clean|review-with-findings|review-non-augment|review-interleaved|rereview-then-decline)\.json"\)' -- tests
exit code: 0
result: pass
complete: yes
summary: kind=command kept=6 of=6 truncated=no
raw: .dev/evidence/TASK-WF-part2Source-20261227-194514/t2-grep-20261227T200211Z-842d3795.log sha256=842d3795ee9f563223b1a9fb9dce95da16c67e7b633e36bb834595be29ebc7b5 bytes=680 lines=6 redactions=0
@@ raw 1-6 sha256=842d3795ee9f563223b1a9fb9dce95da16c67e7b633e36bb834595be29ebc7b5
tests/pr_submit/test_auggie_fallback.py:75:    fx = load_fixture("rereview-then-decline.json")
tests/pr_submit/test_detection_contract.py:44:    payload = {**load_fixture("review-clean.json"), "reviews": [], "comments": []}
tests/pr_submit/test_detection_contract.py:51:    assert classify(load_fixture("review-clean.json"), contract) == "clean"
tests/pr_submit/test_detection_contract.py:56:    payload = load_fixture("review-with-findings.json")
tests/pr_submit/test_detection_contract.py:273:    assert classify(load_fixture("review-non-augment.json"), contract) == "polling"
tests/pr_submit/test_detection_contract.py:295:    payload = load_fixture("review-interleaved.json")
