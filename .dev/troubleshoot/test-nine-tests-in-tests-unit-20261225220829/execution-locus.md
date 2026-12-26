# Execution locus (re-derived this run)

PRINT-SITE: pytest output of the full local run, /tmp/ic1671/impl/make-test-clean.log lines 2077-2087 (10 failed, 53749 passed in 1:16:43)
RUN-SITE: tests/unit/test_ccsession_tag.py:1105 and tests/unit/test_ccsession_tiers.py:1634, :2985, :3010 (calls into src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:227 `model_data.load()`) @ one local pytest process on the work machine
SAME-ENV: yes
OBSERVE-VIA: same-shell

Arm "full run" (fails): one pytest process, every test file. Arm "two files alone" (passes): same machine, same process model.
CONTROL-PROOF (two files alone): yes: tests/unit/test_ccsession_tag.py:1105
re-run permitted: yes (the brief asks for a shortest reproducing selection)
