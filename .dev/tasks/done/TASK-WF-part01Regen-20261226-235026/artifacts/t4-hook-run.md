argv: bash /tmp/r1442/impl/t4_hook.sh
exit code: 0
result: pass
complete: yes
summary: kind=command kept=15 of=15 truncated=no
raw: .dev/evidence/TASK-WF-part01Regen-20261226-235026/t4-hook-run-20261227T010845Z-addfc81c.log sha256=addfc81c5c6856888f6a12f3817ba607304ade4588106b994c4f316a48381ba4 bytes=651 lines=15 redactions=0
@@ raw 1-15 sha256=addfc81c5c6856888f6a12f3817ba607304ade4588106b994c4f316a48381ba4
exclusion lines in the real configuration: 1
exclusion lines in the copy used here:      0
staged:
.dev/tasks/done-archive/2026-W01.zip
.gitignore
.pre-commit-config.yaml
command: uvx --offline pre-commit run check-added-large-files   (pre-commit pre-commit 4.7.0)
[WARNING] top-level `default_stages` uses deprecated stage names (commit) which will be removed in a future version.  run: `pre-commit migrate-config` to automatically fix this.
check for added large files..............................................Failed
- hook id: check-added-large-files
- exit code: 1

.dev/tasks/done-archive/2026-W01.zip (1075 KB) exceeds 1000 KB.

hook exit=1
