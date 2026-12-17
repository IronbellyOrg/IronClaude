# Tier 1 observation (2026-12-02T06:25Z)

Bypasses recorded: Wave 1.5 documentation grounding skipped (`--no-doc-discovery` equivalent: the one relevant document, the runbook, was read directly and quoted below). Wave 1.6 diagnosability audit skipped (`--no-diagnosability-audit` equivalent: there is no failing component to instrument; the finding is about wording). Both bypasses are logged here and in the report header.

## Observation 1: where the example appears (Grep, whole record)

Command: `grep -nE 'ps -o|ps -ef|ps aux|args=|/proc/|argv|--settings' docs/designs/issue-watcher-live-test.md`

- `docs/designs/issue-watcher-live-test.md:9` holds "(for example `ps -o args= -p <pid>`)" inside the `bypass (at launch)` verdict bullet. `ps -o args= -p <pid>` with no pipe prints the whole argv of that process.
- `docs/designs/issue-watcher-live-test.md:29` holds `$(ps -o args= -p $pid | tr ' ' '\n' | grep -cx -- '--dangerously-skip-permissions')`: the `ps` output is consumed inside the `$( )` by `tr` and `grep -c`, so only a count is printed.
- `docs/designs/issue-watcher-live-test.md:42` quotes the worker argv with the settings value elided as `--settings {...}`.
- No other line holds `ps -ef`, `ps aux`, `/proc/<pid>/cmdline`, `pgrep -a` or `pgrep -fa` (second Grep, no hits).

## Observation 2: provenance of line 9

Command: `cmp <(sed -n 9p docs/designs/issue-watcher-live-test.md) <(sed -n 700p docs/designs/issue-watcher-setup.md)` printed no difference. Line 9 of the record is byte-identical (284 bytes) to line 700 of the runbook, section 14.1.2.

## Observation 3: the record's own method statement

`docs/designs/issue-watcher-live-test.md:26` says "The process read is this filtered loop. It prints one line per process ... and never the argv". Line 32 says the `ps` output "is consumed inside the command and never reaches the terminal".

## Observation 4: what the bare command prints (runtime reproducer on a throwaway process, 2026-12-02T06:26:01Z)

Command: perl -e "sleep 3" demo-arg-one demo-arg-two=demo-value & ps -o args= -p $!
Output:
perl -e sleep 3 demo-arg-one demo-arg-two=demo-value

Command: the same ps inside the record's filtered form, counting a token that is not there:
0
