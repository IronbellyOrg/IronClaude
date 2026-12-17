# Where the project names sit on GitHub (read 2026-11-26, from live issue text)

Issue 354 (https://github.com/IronbellyOrg/IronClaude/issues/354, open), opened by ironbelly on 2026-11-03: "v5.0.0 impact runbook". The body has none of the names. The names are in 4 comments:
- swill-ib, 2026-11-17: comments 6955365431 and 6956051592 (the codegraph first-index measurements) and 7105434345 (2026-11-23).
- clayphi, 2026-11-18: comment 6986633015 (the owner's decisions on the results).

Issue 648 (https://github.com/IronbellyOrg/IronClaude/issues/648, closed), opened by clayphi on 2026-11-18: "Measure codegraph first-index memory when several builds run at the same time on one workspace". The body names LDToolkit and cons-truckwa in a table and in the test plan. Comments naming them: clayphi 6989023073 (2026-11-18), swill-ib 7105420783 (2026-11-23; this one also holds the organization link and the commit id).

Context: the team measured the memory and time of the first codegraph index build on real projects. LDToolkit ("Level Design Toolkit", in the organization CM-Labs-Simulations) failed the memory limit (1,472,456 KiB against 1,048,576 KiB), so it was used as the heavy test repository. cons-truckwa and EndlessRunnerSampleGame passed and were the light ones. Measured with codegraph 1.6.2 on 2026-11-17, then again at 1, 3, 5 and 10 simultaneous builds on 2026-11-23.

Still in PR 861's final head: EndlessRunnerSampleGame (3 files). Not checked whether it is a client project or a public sample.
