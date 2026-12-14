ee916bd81db3d3981aed737d82512c884dffd8ae
family=pr-notes-pointer
defect form: a pointer in pr-notes.md names a section or step that does not hold the thing it is cited for
command: grep -n -E "section 2a|section [0-9]" .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-082215/artifacts/pr-notes.md
before: the follow-up draft cited "section 2a step 6 (the partial stop)"; the partial stop is in section 4, bullet "An incomplete final review" (remediation.md line 101)
coupled sites: the other section pointers in pr-notes.md are in the dispositions list (sections 3 and 4 of the ref, section 1 of the ref): each names where the text is
after: the stale pointer is gone (grep above prints "stale pointer gone")
