d79cc5bbbd7c1bf29ee659755c8193497f1a29d4
family pr-monitor-reachability
defect form: the survey states the number of monitor files as a fact about /home/coder, but the find that produced it is limited to 8 levels (-maxdepth 8), so the statement is false as worded
search: grep -n -E 'such files exist|46 files|not public|are not public|counts only' .dev/estimation/evidence/source-survey.md
before:
3:Snapshot the coverage counts were taken from: `4af79006e845` (55 records for `IronbellyOrg/IronClaude`, 7 for non-public repositories; non-public figures are counts only).
20:| Pull-request monitor run logs | yes (46 files) | folder stamps 20261023 to 20261130 on 29 of the 46 files; event timestamps 2026-11-24T18:21:52.834089+00:00 to 2026-11-30T07:52:11.983877+00:00 in
103:- **Reachable:** yes. `src/superclaude/pr_submit/run_log.py` writes `monitor-run-<PR>.jsonl` (line 88) into the default folder `<base>/.dev/pr-monitor/pr-<N>-<YYYYMMDDHHMMSS>/` (`default_output_di
104:- **History depth:** 29 of the 46 files sit in a folder whose name has a stamp in the form `pr-<N>-<8 digits>...`; those stamps run from 20261023 to 20261130. The first and last event time (read f
164:- **Pull-request monitor logs in `orca-port-evidence` folders (5 files) and under `.local/state` (1 file).** The 5 `orca-port-evidence` files name 5 distinct pull request numbers in 2 repositories
coupled sites: the table row 'Pull-request monitor run logs' (46 files), the Reachable bullet of the monitor section, and the UNVERIFIED entry 'Pull-request monitor logs on other machines'
family orca-port-visibility
defect form: the survey gives 'not public' as the reason for counts-only figures of the orca-port-evidence files, but the survey never read the visibility of the two repositories and one of them is public
search: grep -n -E 'such files exist|46 files|not public|are not public|counts only' .dev/estimation/evidence/source-survey.md
before:
3:Snapshot the coverage counts were taken from: `4af79006e845` (55 records for `IronbellyOrg/IronClaude`, 7 for non-public repositories; non-public figures are counts only).
20:| Pull-request monitor run logs | yes (46 files) | folder stamps 20261023 to 20261130 on 29 of the 46 files; event timestamps 2026-11-24T18:21:52.834089+00:00 to 2026-11-30T07:52:11.983877+00:00 in
103:- **Reachable:** yes. `src/superclaude/pr_submit/run_log.py` writes `monitor-run-<PR>.jsonl` (line 88) into the default folder `<base>/.dev/pr-monitor/pr-<N>-<YYYYMMDDHHMMSS>/` (`default_output_di
104:- **History depth:** 29 of the 46 files sit in a folder whose name has a stamp in the form `pr-<N>-<8 digits>...`; those stamps run from 20261023 to 20261130. The first and last event time (read f
164:- **Pull-request monitor logs in `orca-port-evidence` folders (5 files) and under `.local/state` (1 file).** The 5 `orca-port-evidence` files name 5 distinct pull request numbers in 2 repositories
coupled sites: the Reachable bullet counts, the orca-port-evidence UNVERIFIED entry, and the <non-public repository> sentence in the monitor coverage bullet that also says 'not a public repository'
