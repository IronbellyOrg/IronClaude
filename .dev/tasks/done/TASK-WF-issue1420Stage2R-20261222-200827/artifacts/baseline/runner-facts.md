# Runner facts of the unchanged "Test on Python 3.10" job

Source: the artifact `ci-record-big` of hosted run 51151346015 (workflow "Tests", branch `integration`, event push, conclusion success), link https://github.com/IronbellyOrg/IronClaude/actions/runs/51151346015. The artifact was downloaded for this session by the coordinator (this session's guard does not run `gh run download`) into `/tmp/impl/wf3/records/51151346015` (outside the repository) and is read as data only. Its fields below are copied from `record.json` in that folder.

Why this run: the six kept baseline runs have job times 1,160, 1,305, 880, 1,274, 943 and 1,072 s; the median is 1,116 s, the mean of the two middle samples 1,072 s (run 51151346015) and 1,160 s (run 51099058235). The lower middle run, 51151346015, is used; the choice is a convention, not a measurement.

| Fact | Value |
|---|---|
| Commit of the record | 7959bdb7adda115c5ca85c070387ddb54ad5e8ff |
| Run id and attempt | 51151346015, attempt 1 |
| Job and lane in the record | job `test`, lane `big`, shard null |
| Workers (pytest-xdist `-n`) | 4 |
| Python | 3.10.22 |
| pytest | 9.2.0 |
| pytest-xdist | 3.9.0 |
| Collected tests | 46,868 (0 deselected) |
| Ignored file | `tests/cli/test_verify_sync_hooks.py` (serial-only) |
| Skipped file in the record | `tests/vcs/test_precommit_spike.py` |
| Session time in the record | 956.721 s |
| Collection to first result | 73.628 s |
| Fingerprints (lanes / ledger / timings) | bf2469ac... / faa1ffee... / 0cd837bc... |

pytest 8.2 or later: yes. The recorded pytest is 9.2.0, and 8.2 is the first version that reads an argument file (`@file`), so the argument-file form planned for the shard jobs is available on this runner. This is the hosted runner's version only; the shard jobs install the same way (checked again in Task 13).

Runner image line (read from the log of job 157972379622, "Test on Python 3.10" of this run, step "Set up job", 2026-12-22T19:38:26Z): `Image: ubuntu-26.04`, `Version: 20261214.36.1`, runner image provisioner `Version: 20261207.648`, release https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261214.36. The log was read with `gh run view --job 157972379622 --log` and kept outside the repository.

Caveats: the worker count is the one of the unchanged single job. A shard job is assumed to use the same count; that is unverified until a hosted shard run exists (Task 13).
