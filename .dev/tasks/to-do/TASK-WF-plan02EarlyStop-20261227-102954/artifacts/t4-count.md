# Census and count, part 02

## Collection (run by the coordinator)

- 764 pull requests merged 2026-10-30 to 2026-12-25, 43 MB under `raw/census` (not in git).
- The GitHub hourly limit stopped the first pass at pull request 911 and before 2026-12-11; both were collected again (911 at 11:56:44Z, the last range at 12:17:35Z). Nothing is unread.

## Replay (recorded hashes, `--collected-at 2026-12-27T12:17:35Z`)

- 8 qualifying commits: the experiment continues. `count.json` holds the rows and reasons.
- 2966 head commits: 1051 not green and replied before the next push, 385 not green, 272 with a bot thread never replied, 13 held, 11 outside the window; 371 dropped (still counted when they qualify).
- Information only: 8 with an explicit severity label, 8 the new script could catch, 7 within the post-ready window, 1 merged first.

## Second replay, after the review of pull request 2012

`events.py` changed (a later request no longer hides an automatic start), new hashes were recorded and the census was replayed over the same saved data: 8 again, the same 8 commits, same left-out counts. `count-before-review.json` is the first count file.

## Third replay, after the second review finding

`replay.py` changed (a Codex with no activity is absent at Augment's end or at 300 seconds, whichever is first), new hashes were recorded and both the census and the 10-pull-request sample were replayed: census 8 again, the same commits and left-out counts; sample 0, no verdict. `count-after-review1.json` is the previous count file.

## What the count rests on (read by hand from the 8 timelines)

- Pull requests 1012, 1068 and 1070: the Augment request came more than 600 seconds after the push, so today's flow was taken not to wait for it (`plan.md`: a later start counts only before the wait ends). Read the other way, these three would drop out and 5 would remain, which still continues. That variant was not replayed.
- Pull requests 445 and 636: Augment answered after the wait ended, by 30 seconds (445) and 4 minutes (636).
