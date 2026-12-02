87e59c2b8ac9020b738f64c6cbdab2a5d09d5ce0
family: changelog-ref-position
defect form: the follow-up bullet carries `Refs #921` in its lead-in clause instead of at its end
search: grep -n -F -e "Refs #921" -- CHANGELOG.md
before:
12:- Follow-up fixes after review of that change (Refs #921): `ISSUE-TIERS.md` now says what an area is for the Breadth factor; ...
coupled sites: none other; the three bullets above it (CHANGELOG.md:9-11) belong to the earlier change and are not edited
after:
12:...  . --fix` and pass the printed plan path to `/sc:implement`. Refs #921
