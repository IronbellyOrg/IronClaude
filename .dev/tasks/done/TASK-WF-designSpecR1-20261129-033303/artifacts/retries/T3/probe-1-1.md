3bdee8bc0e136426050fff5ddb3691dd8fd3d6e9
family search-form
defect form: claim search built on gh api search/issues instead of gh search issues --match comments --repo; checker and docs follow it
search: grep -n -E "search/issues|search issues|search_form" survey.py conftest.py test_gh_calls.py test_survey.py
before:
survey.py:8:The claim search uses ``gh api search/issues`` because the ``gh search issues``
survey.py:98:        data = gh.json(["gh", "api", "search/issues", "--method", "GET", "-f", f"q={query}",
survey.py:201:        "search_form": "gh api search/issues --method GET, q = \"sc:issue:claim\" repo:<owner>/<repo> in:comments is:issue",
conftest.py:33:        assert repo and repo.startswith(OWNER + "/"), f"gh search issues needs --repo: {a}"
conftest.py:52:    elif path == "search/issues":
test_gh_calls.py:47:    ["gh", "api", "search/issues", "--method", "GET", "-f", 'q="sc:issue:claim" repo:IronbellyOrg/IronClaude in:comments'],
test_gh_calls.py:64:    ["gh", "api", "search/issues", "--method", "GET", "-f", "q=claim"],
test_survey.py:66:        gh.add(lambda a, r=repo: a[2:3] == ["search/issues"] and f"repo:{r} " in " ".join(a), 1, "HTTP 502")
test_survey.py:70:    gh.add(lambda a: a[2] == "search/issues", payload=search)
test_survey.py:156:    attempts = [c for c in gh.calls if c[2] == "search/issues" and "repo:IronbellyOrg/priv " in " ".join(c)]
coupled sites: survey.py docstring and search_form string, conftest _check_api search branch, test_gh_calls GOOD/BAD entries, test_survey harness search handler and cap test
after:
survey.py:8:The claim search is ``gh search issues sc:issue:claim --match comments --repo <r>``
survey.py:193:        "search_form": "gh search issues sc:issue:claim --match comments --repo <owner>/<repo> --json number,state --limit 1000",
conftest.py:33:        assert repo and repo.startswith(OWNER + "/"), f"gh search issues needs --repo: {a}"
test_gh_calls.py:63:    ["gh", "api", "search/issues", "--method", "GET", "-f", "q=claim repo:IronbellyOrg/IronClaude"],
