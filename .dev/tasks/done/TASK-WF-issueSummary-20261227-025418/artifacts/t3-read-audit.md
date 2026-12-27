# Read audit: printf-written files in tests/hooks/test_launch_job_identity.py

Line numbers are the ones after the fix. Search used: `grep -n "printf" tests/hooks/test_launch_job_identity.py`.

## Writers of a number or status file, and their reads

| Writer line | File | Read line | Read text | Waits for text |
|---|---|---|---|---|
| 342 | ready (process number) | 347 | `orphan = int(wait_for(lambda: ready.read_text()))` | yes |
| 493 | ready (process number) | 495 | `child = int(wait_for(lambda: ready.exists() and ready.read_text()))` (fixed by this work) | yes |
| 1369 | first (push status) | 1398 | `assert int(wait_for(lambda: first.read_text() if first.exists() else "")) != 0` | yes |
| 1369 | second (push status) | 1404 | `assert wait_for(lambda: second.read_text() if second.exists() else "") == "0"` | yes |
| 1533 | ready (process number) | 1537 | `child = int(wait_for(lambda: ready.read_text() if ready.exists() else ""))` | yes |
| 1533 | done (push status) | 1544 | `assert wait_for(lambda: done.read_text() if done.exists() else "") == "0"` | yes |

No read other than the one fixed by this work had the fault, so no other read was changed.

## Redirected writers that are not in scope

| Writer line | Read line | Why it is not in scope |
|---|---|---|
| 322 (`printf x >> {marker}`) | 335 | Read after both processes have ended; the text is compared to `"x"`, not converted to a number. |
| 524 (`echo $$ > {detached_pid}`, not printf) | 539 | Written before the ready file is touched (line 524), and the test waits for that file first (line 529). |
| 981 (`printf outer > {outer}`) | 990 | Read after the subprocess has ended (line 982 runs it to completion); the text is compared to the word `"outer"`, not a number or status. |

## Other printf search hits (no file is written)

Lines 122, 140, 163, 179, 213, 844, 848, 851, 852 and 958 write to standard output or are quoted command text. Lines 122 and 715 also write to standard error (`>&2`).
