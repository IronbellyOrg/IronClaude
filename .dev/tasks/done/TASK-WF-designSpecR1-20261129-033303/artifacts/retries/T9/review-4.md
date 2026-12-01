d79cc5bbbd7c1bf29ee659755c8193497f1a29d4 tree=6ececd7ebeebfce5bf8e7aa6bcb889fe3f7603c6
T9.AC1 unmet (F4.4): each of the four sections has its fields and its exact commands, and the commands match the script (T9.AC1@.dev/estimation/evidence/source-survey.md:23-155). The statement about `approved_at` at source-survey.md:71 is false.
T9.AC2 met: the heading `## UNVERIFIED sources` is at T9.AC2@.dev/estimation/evidence/source-survey.md:156. Each entry has its command and output. The snapshot identifier `4af79006e845` is named at source-survey.md:3.
F4.3 sev=blocking trigger=B4 ac=scope at=.dev/estimation/evidence/source-survey.md:103 anchor="committed outputs for such repositories hold counts and distributions only" chk=n,n,n,y family=nonpublic-pr-numbers fix=At line 103 replace the list "(<9 pull request numbers of a non-public repository, redacted: counts only>)" with the count only. At line 164 replace the output `<5 pull request numbers of non-public repositories, redacted: counts only>` with a count. In `source-survey-commands.sh` lines 103, 107, 109 and 111 pipe the numbers through `wc -l` instead of `paste`. Rerun the script and regenerate `t9-survey-commands.out`, which also prints the numbers at its lines 536 and 543. covers="Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under .dev/estimation/local/" first=A4 origin=fix-induced: `gh repo view <non-public repository>` reports PRIVATE. The committed survey and the saved output list the PR numbers found in <non-public repository>'s monitor logs, and line 3 of the survey says "non-public figures are counts only".
F4.4 sev=blocking trigger=B2 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:71 anchor=/home/coder/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl:1 chk=n,y,n,n family=watcher-approved-at-null fix=At line 71 write "every decision line carries an `approved_at` key (with the keys `approval_event_id` and `approver_id`), and its value is null in all of them, so no line holds an approval time". Keep the command output of 0 as the count of non-null values. covers="the issue-watcher audit records ... (`approved_at`, `launched`, `claimed` events and where the files live)" first=A4 origin=late: line 71 says "0 lines have an `approved_at`". The first line of `audit.jsonl` holds `"approved_at": null`, and all 12817 decision lines hold that key. The command `select(.approved_at != null)` counts non-null values only.
F4.5 ac=scope at=/tmp/snap_priv.txt:1 anchor=/tmp/snap_priv.txt:1 chk=n,n,n,n family=tmp-leftover fix=Delete `/tmp/snap_priv.txt` and `/tmp/snap_pub.txt`: they are world-readable copies from the superseded script (modified 20:37) and hold the 7 non-public and 55 public issue numbers. The current diff no longer writes them: not a diff defect, so no anchor.
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F1.6 resolved
F1.7 resolved
F2.1 resolved
F2.2 resolved
F2.3 resolved
F2.4 resolved
F2.5 resolved
F2.6 resolved
F2.7 resolved
F3.1 resolved
F3.2 resolved
F3.3 resolved
F4.1 resolved
F4.2 resolved
