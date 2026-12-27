64e4f378d28172312182a99c2e4a006db6010b67

## stale-root-reference
form: a live file that names a removed root folder as a folder of the repository
search: git grep -n -F -e '`commands/`, `agents/`' -- docs src tests
before: docs/designs/spec-panel-review-loop.md:27 (dated record), docs/developer-guide/review-severity-rule.md:98, two docs/testing user guides (dated; they mean packaged folders)
coupled: tests/skills/test_review_severity_rule.py:28 (already src and plugins)

## retired-link-coverage
form: a retired file path dropped from the exact-match list
search: git grep -n -F 'commands/sc-git.md' -- tests
before: none in the list
coupled: tests/docs/test_retired_docs_absent.py:52
after: git grep shows no hit at docs/developer-guide/review-severity-rule.md; commands/sc-git.md is back in the list
