0c6383c63b00402895bc0b2ade585a67c858a1d9
A1 r1-1 F1.1 note tests/skills/test_release_testing_build_template.py ac=T5.AC4 n,n,n,n only the run view --json hang has a test; a hung dispatch and a hung list read are not tested (the code already bounds both through gh_call)
A1 r1-1 F1.2 note tests/skills/test_release_testing_build_template.py ac=scope n,n,n,n the baseline fixture has 21 runs, not 25, and tests the same property
A1 r1-1 F1.3 note tests/skills/test_release_testing_build_template.py ac=scope n,n,n,n the timeout test asserts no version= but not the absence of done (the script cannot print done there)
A1 r1-1 F1.4 note src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh ac=scope n,n,n,n the dispatch output merges stderr, so a stderr line shaped like a run url of the repo would count as the run; the risk is very small and the refusal text needs stderr
A1 r1-1 F1.5 note .claude/skills/sc-release-testing-protocol ac=scope n,n,n,n the development copy is not synced yet; make sync-dev and make verify-sync run in the last task, and the copy is never staged
