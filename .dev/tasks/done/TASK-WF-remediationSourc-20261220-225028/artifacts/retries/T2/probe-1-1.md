8f61570ef0659ad0c4f070a24d40625cf7b615b5
family: ac1-first-line-inline-code-case-missing
defect form: an AC-named case (a badge inside inline code on the first line) is absent from the test list; only the security-layout variant exists
command: grep -n -F -e '`![P' tests/pr_submit/test_codex_reviews.py
before: 167:            "`![P1 Badge](https://img.shields.io/badge/P1-orange?style=flat)`"   (one hit, inside security_body(...))
coupled sites: the `ids=[...]` list of test_security_layout_rejected_shapes_give_no_priority must keep one id per body, in the same order; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t2_fail_before.py` builds a first-line inline-code body for its log row
after: 166:        "`![P1 Badge](https://img.shields.io/badge/P1-orange?style=flat)`",   (first-line case, new)
after: 168:            "`![P1 Badge](https://img.shields.io/badge/P1-orange?style=flat)`"   (security-layout case, kept)
