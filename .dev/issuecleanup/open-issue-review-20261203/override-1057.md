Closed on the owner's instruction (chat, 2026-12-03). The owner overrides the live-evidence requirement of this issue.

What is verified without live evidence (PR 1066, merged): Ready is an acting Status with the normal claim checks, so missing prerequisites do not launch. The Ready prompt builds `/sc:issue --claim <N> --pipeline full` with no stage, and Full Submit adds `--submit`. The existing Status mappings are unchanged, a changed Status or Pipeline before launch prevents a stale prompt, and the behavior is documented and tested for all Pipeline values.

Not observed live and not required for this close: a real Ready Full run that works through the recommended steps without a commit or a push, and a real Ready Full Submit run that also commits, pushes and opens the pull request without merging.

What closing does not change: the issue command still refuses a Full Submit claim started through the coordinator until contract amendment A5 is approved (src/superclaude/commands/issue.md). Closing this issue does not approve A5.

A comment with the evidence gathered for this close follows.
