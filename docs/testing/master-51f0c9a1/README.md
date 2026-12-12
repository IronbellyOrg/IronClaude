# IronClaude master-51f0c9a1 post-release record (untagged)

This folder is the output of `/sc:post-release master-51f0c9a1`. There is no tag: the run is anchored to IronClaude `master` commit `51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998` (master after release pull requests 1229 and 1248). The version metadata in the code says 6.1.0, but the commit is 1005 commits after tag `v6.1.0`. The run is **additive**: the baseline is `v6.0.0` (`docs/testing/v6.0.0/`), the last version with a post-release run.

| File or folder | What it is |
|---|---|
| `post-release-report.md` | What was scanned, updated and created; the install run; the independent reviews; the honest gap list |
| `post-release-manifest.json` | Machine-readable record the next run diffs against (evolved from the 6.0.0 manifest) |
| `audit.log` | The `SC:POST-RELEASE:RUN` and `RESULT` headers of this run |
| `c-e2e-run.sh` | The end-to-end install script: new user, upgrade from a genuine 6.1.0, upgrade from a genuine 5.0.0, `./update.sh` from a clone, all in throwaway homes |
| `c-e2e-transcript.txt` | Output of the saved full run (run 3; paths normalised, no secrets). Every install step ended as designed (the install result is green). Its last check, "the real home did not change", tripped on Clay's own edit of `~/.claude/skills/ccsession-tag/MODEL-TIERS.md`, so the file's last line reads `RESULT: RED`; the transcript is unedited evidence (gap row 29 of the report) |
| `user/` | 13 human-run test guides for user-facing capabilities (D01 to D13). They supersede the v5.0.0 guides of the same subjects; four v5.0.0 guides describe removed features |
| `sysop/` | 12 human-run test guides for operator-only capabilities (E01 to E12) |

Steps a guide marks `UNVERIFIED (not run: needs <x>)` need a Claude Code session, GitHub, Orca, a Coder workspace, org admin rights or a paid model; nobody has run them yet.

To repeat the install run, from the repository root with commit `51f0c9a1` and the tags `v6.1.0` and `v5.0.0` present and a virtualenv at `.venv`:

```bash
bash docs/testing/master-51f0c9a1/c-e2e-run.sh > /tmp/c-e2e-transcript.txt 2>&1
```

Do not edit files in your real `~/.claude` while it runs: the script never writes there, but its last check reports any change it sees, from anyone or anything, and ends `RESULT: RED` if it sees one (report gap row 29: that is what happened in the saved run). It deletes nothing outside the throwaway homes and prints the throwaway root (`ROOT=/tmp/ic61-e2e.<random>`) for you to remove by hand.
