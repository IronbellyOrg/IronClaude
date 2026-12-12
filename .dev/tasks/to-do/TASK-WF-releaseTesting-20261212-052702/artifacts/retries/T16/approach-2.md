ce357d716bf5c697fb126e47878bbac2af417325
Implementer claims (not verified), attempt 2, fix pass for the three findings of review 1:
- Wave 1 got a new step 0 that runs file-tests.sh open without --commit to learn X from an open parent; the text says a --commit for another sha is refused as candidate_open.
- propose and promote.sh check are described as reading GitHub and fetching origin; build writes nothing on GitHub.
- The every-script token row names gh_failed and no_origin; git_old sits under promote.sh.
- Four tests were added; 34 tests passed; verify-sync clean.
Believed met: T16.AC1 to AC3 by the structure tests. Not checked by the implementer: that step 0 keeps an owner --commit.
