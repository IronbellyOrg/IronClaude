# T8: names the check reads and the block that makes each

| Name | Made by (setup block of G01 Step 13) | Read by (check block) |
|---|---|---|
| `$S` | `S=$(mktemp -d /tmp/rt-g01s13.XXXXXXXX)`, saved in the env file by `setup` | `"$S/templates.cksum"` |
| `$G01_AUDIT` | `export G01_AUDIT="$S/audit.log"`; the `gh` stand-in appends every call to it | `grep -c '^issue create '`, `grep -m1`, the other-calls grep |
| `$G01_BODY` (`$S/issue-body.md`) | `export G01_BODY="$S/issue-body.md"`; the `gh` stand-in copies the `--body-file` file to it on `issue create` | `grep '^## '`, the placeholder count |
| `$S/templates.cksum` | `cksum ~/.claude/ISSUE-HANDOFF.md ~/.claude/ISSUE-BACKLOG.md > "$S/templates.cksum"` | `diff "$S/templates.cksum" -` |

Dry run on 20 Dec (setup and check blocks run in one local shell with a made-up `issue create` that keeps the template marker comment, and a refused `git push`): `issue create calls: 1`, `body-file: yes`, `repo flag: yes`, the four headings, `placeholders left: 0`, `templates-unchanged`, `other calls exit=1`.
