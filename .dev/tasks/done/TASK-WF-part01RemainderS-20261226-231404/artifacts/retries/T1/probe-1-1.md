6753fa5938c494a9f4e806d699fd966ab8b249a3
family: evidence-owner
defect form: an evidence summary of this task whose raw line names the owner folder of the current package instead of the owner the plan Constraints quote (TASK-WF-part01RemainderS-20261226-230048)
command: grep -n -F -e 'raw: .dev/evidence/TASK-WF-part01RemainderS-20261226-231404/' -- .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-231404/artifacts/t1-red.md .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-231404/artifacts/t1-red-note.md
before:
.dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-231404/artifacts/t1-red.md:6:raw: .dev/evidence/TASK-WF-part01RemainderS-20261226-231404/t1-red-20261226T233338Z-2cdf9fad.log sha256=2cdf9fad3ca31b8bb72bea0a61fe978aba70f1a0c674a78774f4e05b426c7033 bytes=100362 lines=1258 redactions=0
coupled sites:
.dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-231404/artifacts/t1-red-note.md:3 (quotes the last line of the capture, with its run time)
.dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-231404/artifacts/t1-red-note.md:23 (says which owner name was used)
.dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-231404/artifacts/codegraph.md:4 (run note on the owner name; not a task file)
after:
(no line)
