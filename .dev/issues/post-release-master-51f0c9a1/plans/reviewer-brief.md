# Independent reviewer brief (Wave 4 verification gate)

You did NOT write any of this work. You review it as an independent reader. READ-ONLY: the only file you may create is your own
review report (path in your task). No git writes, no installs, no network writes. Never `export HOME`; for any CLI run use a
literal throwaway folder: first line `H=/tmp/pr-<yourid>`, second line the guard `case "$H" in /tmp/*) ;; *) exit 1;; esac`,
then `HOME="$H" <command>`. Do not delete anything you did not create under that H.

Context: /sc:post-release run for IronClaude, UNTAGGED, anchored to master commit 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998
(read-only checkout at /tmp/pr-anchor-51f0c9a1; real CLI at /tmp/pr-anchor-venv/bin/superclaude). Worktree WT =
/home/coder/workspaces/worktrees/IronClaude/post-release-master-51f0c9a1. Changed files: `git -C WT status --short`.
Writers' ledgers are in WT/.dev/issues/post-release-master-51f0c9a1/plans/ledger-*.md (they list what each claims to have done;
treat them as claims, not evidence). Golden rule: every statement in a doc or guide must trace to anchor code, a real command run,
or be marked UNVERIFIED. A documented gap is a correct outcome.

Method: SAMPLE at least 25 concrete, checkable claims from your partition (counts, flags, defaults, paths, expected results,
line citations, version statements), spread over all the files in your partition, favour the riskiest (numbers, flags, expected
outputs). Re-derive each from the anchor code or a real safe command. Also check: (a) no claim states behaviour of the `v6.1.0`
tag when it is only true on master, or the reverse, without saying which; (b) links and referenced paths exist; (c) nothing
is presented as run/verified that has no evidence.

Grading (use exactly this): a finding is **Blocking** only if (Decision) correcting it would change a number, flag, command,
expected result, recommendation or acceptance check that a reader acts on, or its stated reason is false; (Missing) a required
deliverable named in the task is absent in substance; or (Safety) following the text could lose or expose data, or act outside the
declared scope (e.g. a step that deletes outside a folder the guide made, or touches a real home). Wording, formatting, a wrong
label on a true statement = **Note**. A real but non-blocking weakness = **Medium** (listed under `follow-up candidates`).
Label words like CRITICAL or IMPORTANT are not the grade. A zero-blocking result is valid: then state what you checked and why
you concluded it holds. Do not invent findings. Verdict is PASS or FAIL (FAIL only with at least one Blocking finding).

Report format (create the file as a stub first, then append):
```
# Review <id>: <partition>
Verdict: PASS | FAIL
## Checked (n claims) - table: file:line | claim | how verified | result (holds / WRONG / UNVERIFIABLE)
## Blocking findings - table: id | file:line | what is wrong | evidence | corrected text (exact replacement)
## Medium (follow-up candidates)
## Notes
## What I could not check
```
Final message: report path, verdict, counts of claims checked / blocking / medium / notes. Not the body.
