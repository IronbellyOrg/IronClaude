argv: env PYTHONPATH=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove:/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests uv run python .dev/tasks/to-do/TASK-WF-part10C3Request-20261227-195541/artifacts/t4-doc-checks.py
exit code: 0
result: fail
complete: yes
summary: kind=command kept=402 of=1591 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Request-20261227-195541/t4-doc-checks-20261227T202712Z-0824f96d.log sha256=0824f96d1f112d0a469c33cf35b124e94431a1f489e35c20727c01d27ff6627f bytes=85339 lines=1591 redactions=0
@@ raw 1-20 sha256=6ca1a91fd87d125ae7f88e27b546e5e15b1f1a8998553bce5ae506308199de3a
planned calls: 45; worst case: 270
2026-01-01T00:00:00Z start A-s1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s1-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s1-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s1-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s1-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s1-r3-disprove-1-a1 slot=1
refused: the model program did not start (s1 B 3); repair it and run the same command again
planned calls: 45; worst case: 270
2026-01-01T00:00:00Z start B-s1-r3-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-s1-r3-disprove-1-a1 valid
2026-01-01T00:00:00Z start B-s1-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s1-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s1-r2-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-s1-r2-disprove-1-a1 valid
2026-01-01T00:00:00Z start B-s1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-s1-r1-disprove-1-a1 valid
@@ raw 88-92 sha256=d1ef43060fac2ff49966bcb5c34031b22245b0e9dd2ee08fd0bbbf61071e4fb0
2026-01-01T00:00:00Z end B-c1-r2-find-1-a1 valid
done: 30 repeats of 5 cases
holds: failed_start_is_repaired
planned calls: 45; worst case: 270
2026-01-01T00:00:00Z start A-s1-r1-review-1-a1 slot=1
@@ raw 184-198 sha256=0d67b1cc001c6bb754714007da74a4660f56d5e1a1392eaf29738c12edcbc433
2026-01-01T00:00:00Z end B-s1-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s1-r3-disprove-1-a1 slot=1
refused: the model program did not start (s1 B 3); repair it and run the same command again
holds: stops_at_the_failed_start
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: the following arguments are required: --study
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: the following arguments are required: --model
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: the following arguments are required: --effort
planned calls: 45; worst case: 270
2026-01-01T00:00:00Z start A-s1-r1-review-1-a1 slot=1
@@ raw 280-284 sha256=316517f6e2b14f5d8a08359b6bd70c7b84eb210ccf503f4396e95e128be160d3
2026-01-01T00:00:00Z start B-c1-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-c1-r2-find-1-a1 valid
refused: /tmp/tmp0zebd32b/repo/exp/private/study-1/settings.json: an earlier run of this study used another model or effort
done: 30 repeats of 5 cases
holds: settings_are_required_and_kept
@@ raw 550-557 sha256=84df11ab5a3f59e2dd33f88f880bb1e975f9807068a03dd15c5fb1d316fe881a
2026-01-01T00:00:00Z start A-s1-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s1-r3-review-1-a1 valid
refused: differs from the freeze: exp/wordlist.txt
refused: a check of this study failed, so it has ended
holds: checks_and_a_failed_one
refused: exp/wordlist.txt: differs from the freeze
planned calls: 45; worst case: 270
2026-01-01T00:00:00Z start A-s1-r1-review-1-a1 slot=1
@@ raw 562-567 sha256=19dfb1b9e02a6dbc83e2f49a286e5f05736645df6c3ac009341e186a99109238
2026-01-01T00:00:00Z end B-s1-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s1-r3-disprove-1-a1 slot=1
refused: exp/wordlist.txt: differs from the freeze
holds: refused_start
2026-01-01T00:00:00Z start A-s1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s1-r1-review-1-a1 valid
@@ raw 649-653 sha256=10910b63993e457b0c61b1a4abd29ea670f5e6b3b657ba21ab833930d7f25838
2026-01-01T00:00:00Z end B-c1-r2-find-1-a1 valid
holds: numbers_printed_first
refused: exp/markers/study-1.json: is missing or is not a marker
planned calls: 45; worst case: 270
2026-01-01T00:00:00Z start A-s1-r1-review-1-a1 slot=1
@@ raw 658-662 sha256=0dfd9662ded0851d25e190fe39dac784ec2701b567d0bbff2ad8129b18f2e154
2026-01-01T00:00:00Z end B-s1-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s1-r3-disprove-1-a1 slot=1
refused: the model program did not start (s1 B 3); repair it and run the same command again
planned calls: 45; worst case: 270
2026-01-01T00:00:00Z start A-s1-r1-review-1-a1 slot=1
@@ raw 664-674 sha256=50ead90abc61baacc9f046d1511ab9467b862537876cb3a793d3a60cf2978f4e
2026-01-01T00:00:00Z start A-s1-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s1-r3-review-1-a1 valid
refused: differs from the freeze: exp/wordlist.txt
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --unknown
planned calls: 45; worst case: 270
2026-01-01T00:00:00Z start A-s1-r1-review-1-a1 slot=1
error: RuntimeError: broken
holds: exit_codes
planned calls: 45; worst case: 270
@@ raw 845-849 sha256=4d9551b4d8f70f0a7e0aaf7e49bf896bc660aa86b00e01ea8b1701a96c2b6740
2026-01-01T00:00:00Z start B-c1-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-c1-r2-find-1-a1 valid
refused: results exist and /tmp/tmpevqubffp/repo/exp/private/study-1/runs is missing: run a study from the checkout that holds its calls
done: 30 repeats of 5 cases
planned calls: 45; worst case: 270
@@ raw 932-936 sha256=6b10bfc962809827c51b305307ad3dafe38d05ec06962aba1df7de9d5866bdfc
2026-01-01T00:00:00Z start B-c1-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-c1-r2-find-1-a1 valid
refused: results exist and /tmp/tmpietj6_vc/repo/exp/private/study-1/runs is missing: run a study from the checkout that holds its calls
done: 30 repeats of 5 cases
holds: one_checkout
@@ raw 1027-1298 sha256=daeeabb67fb14fd6efaff593e412784d8c900a1a2323c5810083bff9d814bc97
planned calls: 45; worst case: 270
2026-01-01T00:00:00Z start A-s1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z A-s1-r1-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s1-r1-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-s1-r1-review-1-a2 slot=1
2026-01-01T00:00:00Z A-s1-r1-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s1-r1-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-s1-r1-review-1-a3 slot=1
2026-01-01T00:00:00Z A-s1-r1-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s1-r1-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start A-s1-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z A-s1-r3-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s1-r3-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-s1-r3-review-1-a2 slot=1
2026-01-01T00:00:00Z A-s1-r3-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s1-r3-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-s1-r3-review-1-a3 slot=1
2026-01-01T00:00:00Z A-s1-r3-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s1-r3-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-s1-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z B-s1-r3-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s1-r3-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-s1-r3-find-1-a2 slot=1
2026-01-01T00:00:00Z B-s1-r3-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s1-r3-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-s1-r3-find-1-a3 slot=1
2026-01-01T00:00:00Z B-s1-r3-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s1-r3-find-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-s1-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z B-s1-r2-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s1-r2-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-s1-r2-find-1-a2 slot=1
2026-01-01T00:00:00Z B-s1-r2-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s1-r2-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-s1-r2-find-1-a3 slot=1
2026-01-01T00:00:00Z B-s1-r2-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s1-r2-find-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-s1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z B-s1-r1-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s1-r1-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-s1-r1-find-1-a2 slot=1
2026-01-01T00:00:00Z B-s1-r1-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s1-r1-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-s1-r1-find-1-a3 slot=1
2026-01-01T00:00:00Z B-s1-r1-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s1-r1-find-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start A-s1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z A-s1-r2-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s1-r2-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-s1-r2-review-1-a2 slot=1
2026-01-01T00:00:00Z A-s1-r2-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s1-r2-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-s1-r2-review-1-a3 slot=1
2026-01-01T00:00:00Z A-s1-r2-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s1-r2-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-s3-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z B-s3-r2-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s3-r2-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-s3-r2-find-1-a2 slot=1
2026-01-01T00:00:00Z B-s3-r2-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s3-r2-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-s3-r2-find-1-a3 slot=1
2026-01-01T00:00:00Z B-s3-r2-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s3-r2-find-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-s3-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z B-s3-r3-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s3-r3-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-s3-r3-find-1-a2 slot=1
2026-01-01T00:00:00Z B-s3-r3-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s3-r3-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-s3-r3-find-1-a3 slot=1
2026-01-01T00:00:00Z B-s3-r3-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s3-r3-find-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start A-s3-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z A-s3-r3-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s3-r3-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-s3-r3-review-1-a2 slot=1
2026-01-01T00:00:00Z A-s3-r3-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s3-r3-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-s3-r3-review-1-a3 slot=1
2026-01-01T00:00:00Z A-s3-r3-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s3-r3-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start A-s3-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z A-s3-r1-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s3-r1-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-s3-r1-review-1-a2 slot=1
2026-01-01T00:00:00Z A-s3-r1-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s3-r1-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-s3-r1-review-1-a3 slot=1
2026-01-01T00:00:00Z A-s3-r1-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s3-r1-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-s3-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z B-s3-r1-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s3-r1-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-s3-r1-find-1-a2 slot=1
2026-01-01T00:00:00Z B-s3-r1-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s3-r1-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-s3-r1-find-1-a3 slot=1
2026-01-01T00:00:00Z B-s3-r1-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s3-r1-find-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start A-s3-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z A-s3-r2-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s3-r2-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-s3-r2-review-1-a2 slot=1
2026-01-01T00:00:00Z A-s3-r2-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s3-r2-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-s3-r2-review-1-a3 slot=1
2026-01-01T00:00:00Z A-s3-r2-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s3-r2-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start A-s4-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z A-s4-r3-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s4-r3-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-s4-r3-review-1-a2 slot=1
2026-01-01T00:00:00Z A-s4-r3-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s4-r3-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-s4-r3-review-1-a3 slot=1
2026-01-01T00:00:00Z A-s4-r3-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s4-r3-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-s4-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z B-s4-r3-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s4-r3-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-s4-r3-find-1-a2 slot=1
2026-01-01T00:00:00Z B-s4-r3-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s4-r3-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-s4-r3-find-1-a3 slot=1
2026-01-01T00:00:00Z B-s4-r3-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s4-r3-find-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start A-s4-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z A-s4-r1-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s4-r1-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-s4-r1-review-1-a2 slot=1
2026-01-01T00:00:00Z A-s4-r1-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s4-r1-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-s4-r1-review-1-a3 slot=1
2026-01-01T00:00:00Z A-s4-r1-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s4-r1-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start A-s4-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z A-s4-r2-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s4-r2-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-s4-r2-review-1-a2 slot=1
2026-01-01T00:00:00Z A-s4-r2-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s4-r2-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-s4-r2-review-1-a3 slot=1
2026-01-01T00:00:00Z A-s4-r2-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s4-r2-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-s4-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z B-s4-r1-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s4-r1-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-s4-r1-find-1-a2 slot=1
2026-01-01T00:00:00Z B-s4-r1-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s4-r1-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-s4-r1-find-1-a3 slot=1
2026-01-01T00:00:00Z B-s4-r1-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s4-r1-find-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-s4-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z B-s4-r2-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s4-r2-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-s4-r2-find-1-a2 slot=1
2026-01-01T00:00:00Z B-s4-r2-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s4-r2-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-s4-r2-find-1-a3 slot=1
2026-01-01T00:00:00Z B-s4-r2-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s4-r2-find-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start A-s2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z A-s2-r1-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s2-r1-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-s2-r1-review-1-a2 slot=1
2026-01-01T00:00:00Z A-s2-r1-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s2-r1-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-s2-r1-review-1-a3 slot=1
2026-01-01T00:00:00Z A-s2-r1-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s2-r1-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-s2-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z B-s2-r2-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s2-r2-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-s2-r2-find-1-a2 slot=1
2026-01-01T00:00:00Z B-s2-r2-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s2-r2-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-s2-r2-find-1-a3 slot=1
2026-01-01T00:00:00Z B-s2-r2-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s2-r2-find-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start A-s2-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z A-s2-r2-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s2-r2-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-s2-r2-review-1-a2 slot=1
2026-01-01T00:00:00Z A-s2-r2-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s2-r2-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-s2-r2-review-1-a3 slot=1
2026-01-01T00:00:00Z A-s2-r2-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s2-r2-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-s2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z B-s2-r1-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s2-r1-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-s2-r1-find-1-a2 slot=1
2026-01-01T00:00:00Z B-s2-r1-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s2-r1-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-s2-r1-find-1-a3 slot=1
2026-01-01T00:00:00Z B-s2-r1-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s2-r1-find-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-s2-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z B-s2-r3-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s2-r3-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-s2-r3-find-1-a2 slot=1
2026-01-01T00:00:00Z B-s2-r3-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s2-r3-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-s2-r3-find-1-a3 slot=1
2026-01-01T00:00:00Z B-s2-r3-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-s2-r3-find-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start A-s2-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z A-s2-r3-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s2-r3-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-s2-r3-review-1-a2 slot=1
2026-01-01T00:00:00Z A-s2-r3-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s2-r3-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-s2-r3-review-1-a3 slot=1
2026-01-01T00:00:00Z A-s2-r3-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-s2-r3-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start A-c1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z A-c1-r1-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-c1-r1-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-c1-r1-review-1-a2 slot=1
2026-01-01T00:00:00Z A-c1-r1-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-c1-r1-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-c1-r1-review-1-a3 slot=1
2026-01-01T00:00:00Z A-c1-r1-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-c1-r1-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-c1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z B-c1-r1-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-c1-r1-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-c1-r1-find-1-a2 slot=1
2026-01-01T00:00:00Z B-c1-r1-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-c1-r1-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-c1-r1-find-1-a3 slot=1
2026-01-01T00:00:00Z B-c1-r1-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-c1-r1-find-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start A-c1-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z A-c1-r3-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-c1-r3-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-c1-r3-review-1-a2 slot=1
2026-01-01T00:00:00Z A-c1-r3-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-c1-r3-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-c1-r3-review-1-a3 slot=1
2026-01-01T00:00:00Z A-c1-r3-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-c1-r3-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start A-c1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z A-c1-r2-review-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end A-c1-r2-review-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start A-c1-r2-review-1-a2 slot=1
2026-01-01T00:00:00Z A-c1-r2-review-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end A-c1-r2-review-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start A-c1-r2-review-1-a3 slot=1
2026-01-01T00:00:00Z A-c1-r2-review-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end A-c1-r2-review-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-c1-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z B-c1-r3-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-c1-r3-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-c1-r3-find-1-a2 slot=1
2026-01-01T00:00:00Z B-c1-r3-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-c1-r3-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-c1-r3-find-1-a3 slot=1
2026-01-01T00:00:00Z B-c1-r3-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-c1-r3-find-1-a3 INVALID PROXY
2026-01-01T00:00:00Z start B-c1-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z B-c1-r2-find-1-a1: proxy did not start: OSError
2026-01-01T00:00:00Z end B-c1-r2-find-1-a1 INVALID PROXY
2026-01-01T00:00:00Z start B-c1-r2-find-1-a2 slot=1
2026-01-01T00:00:00Z B-c1-r2-find-1-a2: proxy did not start: OSError
2026-01-01T00:00:00Z end B-c1-r2-find-1-a2 INVALID PROXY
2026-01-01T00:00:00Z start B-c1-r2-find-1-a3 slot=1
2026-01-01T00:00:00Z B-c1-r2-find-1-a3: proxy did not start: OSError
2026-01-01T00:00:00Z end B-c1-r2-find-1-a3 INVALID PROXY
done: 30 repeats of 5 cases
@@ raw 1552-1591 sha256=dbf8ee767f21e66c9d08701568ca7267a7cd3d8034d289278a63bcbbe3a7c3d6
2026-01-01T00:00:00Z end B-s4-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s4-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-s4-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start B-s4-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s4-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s4-r2-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-s4-r2-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-s2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s2-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s2-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s2-r2-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-s2-r2-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-s2-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s2-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-s2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start B-s2-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s2-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s2-r3-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-s2-r3-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-s2-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s2-r3-review-1-a1 valid
2026-01-01T00:00:00Z start A-c1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-c1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-c1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-c1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start A-c1-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-c1-r3-review-1-a1 valid
2026-01-01T00:00:00Z start A-c1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-c1-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-c1-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-c1-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-c1-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-c1-r2-find-1-a1 valid
done: 30 repeats of 5 cases
holds: arms_file_is_not_read
every statement holds
