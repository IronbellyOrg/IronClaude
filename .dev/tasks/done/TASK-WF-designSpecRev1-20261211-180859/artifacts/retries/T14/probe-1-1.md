68d7153961a79ea41322771e018526a8c929b890
family statement-gap
defect form: the notes state only for REQ-1209001 that it is not yet shown on a real Run; REQ-1209005 and the live release are not stated as unshown, and the pull request step is not told to put that statement in the body
command: grep -n -E 'not yet shown' .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-180859/artifacts/pr-notes.md
before:
8:- REQ-1209001 (closeout closes the terminal and reports it) is shown by tests with a fake Orca. It is not yet shown on a real Run.
coupled sites: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-180859/artifacts/pr-notes.md:7 (the Refs line), .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-180859/artifacts/pr-notes.md:8 (REQ-1209001), .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-180859/artifacts/pr-notes.md:9 (REQ-1209005), .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-180859/artifacts/pr-notes.md:10 (the agent could not run V-1 or V-2)
after:
8:- REQ-1209001 (closeout closes the terminal and reports it) is shown by tests with a fake Orca. It is not yet shown on a real Run.
9:- REQ-1209005 (the archive and retire steps of `scripts/worktree_cleanup.py` run on that worktree without the lock-file refusal) is checked live by V-2 below. It is not yet shown on a real Run eithe
10:- The pull request step puts this statement in the pull request body: the archive and retire criterion and the live release are not yet shown on a real Run.
