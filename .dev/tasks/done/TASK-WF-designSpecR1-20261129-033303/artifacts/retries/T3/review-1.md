3bdee8bc0e136426050fff5ddb3691dd8fd3d6e9 tree=7299dad4a63f38cb54ec5130c86e29a4c84b9500
AC marks: T3.AC1 met (survey.py:164-166, survey.json:224-226); T3.AC2 met (survey.py:195-203); T3.AC3 met (test_survey.py:104-179); T3.AC4 met (test_gh_calls.py:20-21,82-84; conftest.py:71-72)
F1.1 sev=blocking trigger=B2 ac=scope at=.dev/estimation/tools/survey.py:8 anchor=.dev/estimation/tools/survey.py:8 chk=n,y,n,n family=search-form fix=delete the claim or replace it with the true one first=A1 origin=new: docstring says gh search issues rejects the colons of sc:issue:claim; false, only the quoted form is rejected
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/estimation/tools/survey.py:98 anchor="using `gh search issues` with `--match comments` and the `--repo` scoped form" chk=n,n,n,y family=search-form fix=search with gh search issues sc:issue:claim --match comments --repo R --json number,state --limit 1000, cap_reached when 1000 come back first=A1 origin=new: search_claims calls gh api search/issues instead of the instructed form
F1.3 sev=blocking trigger=B4 ac=scope at=.dev/estimation/tools/conftest.py:52 anchor="Every `gh` call names its repository explicitly (`--repo <owner>/<repo>` or a `repos/<owner>/<repo>/...` path), with two exceptions" chk=n,n,n,y family=search-form fix=remove the search/issues branch and GOOD entry first=A1 origin=new: checker accepts a third exception
F1.4 sev=blocking trigger=B2 ac=scope at=.dev/estimation/tools/test_survey.py:88 anchor=.dev/estimation/tools/test_survey.py:89 chk=n,y,n,n family=driver-doc fix=use runner or drop the parameter and fix the docstring first=A1 origin=new: drive_survey docstring says it runs through runner but never uses it
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
