Implementer claims (attempt 2, not evidence):
- Attempt 1 appended the section 'The question for the owner' with one ask block to the delivery file and added t6-checks.py and its log.
- Review 1 found that the line check looked at 609 of the 627 cited line numbers (16 written with a capital 'Line', 2 with no file found) and that the log did not say so; it also noted that the script's opening comment said two list files where three are written.
- Attempt 2 changed only t6-checks.py and reran it into t6-checks.log: any letter case, the file named after the number, 'the same file' carried over, the entry's own file for every field line, a number without a file is listed and fails, and the result line states how many numbers are cited and how many were checked (627 of 627). The opening comment says three list files. The log now also prints why plain 'git status --short' is read. The delivery file was not changed.
- Believed met: T6.AC1 to T6.AC4.
