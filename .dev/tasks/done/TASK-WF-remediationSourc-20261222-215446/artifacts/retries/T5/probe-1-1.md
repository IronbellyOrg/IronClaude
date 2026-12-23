1e2dd1ca63b057392f68e9873f917c442838cd23
# Family probes for review r1-1 of T5 (written before the first fix)

## family comment-placement
defect form: a new dictionary entry inserted between an existing comment and the entry that comment describes.
command: grep -n -F -e "# Issue 1347" -e "# Issue 1628" -- tests/skills/test_worker_contract.py
before:
375:    # Issue 1347: the change watcher, its receiver rule and the status reads (Edits 3, 4, 6, 8, 9)
376:    # Issue 1628: a plain owner reply with no `q-` code is recorded through the relay window; a
coupled sites: the only other edit of this task in the file is the same entry; the WORKER-CONTRACT.md bullet and watch.md pointer carry no comment of this kind.
after: 375:    # Issue 1628: ... (above the entry) and 387:    # Issue 1347: the change watcher, its receiver rule and the status reads (Edits 3, 4, 6, 8, 9) now sits directly above "net-status-reads".
