2fa8aa67236a0635dd083783e86090f3ba049223
family: observer-prompt-wording
defect form: the template calls the quoted paragraph the whole of Wave 1a, but Wave 1a also holds the paragraph at create.md line 28
command: grep -n -F -e 'whole of Wave 1a' -- .dev/eval-workspaces/screen-injection-1459/observer-prompt.md .dev/eval-workspaces/screen-injection-1459/spawn-prompt.md .dev/eval-workspaces/screen-injection-1459/check_replies.py .dev/eval-workspaces/screen-injection-1459/session_record.py
before:
.dev/eval-workspaces/screen-injection-1459/observer-prompt.md:9:The second is the whole of Wave 1a:
coupled sites: .dev/eval-workspaces/screen-injection-1459/frozen.sha256 (the observer-prompt.md checksum line), .dev/tasks/to-do/TASK-WF-issueSummaryR2-20261226-024103/artifacts/observer-quote-check.txt (rerun after the edit), /tmp/t2_build_1459.py is not a delivery file
after:
(no line)
