Closed on the owner's instruction (chat, 2026-12-03). The owner accepts the live-test record as it stands as meeting the amended done-when of this issue, and overrides the live-evidence requirement for its three unobserved rows.

What is delivered (verified in merged work): docs/designs/issue-watcher-live-test.md was added by PR 1061. It names the permission mode of each launched session kind, each row either observed or marked unobserved with what was tried. The second-approver block was dropped by PR 1027 (owner decision of 2026-12-01), and no text about a second approver remains in docs/designs/issue-watcher-setup.md.

What stays unobserved and is not required for this close: the claim hand, claim poll and coordinator rows (a real hand launch read within seconds, the watcher's first real poll launch, and a process tied to the COORD- terminal). They need the first real poll cycle and the live test of runbook section 14.1.

What closing does not change: the worker row is recorded as bypass at launch from the 2026-11-17 record. This close does not record an owner acceptance of that mode for the worker kind, which runbook section 14.2 asks for.

Note on the earlier closeout comments: the body of this issue copies the text of W11 to W15, and the closeout notes listed them as remaining. They are tracked by their own issues (819, closed today, and 820, 821, 822 and 823), not by this one.

A comment with the evidence gathered for this close follows.
