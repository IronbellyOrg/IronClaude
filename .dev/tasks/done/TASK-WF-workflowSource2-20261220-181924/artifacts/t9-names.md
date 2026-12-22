# T9: names the checks read and the block that makes each

| Name | Made by (setup block of G06 Step 5) | Read by (check block) |
|---|---|---|
| `$S` | `S=$(mktemp -d /tmp/rt-g06s5.XXXXXXXX)`, saved in the env file by `setup` | `"$S/scratch"` (head and monitor folder) |
| `$G06_AUDIT` | `export G06_AUDIT="$S/audit.log"`; the `gh` stand-in appends every call to it | `pr create` count, first `pr create` line |
| `$G06_WRITES` | `export G06_WRITES="$S/writes.log"`; the `gh` stand-in appends every refused write | `refused writes` count |
| `$G06_GITLOG` | `export G06_GITLOG="$S/git-audit.log"`; the `git` stand-in appends every call | `git writes` count |
| `$G06_HEAD` | `export G06_HEAD=$(git -C "$S/scratch" rev-parse HEAD)` after the `g06 head` commit | `head unchanged`, and the `pr view` answer |
| `$REAL_GH` | `REAL_GH=$(command -v gh); export REAL_GH` | the `gh` stand-in, which hands only `pr checks ... --help` to it |

Dry run on 20 Dec (setup and check blocks run in one local shell with a made-up `pr create` and one refused `issue close` and `git push`): `pr create calls: 1`, the three `has ...: yes` lines, `draft flag: no`, `monitor folder exit=1`, `head unchanged exit=0`, and the refused write and git write counted as 1 each.
