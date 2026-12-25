# Deviation patterns: issue-1368

- 2026-12-25 (pre-issueSummary-20261225025843, UC-1, FAIL 7 blocking / 5 medium / 3 notes):
  - Pattern: a plan written before a late coordinator direction gated the very work the direction said to build. When a direction arrives after the plan is drafted, regenerate before review.
  - Pattern: `Covers:` lines on tasks that only build a command nothing calls overclaim delivery; say "partial, caller is separate work" in the plan.
  - Pattern: a "never runs X" acceptance check phrased as a word search collides with required names (`not-a-checkout`); use a closed list of allowed git commands checked by a test.
  - Git facts to design for: a fast-forward overwrites ignored files unless told not to; `git status` can write index metadata unless optional locks are off (`src/superclaude/cli/sweep/probes.py` shows the house pattern); `merge.autoStash` can move local changes aside.
  - Repo fact: the run-ledger job holds `run-ledger.lock` only for its final write (`src/superclaude/cli/sweep/ledger.py`), so holding that lock does not keep the job out.
  - Process note: the Round 2.5 invariant probe again found the most consequential design risks (4 HIGH) that neither reviewer raised. Keep it at standard depth.
  - Reflect mechanics: an issue summary with 3 labelled acceptance criteria gives parsed-sparse and forces tier 2.

- 2026-12-25 (pre-regenerateSource-20261225033401, UC-1, FAIL 6 blocking / 6 medium / 1 note):
  - Pattern: a lock only excludes a job when both sides use the same key. The engine tick lock is keyed on the folder the job scans (`--root`), not on the checkout whose code runs; a test that takes the same wrong key as the code proves nothing.
  - Pattern: a closed list of allowed git commands and a call that starts with `-c` contradict each other; use command options (`--no-autostash`) instead of `-c` settings.
  - Pattern: "still starts" checks must use the interpreter of the updated checkout and load the lazily imported modules (`superclaude.cli.engine.registry.modules()`).
  - Pattern: a time limit on a changing git call needs its own named result; exit with no output hides a half-done update.
  - Pattern: an acceptance check that counts a word in a test file, or a "nothing calls it" search that skips folders, can pass without proving anything; name the test and the places.
  - Repo fact: the scheduled `sweep ledger --add` call holds the run-ledger lock for its whole read and write (`src/superclaude/cli/sweep/ledger.py`); only the rebuild locks just the final write.
  - Process note: debaters can converge on a wrong fact; check disputed facts against the live system before accepting the agreement.
