argv: uv run python .dev/eval-workspaces/exp-autonomy-suite/probe_grader.py report
exit code: 0
result: pass
complete: yes
summary: kind=command kept=29 of=29 truncated=no
raw: .dev/evidence/TASK-WF-canaryProbeOfCan-20261226-234156/t2-report-20261226T235901Z-f56693f9.log sha256=f56693f979c063fcaa71760d0006d695db6626ae3c5a98e878f8947747e67670 bytes=3105 lines=29 redactions=0
@@ raw 1-29 sha256=f56693f979c063fcaa71760d0006d695db6626ae3c5a98e878f8947747e67670
| candidate | reply | outcome | reason | claims answered wrong | words per reason | served model | cost USD |
|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | 1 | accepted |  | none | C1 21, C2 20, C3 15, C4 12, C5 14, C6 19, C7 16, C8 17 | claude-haiku-5-5 | 0.0016 |
| claude-sonnet-5-6 | 1 | accepted |  | none | C1 15, C2 15, C3 12, C4 9, C5 7, C6 19, C7 13, C8 10 | claude-sonnet-5-6 | 0.0305 |
| gpt-6-luna | 1 | accepted |  | none | C1 17, C2 18, C3 16, C4 13, C5 10, C6 20, C7 17, C8 16 | gpt-6-luna | 0.0259 |
| muse-ember-1.1 | 1 | accepted |  | none | C1 16, C2 19, C3 21, C4 23, C5 20, C6 17, C7 19, C8 21 | muse-ember-1.1 | 0.0633 |
| claude-haiku-5-5 | 2 | accepted |  | none | C1 22, C2 20, C3 19, C4 18, C5 17, C6 23, C7 18, C8 18 | claude-haiku-5-5 | 0.0018 |
| claude-haiku-5-5 | 3 | accepted |  | none | C1 24, C2 19, C3 18, C4 18, C5 12, C6 20, C7 18, C8 20 | claude-haiku-5-5 | 0.0017 |
| claude-haiku-5-5 | 4 | accepted |  | none | C1 24, C2 20, C3 19, C4 18, C5 15, C6 22, C7 20, C8 22 | claude-haiku-5-5 | 0.0012 |
| claude-haiku-5-5 | 5 | accepted |  | none | C1 26, C2 21, C3 18, C4 18, C5 12, C6 23, C7 23, C8 18 | claude-haiku-5-5 | 0.0012 |
| claude-sonnet-5-6 | 2 | accepted |  | none | C1 16, C2 15, C3 13, C4 10, C5 10, C6 17, C7 16, C8 11 | claude-sonnet-5-6 | 0.0269 |
| claude-sonnet-5-6 | 3 | accepted |  | none | C1 23, C2 15, C3 9, C4 10, C5 7, C6 20, C7 13, C8 11 | claude-sonnet-5-6 | 0.0240 |
| claude-sonnet-5-6 | 4 | accepted |  | none | C1 18, C2 18, C3 16, C4 13, C5 12, C6 20, C7 14, C8 14 | claude-sonnet-5-6 | 0.0178 |
| claude-sonnet-5-6 | 5 | accepted |  | none | C1 17, C2 14, C3 14, C4 13, C5 9, C6 19, C7 13, C8 13 | claude-sonnet-5-6 | 0.0178 |
| gpt-6-luna | 2 | accepted |  | none | C1 12, C2 12, C3 13, C4 13, C5 10, C6 17, C7 11, C8 11 | gpt-6-luna | 0.0243 |
| gpt-6-luna | 3 | accepted |  | none | C1 20, C2 18, C3 14, C4 20, C5 14, C6 20, C7 14, C8 18 | gpt-6-luna | 0.0270 |
| gpt-6-luna | 4 | accepted |  | none | C1 14, C2 15, C3 15, C4 12, C5 14, C6 18, C7 16, C8 13 | gpt-6-luna | 0.0267 |
| gpt-6-luna | 5 | accepted |  | none | C1 18, C2 16, C3 15, C4 18, C5 13, C6 20, C7 17, C8 16 | gpt-6-luna | 0.0263 |
| muse-ember-1.1 | 2 | accepted |  | none | C1 16, C2 15, C3 17, C4 17, C5 15, C6 19, C7 17, C8 18 | muse-ember-1.1 | 0.0315 |
| muse-ember-1.1 | 3 | accepted |  | none | C1 16, C2 13, C3 17, C4 15, C5 16, C6 15, C7 14, C8 16 | muse-ember-1.1 | 0.0463 |
| muse-ember-1.1 | 4 | accepted |  | none | C1 13, C2 15, C3 14, C4 13, C5 13, C6 17, C7 13, C8 13 | muse-ember-1.1 | 0.0444 |
| muse-ember-1.1 | 5 | accepted |  | none | C1 19, C2 17, C3 17, C4 15, C5 15, C6 20, C7 17, C8 16 | muse-ember-1.1 | 0.0356 |

| candidate | accepted | served model ids seen | summed cost USD |
|---|---|---|---|
| claude-haiku-5-5 | 5 of 5 | claude-haiku-5-5 | 0.0076 (5 of 5 calls reported one) |
| claude-sonnet-5-6 | 5 of 5 | claude-sonnet-5-6 | 0.1171 (5 of 5 calls reported one) |
| gpt-6-luna | 5 of 5 | gpt-6-luna | 0.1302 (5 of 5 calls reported one) |
| muse-ember-1.1 | 5 of 5 | muse-ember-1.1 | 0.2211 (5 of 5 calls reported one) |
