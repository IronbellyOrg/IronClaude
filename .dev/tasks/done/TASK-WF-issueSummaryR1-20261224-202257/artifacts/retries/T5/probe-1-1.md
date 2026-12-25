a02e4a170682701ef62573418f08f6acd2dcb78a

family: closing-note-overclaim
form: a sentence that says a settled worker always gets one class
search: grep -n -F 'could not determine' .dev/tasks/to-do/TASK-WF-issueSummaryR1-20261224-202257/artifacts/pr-closing-note.md
coupled: none; the three documents do not make the claim
before:
3:A settled worker with no reply after the close stays `could not determine`. This change adds no new class for a settled worker that has been quiet for hours.
after:
3:A settled worker with no reply after the close stays `could not determine` unless one of the sweep's rules matches it. For example, one that Orca still calls live, that has been quiet for over 45 minutes and is not finished, is `live but silent`, as before. This change adds no new class for a settled worker that has been quiet for hours.
