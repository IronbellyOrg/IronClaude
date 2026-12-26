b44785527d33c3b271a7d83959c25b75428b532f
family=allowlist-kind-mismatch
defect form: a sentence outside the allowlist section assigns a folder a kind (A, B or C) that the kind definitions of the allowlist section do not fit
command: grep -n -E -e 'kind A|kind B|kind C|three kinds' docs/designs/worktree-write-boundary.md
before:
208:The list uses three kinds:
359:- **The limited guard.** ... against the session's fixed checkout and the kind A folders of the proposed allowlist; the memory folder follows the answer to its closing question. ...
455:- Agents keep writing it: the allowlist gains one agent-writable folder outside the checkout, and its row changes from "open" to kind A with that reason.
456:- It moves behind a framework service: its row becomes kind B, agents save memories through that service, and the service must be built before the guard covers the folder.
coupled sites: line 359 (names kind A folders and leaves the memory folder to its question: fits the definitions, unchanged); line 456 (kind B is framework state written only by framework services: fits, unchanged); line 214 of the allowlist section (the memory folder row carries "open" and a closing question decides it: fits the corrected answer, unchanged). Only line 455 had the defect.
after:
208:The list uses three kinds:
359:(unchanged)
455:- Agents keep writing it: the folder becomes a named exception outside the three kinds, a lasting folder outside the checkout that agents may write with the Write tool only (not the processes they start). Its allowlist row changes from "open" to that exception, and the limited guard lets the Write tool write there.
456:(unchanged)
no line assigns kind A to the memory folder
