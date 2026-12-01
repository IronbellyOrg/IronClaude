2390bc82710c1881848cdc04b1b382fd9ae9957c tree=ca90d942b9640d5a9ee72c21178c5b805c15510b
AC marks: T4.AC1 met (test_acquire.py:153,171,189,196,208,222); T4.AC2 met (test_gh_calls.py:41, conftest.py:18); T4.AC3 unmet (acquire-summary.json:28) findings F2.1
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/estimation/tools/acquire.py:172 anchor="Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under `.dev/estimation/local/`" chk=n,n,n,y family=private-leak fix=reduce cross-references from non-public repositories in a public timeline to a redacted marker first=A1 origin=new: public IronClaude timeline pages hold full issue objects (title, body) of cross-references from non-public <non-public repository> and <non-public repository>
F1.2 sev=blocking trigger=B3 ac=scope at=.dev/estimation/tools/acquire.py:94 anchor=.dev/estimation/tools/acquire.py:94 chk=n,n,y,n family=private-leak fix=same as F1.1 first=A1 origin=new: this write puts that private content into the committable dataset/pending/raw path
F2.1 sev=blocking trigger=B1 ac=T4.AC3 at=.dev/estimation/dataset/pending/acquire-summary.json:28 anchor="the number of files acquired per kind is printed and stored in `acquire-summary.json`" chk=y,n,n,n family=summary-counts fix=add per-kind stored file counts to each repository entry and to the printed line first=A1 origin=new: summary stores item counts, not file counts
F3.1 sev=blocking trigger=B4 ac=scope at=.dev/estimation/tools/acquire.py:179 anchor="the commit times of each merged pull request through `gh api repos/<owner>/<repo>/pulls/<n>/commits --method GET` with pagination" chk=n,n,n,y family=pr-scope fix=fetch detail, files and commits for every merged pull request, pacing calls to the hourly limit first=A1 origin=new: only 121 of 580 (IronClaude) and 18 of 371 (<non-public repository>) merged pull requests are expanded
F1.1 resolved
F1.2 resolved
F2.1 resolved
F3.1 resolved
